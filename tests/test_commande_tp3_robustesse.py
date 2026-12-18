from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.exceptions import PaiementRefuse, StockInsuffisant, TransitionInterdite
from soukconnect.paiement import MoyenPaiement, PaiementCarte, PasserelleSimulee, RecuPaiement
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure
from soukconnect.remise import RemiseRamadan


def tajine(prix="100"):
    return ProduitEnStock("POT-12", "Tajine", Decimal(prix), 5, poids_kg=Decimal("2.5"))


def panier(*produits):
    achats = Panier(Client("Test", "test@example.ma", "Safi", est_pro=True))
    for produit in produits:
        achats.ajouter(produit)
    return achats


def test_commande_mixte_historique_et_annulation(monkeypatch):
    pot = tajine()
    tapis = ProduitSurMesure("TAP-90", "Tapis", Decimal("100"), 21, Decimal("6"))
    cours = ProduitNumerique("ATL-01", "Cours", Decimal("50"))
    commande = Commande.depuis_panier(panier(pot, pot, tapis, cours))
    assert pot.stock == 3
    monkeypatch.setattr(ProduitEnStock, "poids_kg", property(lambda self: Decimal("10")))
    monkeypatch.setattr(tapis, "delai_livraison_jours", lambda: 40)
    assert commande.poids_kg() == Decimal("11")
    assert commande.delai_livraison_jours() == 24
    commande.annuler()
    with pytest.raises(TransitionInterdite):
        commande.annuler()
    assert pot.stock == 5


def test_numerique_sans_expedition():
    cours = ProduitNumerique("ATL-01", "Cours", Decimal("50"))
    commande = Commande.depuis_panier(panier(cours, cours))
    assert (commande.poids_kg(), commande.delai_livraison_jours(), commande.frais_livraison()) == (
        0,
        0,
        0,
    )


@pytest.mark.parametrize("net, frais", [("499.99", 35), ("500", 35), ("500.01", 0)])
def test_seuil_apres_remise_personnalisee(net, frais):
    class RemiseFixe:
        def appliquer(self, montant):
            return montant - Decimal("100")

    commande = Commande.depuis_panier(panier(tajine(str(Decimal(net) + 100))), RemiseFixe())
    assert commande.sous_total() == Decimal(net)
    assert commande.frais_livraison() == Decimal(frais)


def test_remise_ramadan_retablit_les_frais():
    commande = Commande.depuis_panier(panier(tajine("550")), RemiseRamadan())
    assert commande.sous_total() == Decimal("467.50")
    assert commande.total() == Decimal("502.50")


class PolitiqueTest:
    def __init__(self, resultat):
        self.resultat = resultat
        self.appels = 0

    def __bool__(self):
        return False

    def appliquer(self, montant):
        self.appels += 1
        return self.resultat


def test_strategie_fausse_et_mutable_appliquee_une_fois():
    remise = PolitiqueTest(Decimal("90"))
    commande = Commande.depuis_panier(panier(tajine()), remise)
    remise.resultat = Decimal("20")
    assert commande.sous_total() == Decimal("90")
    assert commande.total() == Decimal("125")
    assert remise.appels == 1


class RemiseIndisponible:
    def appliquer(self, montant):
        raise RuntimeError("Service indisponible")


@pytest.mark.parametrize(
    "resultat, erreur",
    [
        (1.5, TypeError),
        (Decimal("NaN"), ValueError),
        (Decimal("Infinity"), ValueError),
        (Decimal("-1"), ValueError),
        (Decimal("0"), ValueError),
        (Decimal("100.01"), ValueError),
        (Decimal("99.999"), ValueError),
        (None, RuntimeError),
    ],
)
def test_erreur_remise_avant_reservation(monkeypatch, resultat, erreur):
    pot = tajine()
    achats = panier(pot)
    remise = RemiseIndisponible() if resultat is None else PolitiqueTest(resultat)
    monkeypatch.setattr(pot, "reserver", lambda q: pytest.fail("Réservation prématurée"))
    with pytest.raises(erreur):
        Commande.depuis_panier(achats, remise)
    assert achats.quantite_de(pot) == 1
    assert pot.stock == 5


def test_refus_puis_acceptation_differee_et_annulation():
    class PaiementTest(MoyenPaiement):
        def payer(self, montant):
            return RecuPaiement("Test", montant, "ESSAI", encaisse=False)

    pot = tajine()
    commande = Commande.depuis_panier(panier(pot))
    historique = commande.historique
    banque = PasserelleSimulee(Decimal("100"))
    with pytest.raises(PaiementRefuse):
        commande.payer(PaiementCarte("4111 1111 1111 1111", banque))
    assert commande.historique == historique
    assert commande.statut is StatutCommande.EN_ATTENTE
    assert commande.recu is None and pot.stock == 4
    recu = commande.payer(PaiementTest())
    assert commande.statut is StatutCommande.PAYEE
    assert not recu.encaisse and recu.montant == Decimal("135")
    commande.annuler()
    assert commande.recu is recu and pot.stock == 5


def test_annulation_interdit_tout_debit():
    commande = Commande.depuis_panier(panier(tajine()))
    commande.annuler()
    banque = PasserelleSimulee()
    with pytest.raises(TransitionInterdite):
        commande.payer(PaiementCarte("4111 1111 1111 1111", banque))
    assert banque.operations == []


def test_rollback_inverse_si_dernier_article_epuise():
    restitutions = []

    class ArticleTrace(ProduitEnStock):
        def liberer(self, quantite):
            restitutions.append(self.sku)
            super().liberer(quantite)

    articles = [ArticleTrace(f"POT-{i}", "Pot", Decimal("25"), 1) for i in range(10, 13)]
    achats = panier(*articles)
    articles[-1].reserver(1)
    with pytest.raises(StockInsuffisant):
        Commande.depuis_panier(achats)
    assert restitutions == ["POT-11", "POT-10"]
    assert [article.stock for article in articles] == [1, 1, 0]
    assert achats.nombre_articles() == 3

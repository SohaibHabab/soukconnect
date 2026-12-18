"""Cas limites du TP4. Les durées dépendent de la machine et ne sont pas testées."""

import re
from dataclasses import dataclass
from decimal import Decimal

import pytest

from mesures.mesure_tp4 import TAILLES, construire_catalogue
from mesures.outils_mesure import sku_numero
from soukconnect.actions_panier import AjouterArticle, ChangerQuantite, Historique, RetirerArticle
from soukconnect.catalogue import Catalogue, ProduitIntrouvable
from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import StockInsuffisant
from soukconnect.file_commandes import FileChainee, FileCommandes, FileVide
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.pile import Pile, PileVide
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure


@pytest.fixture
def panier():
    return Panier(Client("Test", "test@example.ma", "Safi"))


@pytest.fixture
def pot():
    return ProduitEnStock("POT-12", "Pot", Decimal("20"), 5)


def test_consulter_vider_et_reutiliser_la_pile():
    pile = Pile[str]()
    pile.empiler("A")
    pile.empiler("B")
    assert pile.sommet() == "B"
    assert len(pile) == 2
    pile.vider()
    assert pile.est_vide()
    with pytest.raises(PileVide):
        pile.sommet()
    pile.empiler("C")
    assert pile.depiler() == "C"
    assert len(pile) == 0


def test_file_chainee_plusieurs_cycles():
    file = FileChainee[int]()
    for debut in (1, 3, 5):
        file.enfiler(debut)
        file.enfiler(debut + 1)
        assert file.tete() == debut
        assert len(file) == 2
        assert [file.defiler(), file.defiler()] == [debut, debut + 1]
        assert file.est_vide() and len(file) == 0
        with pytest.raises(FileVide):
            file.tete()


def test_file_commandes_vide():
    file = FileCommandes()
    assert file.consulter() is None
    with pytest.raises(FileVide):
        file.prochaine()
    with pytest.raises(KeyError):
        file.position("SC-absente")
    assert len(file) == 0


def test_admission_selon_statut_et_non_encaissement(panier, pot):
    panier.ajouter(pot)
    commande = Commande.depuis_panier(panier)
    recu = commande.payer(PaiementLivraison())
    assert commande.statut is StatutCommande.PAYEE and not recu.encaisse
    file = FileCommandes()
    file.ajouter(commande)
    assert file.consulter() is commande
    assert file.position(commande.numero) == 1
    assert file.prochaine() is commande
    commande.annuler()
    with pytest.raises(ValueError):
        file.ajouter(commande)
    assert len(file) == 0


def test_actions_sur_ligne_absente(panier, pot):
    historique = Historique()
    for action in (RetirerArticle(panier, pot), ChangerQuantite(panier, pot, 2)):
        with pytest.raises(KeyError):
            historique.executer(action)
        assert panier.est_vide()
        assert not historique.peut_annuler()
        assert not historique.peut_retablir()


def test_retrait_par_sku_restaure_objet_et_prix_initiaux(panier, pot):
    autre = ProduitEnStock(pot.sku, "Autre pot", Decimal("95"), 1)
    panier.ajouter(pot, 3)
    historique = Historique()
    historique.executer(RetirerArticle(panier, autre))
    historique.annuler()
    assert panier.lignes[0].produit is pot
    assert panier.quantite_de(pot) == 3
    assert panier.sous_total() == Decimal("60")


def test_annulation_reessayable_apres_rupture(panier, pot):
    panier.ajouter(pot, 4)
    historique = Historique()
    retrait = RetirerArticle(panier, pot)
    historique.executer(retrait)
    pot.reserver(2)
    with pytest.raises(StockInsuffisant):
        historique.annuler()
    assert panier.est_vide()
    assert historique.peut_annuler() and not historique.peut_retablir()
    pot.liberer(2)
    assert historique.annuler() == retrait.description
    assert panier.quantite_de(pot) == 4


def test_retablissement_reessayable_apres_rupture(panier, pot):
    historique = Historique()
    ajout = AjouterArticle(panier, pot, 4)
    historique.executer(ajout)
    historique.annuler()
    pot.reserver(2)
    with pytest.raises(StockInsuffisant):
        historique.retablir()
    assert panier.est_vide()
    assert historique.peut_retablir() and not historique.peut_annuler()
    pot.liberer(2)
    assert historique.retablir() == ajout.description
    assert panier.quantite_de(pot) == 4


def test_seule_une_nouvelle_action_reussie_efface_le_futur(panier, pot):
    historique = Historique()
    historique.executer(AjouterArticle(panier, pot, 1))
    historique.executer(ChangerQuantite(panier, pot, 3))
    historique.annuler()
    with pytest.raises(StockInsuffisant):
        historique.executer(AjouterArticle(panier, pot, 5))
    assert panier.quantite_de(pot) == 1
    assert historique.peut_annuler() and historique.peut_retablir()
    historique.retablir()
    assert panier.quantite_de(pot) == 3
    historique.annuler()
    historique.executer(ChangerQuantite(panier, pot, 2))
    assert historique.retablir() is None
    assert panier.quantite_de(pot) == 2


def test_une_instance_par_changement_preserve_les_etapes(panier, pot):
    panier.ajouter(pot)
    historique = Historique()
    for quantite in (3, 5, 3):
        historique.executer(ChangerQuantite(panier, pot, quantite))
    for attendu in (5, 3, 1):
        historique.annuler()
        assert panier.quantite_de(pot) == attendu
    assert historique.annuler() is None
    for attendu in (3, 5, 3):
        historique.retablir()
        assert panier.quantite_de(pot) == attendu
    assert historique.retablir() is None


def test_identite_refuse_a_b_a_avant_mutation(panier, pot):
    panier.ajouter(pot)
    historique = Historique()
    action_a = ChangerQuantite(panier, pot, 3)
    historique.executer(action_a)
    historique.executer(ChangerQuantite(panier, pot, 5))

    with pytest.raises(ValueError, match="déjà"):
        historique.executer(action_a)
    assert panier.quantite_de(pot) == 5
    historique.annuler()
    assert panier.quantite_de(pot) == 3
    historique.annuler()
    assert panier.quantite_de(pot) == 1
    assert not historique.peut_annuler()


def test_identite_refuse_une_action_retablissable_sans_bloquer_retablir(panier, pot):
    historique = Historique()
    ajout = AjouterArticle(panier, pot)
    historique.executer(ajout)
    historique.annuler()
    with pytest.raises(ValueError, match="déjà"):
        historique.executer(ajout)
    assert panier.est_vide()
    assert historique.retablir() == ajout.description
    assert panier.quantite_de(pot) == 1
    with pytest.raises(ValueError, match="déjà"):
        historique.executer(ajout)


@pytest.mark.parametrize("operation", ["annuler", "retablir", "executer"])
def test_identite_preserve_les_deux_index_apres_echec(operation, panier, pot):
    panier.ajouter(pot)
    historique = Historique()
    presente = ChangerQuantite(panier, pot, 3)
    future = ChangerQuantite(panier, pot, 4)
    nouvelle = ChangerQuantite(panier, pot, 5)
    historique.executer(presente)
    historique.executer(future)
    historique.annuler()

    pot.reserver(5)
    with pytest.raises(StockInsuffisant):
        if operation == "executer":
            historique.executer(nouvelle)
        elif operation == "annuler":
            historique.annuler()
        else:
            historique.retablir()
    pot.liberer(5)
    assert panier.quantite_de(pot) == 3
    # Un refus de doublon seul ne détecterait pas un identifiant dans les deux index.
    assert historique._ids_annulables == {id(presente)}
    assert historique._ids_retablissables == {id(future)}
    for action in (presente, future):
        with pytest.raises(ValueError, match="déjà"):
            historique.executer(action)
    assert historique.annuler() == presente.description
    assert historique.retablir() == presente.description
    assert historique.retablir() == future.description
    historique.executer(nouvelle)
    assert panier.quantite_de(pot) == 5


def test_identite_liberee_quand_le_futur_est_efface(panier, pot):
    historique = Historique()
    ajout = AjouterArticle(panier, pot, 2)
    historique.executer(ajout)
    historique.annuler()
    historique.executer(AjouterArticle(panier, pot))
    historique.executer(ajout)
    assert panier.quantite_de(pot) == 3
    historique.annuler()
    assert panier.quantite_de(pot) == 1


def test_identite_distingue_deux_actions_egales_non_hachables():
    @dataclass
    class ActionTest:
        description: str = "Action de test"
        active: bool = False

        def executer(self) -> None:
            self.active = True

        def annuler(self) -> None:
            self.active = False

    historique = Historique()
    premiere, seconde = ActionTest(), ActionTest()
    historique.executer(premiere)
    historique.annuler()
    assert premiere == seconde
    historique.executer(seconde)
    assert seconde.active and not premiere.active
    with pytest.raises(ValueError, match="déjà"):
        historique.executer(seconde)
    historique.annuler()
    assert not seconde.active


@pytest.fixture
def atelier():
    coop = Cooperative("Atelier", "Safi")
    produits = [
        ProduitEnStock("POT-12", "Pot", Decimal("20"), 5, coop),
        ProduitSurMesure("TAP-90", "Tapis", Decimal("500"), 21, Decimal("6"), coop),
        ProduitNumerique("ATL-01", "Cours", Decimal("50"), coop),
    ]
    return coop, produits


def test_doublon_et_retrait_inconnu_preservent_les_deux_index(atelier):
    coop, produits = atelier
    catalogue = Catalogue()
    for produit in produits:
        catalogue.ajouter(produit)
    doublon = ProduitNumerique(
        produits[0].sku, "Copie", Decimal("1"), Cooperative("Autre", "Rabat")
    )
    with pytest.raises(ValueError):
        catalogue.ajouter(doublon)
    with pytest.raises(ProduitIntrouvable):
        catalogue.retirer("XXX-99")
    assert catalogue.trouver(doublon.sku) is produits[0]
    assert list(catalogue) == produits
    assert catalogue.par_cooperative(coop.nom) == produits
    assert catalogue.par_cooperative("Autre") == []


def test_copie_retraits_et_nettoyage_des_homonymes(atelier):
    coop, produits = atelier
    homonyme = Cooperative(coop.nom, "Settat")
    cours = ProduitNumerique("ATL-02", "Atelier", Decimal("10"), homonyme)
    catalogue = Catalogue()
    tous = [*produits, cours]
    for produit in tous:
        catalogue.ajouter(produit)
    catalogue.par_cooperative(coop.nom).clear()
    assert catalogue.par_cooperative(coop.nom) == tous
    for rang, produit in enumerate(tous, start=1):
        assert catalogue.retirer(produit.sku) is produit
        assert produit.sku not in catalogue
        assert catalogue.par_cooperative(coop.nom) == tous[rang:]
    assert len(catalogue) == 0
    # L'API retourne [] même si une clé vide subsiste dans l'index.
    assert coop.nom not in catalogue._par_cooperative


def test_publication_ordonnee_et_valorisation_mixte(atelier):
    coop, produits = atelier
    for produit in produits:
        coop.publier(produit)
    with pytest.raises(ValueError):
        coop.publier(ProduitNumerique(produits[0].sku, "Copie", Decimal("50"), coop))
    assert coop.produits == tuple(produits)
    assert coop.valeur_stock() == Decimal("100")
    produits[0].reserver(2)
    assert coop.valeur_stock() == Decimal("60")


def test_sku_aux_frontieres_et_sur_toute_la_plage_de_mesure():
    assert sku_numero(9_999) == "AAA-9999"
    assert sku_numero(10_000) == "AAB-0000"
    motif = re.compile(r"[A-Z]{3}-[0-9]{4}")
    vus = set()
    for i in range(max(TAILLES)):
        sku = sku_numero(i)
        assert motif.fullmatch(sku)
        vus.add(sku)
        if i + 1 in TAILLES:
            assert len(vus) == i + 1


def test_petit_catalogue_de_mesure():
    catalogue = construire_catalogue(4)
    assert len(catalogue) == 4
    for i, produit in enumerate(catalogue):
        assert produit.sku == sku_numero(i)
        assert catalogue.trouver(produit.sku) is produit
        assert catalogue.rechercher_lineaire(produit.sku) is produit
    assert catalogue.rechercher_lineaire(sku_numero(4)) is None

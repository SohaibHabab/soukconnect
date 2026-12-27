"""Cas complémentaires pour les avis, la preuve de livraison et les signalements."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from soukconnect.avis import Avis, AvisRefuse, ServiceAvis
from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


def livraison(client, *produits):
    panier = Panier(client)
    for produit in produits:
        panier.ajouter(produit)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()
    return commande


@pytest.fixture
def fatima():
    return Client("Fatima", "fatima@example.ma", "Essaouira")


@pytest.fixture
def livree(youssef, huile):
    return livraison(youssef, huile)


@pytest.mark.parametrize(
    "statut",
    [
        StatutCommande.EN_ATTENTE,
        StatutCommande.PAYEE,
        StatutCommande.EXPEDIEE,
        StatutCommande.ANNULEE,
    ],
)
def test_commande_sans_livraison_refusee(statut, commande_en_attente, youssef, huile):
    commande = commande_en_attente
    if statut in (StatutCommande.PAYEE, StatutCommande.EXPEDIEE):
        commande.payer(PaiementLivraison())
    if statut is StatutCommande.EXPEDIEE:
        commande.expedier()
    if statut is StatutCommande.ANNULEE:
        commande.annuler()
    assert commande.statut is statut
    service = ServiceAvis()
    with pytest.raises(AvisRefuse, match="Seul un client qui a reçu ce produit peut le noter"):
        service.publier(youssef, huile, 4, "", [commande])
    assert service.avis_visibles(huile) == []
    assert service.note_moyenne(huile) is None


def test_client_produit_et_statut_doivent_coincider(
    youssef, fatima, huile, tajine, commande_en_attente
):
    service = ServiceAvis()
    commandes = [livraison(fatima, huile), livraison(youssef, tajine), commande_en_attente]
    with pytest.raises(AvisRefuse, match="reçu"):
        service.publier(youssef, huile, 2, "", commandes)
    commande_en_attente.payer(PaiementLivraison())
    commande_en_attente.expedier()
    commande_en_attente.livrer()
    avis = service.publier(youssef, huile, 2, "", iter(commandes))
    assert service.avis_visibles(huile) == [avis]


@pytest.mark.parametrize("commandes", [None, [None]])
def test_historique_invalide_ne_prouve_pas_la_livraison(youssef, huile, commandes):
    with pytest.raises(AvisRefuse):
        ServiceAvis().publier(youssef, huile, 3, "", commandes)


@pytest.mark.parametrize("note", [-1, 10, False, True, 2.5, 3.0, Decimal("4"), "5", None])
def test_note_invalide_ne_reserve_pas_la_place(youssef, huile, livree, note):
    service = ServiceAvis()
    with pytest.raises(AvisRefuse):
        service.publier(youssef, huile, note, "", [livree])
    assert service.publier(youssef, huile, 1, "", [livree]).note == 1


@pytest.mark.parametrize("commentaire", ["", "   ", "é" * 500, "زيت ممتاز"])
def test_commentaire_valide_conserve_tel_quel(youssef, huile, livree, commentaire):
    avis = ServiceAvis().publier(youssef, huile, 5, commentaire, [livree])
    assert isinstance(avis, Avis)
    assert avis.client is youssef
    assert avis.produit is huile
    assert avis.commentaire == commentaire


@pytest.mark.parametrize("commentaire", ["é" * 501, None, 123])
def test_commentaire_refuse_sans_publication(youssef, huile, livree, commentaire):
    service = ServiceAvis()
    with pytest.raises(AvisRefuse):
        service.publier(youssef, huile, 4, commentaire, [livree])
    assert service.avis_visibles(huile) == []


def test_identites_absentes_refusees(youssef, huile, livree):
    service = ServiceAvis()
    with pytest.raises(AvisRefuse):
        service.publier(None, huile, 4, "", [livree])
    with pytest.raises(AvisRefuse):
        service.publier(youssef, None, 4, "", [livree])
    assert service.note_moyenne(huile) is None


def test_identites_par_email_et_sku_meme_apres_plusieurs_livraisons(youssef, huile, livree):
    service = ServiceAvis()
    alias = Client("Y.", youssef.email.upper(), "Rabat")
    autre_instance = ProduitEnStock(huile.sku, "Autre libellé", Decimal("95"))
    avis = service.publier(alias, autre_instance, 4, "", [livree])
    with pytest.raises(AvisRefuse, match="seul avis"):
        service.publier(youssef, huile, 2, "", [livraison(youssef, huile)])
    assert service.avis_visibles(huile) == [avis]


def test_produits_independants_et_commande_preservee(
    youssef, huile, tapis_sur_mesure, atelier_en_ligne
):
    service = ServiceAvis()
    commande = livraison(youssef, huile, tapis_sur_mesure, atelier_en_ligne)
    avant = (commande.historique, commande.lignes, commande.total(), huile.stock, huile.prix)
    for note, produit in enumerate((huile, tapis_sur_mesure, atelier_en_ligne), start=1):
        service.publier(youssef, produit, note, "", [commande])
    assert service.note_moyenne(huile) == Decimal("1.0")
    assert service.note_moyenne(tapis_sur_mesure) == Decimal("2.0")
    assert service.note_moyenne(atelier_en_ligne) == Decimal("3.0")
    assert (
        commande.historique,
        commande.lignes,
        commande.total(),
        huile.stock,
        huile.prix,
    ) == avant


def test_arrondi_decimal_au_dixieme_superieur_en_cas_degalite(huile):
    service = ServiceAvis()
    for i, note in enumerate([5, 4, 4, 4]):
        client = Client(f"Client {i}", f"c{i}@example.ma", "Safi")
        service.publier(client, huile, note, "", [livraison(client, huile)])
    moyenne = service.note_moyenne(huile)
    assert isinstance(moyenne, Decimal)
    assert moyenne == Decimal("4.3")  # 17 / 4 = 4,25


def test_signalements_distincts_et_moyenne_des_seuls_avis_visibles(youssef, fatima, huile, livree):
    service = ServiceAvis()
    premier = service.publier(youssef, huile, 1, "", [livree])
    second = service.publier(fatima, huile, 4, "", [livraison(fatima, huile)])
    service.signaler(premier, fatima)
    service.signaler(premier, Client("F.", fatima.email.upper(), "Rabat"))
    amine = Client("Amine", "amine@example.ma", "Settat")
    service.signaler(premier, amine)
    assert premier.signalements == {fatima.email, amine.email}
    assert service.avis_visibles(huile) == [premier, second]
    assert service.note_moyenne(huile) == Decimal("2.5")

    service.signaler(premier, Client("Nora", "nora@example.ma", "Fès"))
    assert service.avis_visibles(huile) == [second]
    assert second.signalements == set()
    assert str(service.note_moyenne(huile)) == "4.0"
    with pytest.raises(AvisRefuse, match="seul avis"):
        service.publier(youssef, huile, 5, "", [livree])


def test_consultation_sans_modification_des_avis(youssef, fatima, huile, livree):
    service = ServiceAvis()
    avis = service.publier(youssef, huile, 4, "", [livree])
    service.signaler(avis, fatima)
    service.avis_visibles(huile).clear()
    avis.signalements.clear()
    with pytest.raises(FrozenInstanceError):
        avis.note = 1
    assert avis.signalements == {fatima.email}
    assert service.avis_visibles(huile) == [avis]
    assert service.note_moyenne(huile) == Decimal("4.0")


def test_signalement_refuse_pour_un_autre_service_ou_un_client_invalide(
    youssef, fatima, huile, livree
):
    service = ServiceAvis()
    avis = service.publier(youssef, huile, 4, "", [livree])
    autre = ServiceAvis().publier(youssef, huile, 4, "", [livree])
    with pytest.raises(AvisRefuse):
        service.signaler(autre, fatima)
    with pytest.raises(AvisRefuse):
        service.signaler(avis, None)
    with pytest.raises(AvisRefuse):
        service.signaler(None, fatima)
    assert avis.signalements == autre.signalements == set()

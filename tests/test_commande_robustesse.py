"""Tests transactionnels des commandes SoukConnect."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from soukconnect import commande as module_commande
from soukconnect.client import Client
from soukconnect.commande import (
    Commande,
    LigneCommande,
    StatutCommande,
)
from soukconnect.exceptions import (
    PanierVide,
    StockInsuffisant,
    TransitionInterdite,
)
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def client():
    return Client("Client Test", "client@example.ma", "Casablanca")


@pytest.fixture
def produit():
    return ProduitEnStock("CER-01", "Vase artisanal", Decimal("180"), 10)


@pytest.fixture
def panier(client, produit):
    panier = Panier(client)
    panier.ajouter(produit, 2)

    return panier


@pytest.fixture
def commande(panier):
    return Commande.depuis_panier(panier)


def test_commande_panier_vide(client):
    with pytest.raises(PanierVide):
        Commande.depuis_panier(Panier(client))


def test_creation_commande(panier, produit, client):
    commande = Commande.depuis_panier(panier)

    assert commande.client == client
    assert commande.statut == StatutCommande.EN_ATTENTE
    assert commande.numero.startswith("SC-")
    assert produit.stock == 8
    assert panier.est_vide()
    assert commande.sous_total() == Decimal("360")
    assert commande.total() == Decimal("395")


def test_restauration_stock_si_echec(client, produit):
    tapis = ProduitEnStock("TAP-01", "Tapis", Decimal("250"), 5)

    panier = Panier(client)
    panier.ajouter(produit, 2)
    panier.ajouter(tapis, 3)

    # Une autre operation reduit le stock disponible.
    tapis.reserver(4)

    with pytest.raises(StockInsuffisant):
        Commande.depuis_panier(panier)

    assert produit.stock == 10
    assert tapis.stock == 1
    assert panier.nombre_articles() == 5
    assert not panier.est_vide()


def test_prix_fige(commande, produit):
    produit.prix = Decimal("250")

    assert commande.lignes[0].prix_unitaire == Decimal("180")
    assert commande.sous_total() == Decimal("360")
    assert commande.total() == Decimal("395")


@pytest.mark.parametrize(
    ("prix", "livraison"),
    [
        ("499.99", "35"),
        ("500.00", "35"),
        ("500.01", "0"),
    ],
)
def test_seuil_livraison(client, prix, livraison):
    produit = ProduitEnStock("TAP-01", "Tapis", Decimal(prix), 1)

    panier = Panier(client)
    panier.ajouter(produit)

    commande = Commande.depuis_panier(panier)

    assert commande.frais_livraison() == Decimal(livraison)


def test_frais_livraison_figes(commande, monkeypatch):
    monkeypatch.setattr(
        module_commande,
        "FRAIS_LIVRAISON",
        Decimal("50"),
    )

    assert commande.frais_livraison() == Decimal("35")
    assert commande.total() == Decimal("395")


def test_cycle_vie_complet(commande):
    commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()

    assert commande.statut == StatutCommande.LIVREE

    assert commande.historique == (
        StatutCommande.EN_ATTENTE,
        StatutCommande.PAYEE,
        StatutCommande.EXPEDIEE,
        StatutCommande.LIVREE,
    )


@pytest.mark.parametrize("action", ["expedier", "livrer"])
def test_action_avant_paiement_refusee(commande, action):
    with pytest.raises(TransitionInterdite):
        getattr(commande, action)()

    assert commande.statut == StatutCommande.EN_ATTENTE
    assert len(commande.historique) == 1


def test_annulation_apres_expedition_refusee(commande, produit):
    commande.payer(PaiementLivraison())
    commande.expedier()

    with pytest.raises(TransitionInterdite):
        commande.annuler()

    assert commande.statut == StatutCommande.EXPEDIEE
    assert produit.stock == 8


@pytest.mark.parametrize("payee", [False, True])
def test_annulation_restitue_stock(commande, produit, payee):
    if payee:
        commande.payer(PaiementLivraison())

    commande.annuler()

    assert commande.statut == StatutCommande.ANNULEE
    assert produit.stock == 10


def test_double_annulation(commande, produit):
    commande.annuler()

    with pytest.raises(TransitionInterdite):
        commande.annuler()

    assert produit.stock == 10


def test_paiement_apres_annulation_refuse(commande):
    commande.annuler()

    with pytest.raises(TransitionInterdite):
        commande.payer(PaiementLivraison())


def test_ligne_commande_immuable(commande):
    with pytest.raises(FrozenInstanceError):
        commande.lignes[0].quantite = 100


def test_historique_lecture_seule(commande):
    assert isinstance(commande.historique, tuple)

    with pytest.raises(AttributeError):
        commande.historique = ()


def test_statut_lecture_seule(commande):
    with pytest.raises(AttributeError):
        commande.statut = StatutCommande.LIVREE


def test_commande_independante_du_panier(
    commande,
    panier,
    produit,
):
    panier.ajouter(produit, 3)

    assert commande.lignes[0].quantite == 2
    assert commande.sous_total() == Decimal("360")


def test_constructeur_reserve_stock(client, produit):
    ligne = LigneCommande(produit, produit.prix, 2)

    commande = Commande(client, [ligne])

    assert produit.stock == 8

    commande.annuler()

    assert produit.stock == 10


def test_numeros_uniques(client, produit):
    premier = Panier(client)
    second = Panier(client)

    premier.ajouter(produit)
    second.ajouter(produit)

    commande_a = Commande.depuis_panier(premier)
    commande_b = Commande.depuis_panier(second)

    assert commande_a.numero != commande_b.numero

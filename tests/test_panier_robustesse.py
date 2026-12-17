"""Tests supplementaires du panier SoukConnect."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import LignePanier, Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def panier():
    return Panier(Client("Client Test", "client@example.ma", "Fes"))


@pytest.fixture
def produit():
    return ProduitEnStock("CER-01", "Vase artisanal", Decimal("180"), 10)


def test_panier_initial_vide(panier):
    assert panier.est_vide()
    assert panier.lignes == ()
    assert panier.nombre_articles() == 0
    assert panier.sous_total() == Decimal("0")
    assert isinstance(panier.sous_total(), Decimal)


def test_ajout_produit(panier, produit):
    panier.ajouter(produit, 2)

    assert panier.quantite_de(produit) == 2
    assert panier.nombre_articles() == 2
    assert panier.sous_total() == Decimal("360")


def test_cumul_quantites(panier, produit):
    panier.ajouter(produit, 2)
    panier.ajouter(produit, 3)

    assert len(panier.lignes) == 1
    assert panier.quantite_de(produit) == 5


def test_panier_ne_reserve_pas_stock(panier, produit):
    panier.ajouter(produit, 5)

    assert produit.stock == 10


def test_stock_insuffisant_preserve_panier(panier, produit):
    panier.ajouter(produit, 4)

    with pytest.raises(StockInsuffisant):
        panier.ajouter(produit, 7)

    assert panier.quantite_de(produit) == 4
    assert produit.stock == 10


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5, "2"])
def test_quantite_invalide(panier, produit, quantite):
    with pytest.raises(QuantiteInvalide):
        panier.ajouter(produit, quantite)

    assert panier.est_vide()


def test_retrait_partiel(panier, produit):
    panier.ajouter(produit, 5)
    panier.retirer(produit, 2)

    assert panier.quantite_de(produit) == 3


@pytest.mark.parametrize("quantite", [None, 5, 10])
def test_retrait_total(panier, produit, quantite):
    panier.ajouter(produit, 5)
    panier.retirer(produit, quantite)

    assert panier.est_vide()


def test_retrait_produit_absent(panier, produit):
    with pytest.raises(KeyError):
        panier.retirer(produit)


def test_changer_quantite(panier, produit):
    panier.ajouter(produit, 2)
    panier.changer_quantite(produit, 6)

    assert panier.quantite_de(produit) == 6


def test_changer_quantite_stock_insuffisant(panier, produit):
    panier.ajouter(produit, 2)

    with pytest.raises(StockInsuffisant):
        panier.changer_quantite(produit, 11)

    assert panier.quantite_de(produit) == 2


def test_changer_quantite_nulle(panier, produit):
    panier.ajouter(produit, 2)

    with pytest.raises(QuantiteInvalide):
        panier.changer_quantite(produit, 0)

    assert panier.quantite_de(produit) == 2


def test_changer_quantite_produit_absent(panier, produit):
    with pytest.raises(KeyError):
        panier.changer_quantite(produit, 2)


def test_ligne_panier_immuable(panier, produit):
    panier.ajouter(produit, 2)

    with pytest.raises(FrozenInstanceError):
        panier.lignes[0].quantite = 100

    assert panier.quantite_de(produit) == 2


def test_ligne_invalide(produit):
    with pytest.raises(QuantiteInvalide):
        LignePanier(produit, 0)


def test_collection_en_lecture_seule(panier):
    with pytest.raises(AttributeError):
        panier.lignes = ()


def test_prix_dynamique_avant_commande(panier, produit):
    panier.ajouter(produit, 2)
    produit.prix = Decimal("200")

    assert panier.sous_total() == Decimal("400")


def test_plusieurs_produits(panier, produit):
    tapis = ProduitEnStock("TAP-01", "Tapis", Decimal("1250"), 5)

    panier.ajouter(produit, 2)
    panier.ajouter(tapis)

    assert len(panier.lignes) == 2
    assert panier.nombre_articles() == 3
    assert panier.sous_total() == Decimal("1610")


def test_vider_panier(panier, produit):
    panier.ajouter(produit, 3)
    panier.vider()

    assert panier.est_vide()
    assert panier.nombre_articles() == 0
    assert panier.sous_total() == Decimal("0")
    assert produit.stock == 10

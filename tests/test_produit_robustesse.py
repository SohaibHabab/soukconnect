"""Tests de robustesse du catalogue SoukConnect."""

from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def produit():
    return ProduitEnStock("TAP-01", "Tapis artisanal", Decimal("1250.00"), 10)


def test_creation_produit(produit):
    assert produit.sku == "TAP-01"
    assert produit.nom == "Tapis artisanal"
    assert produit.prix == Decimal("1250.00")
    assert produit.stock == 10


@pytest.mark.parametrize(
    "sku",
    ["tap-01", "TAP01", "TA-01", "TAP-1", "TAP-01\n"],
)
def test_sku_invalide(sku):
    with pytest.raises(ValueError):
        ProduitEnStock(sku, "Tapis", Decimal("150"))


@pytest.mark.parametrize(
    "prix",
    [
        Decimal("0"),
        Decimal("-10"),
        Decimal("0.001"),
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity"),
    ],
)
def test_prix_invalide(prix):
    with pytest.raises(ValueError):
        ProduitEnStock("TAP-01", "Tapis", prix)


def test_float_refuse():
    with pytest.raises(TypeError):
        ProduitEnStock("TAP-01", "Tapis", 150.50)


def test_arrondi_monetaire():
    produit = ProduitEnStock("CER-01", "Vase", Decimal("149.995"))
    assert produit.prix == Decimal("150.00")


def test_modification_prix_invalide(produit):
    ancien_prix = produit.prix

    with pytest.raises(ValueError):
        produit.prix = Decimal("0.001")

    assert produit.prix == ancien_prix


@pytest.mark.parametrize("stock", [-1, True, 2.5])
def test_stock_initial_invalide(stock):
    with pytest.raises(ValueError):
        ProduitEnStock("TAP-01", "Tapis", Decimal("150"), stock)


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5, "2"])
def test_quantite_invalide(produit, quantite):
    with pytest.raises(QuantiteInvalide):
        produit.reserver(quantite)

    assert produit.stock == 10


def test_reservation_et_restitution(produit):
    produit.reserver(3)
    assert produit.stock == 7

    produit.liberer(3)
    assert produit.stock == 10

    produit.reapprovisionner(5)
    assert produit.stock == 15


def test_reservation_stock_complet(produit):
    produit.reserver(10)

    assert produit.stock == 0
    assert not produit.est_disponible()


def test_stock_insuffisant_sans_modification(produit):
    with pytest.raises(StockInsuffisant):
        produit.reserver(11)

    assert produit.stock == 10


def test_stock_en_lecture_seule(produit):
    with pytest.raises(AttributeError):
        produit.stock = -10


def test_identite_produit(produit):
    autre = ProduitEnStock("TAP-01", "Autre nom", Decimal("300"), 5)

    assert produit == autre
    assert hash(produit) == hash(autre)


def test_publication_cooperative():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")
    produit = ProduitEnStock("TAP-01", "Tapis", Decimal("250"), 10, cooperative)

    cooperative.publier(produit)

    assert cooperative.produits == (produit,)
    assert cooperative.valeur_stock() == Decimal("2500")


def test_publication_autre_cooperative_refusee():
    atlas = Cooperative("Atlas Artisan", "Marrakech")
    rif = Cooperative("Rif Artisan", "Chefchaouen")
    produit = ProduitEnStock("TAP-01", "Tapis", Decimal("250"), 10, atlas)

    with pytest.raises(ValueError):
        rif.publier(produit)

    assert rif.produits == ()


def test_publication_doublon_refusee():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")
    produit = ProduitEnStock("TAP-01", "Tapis", Decimal("250"), 10, cooperative)

    cooperative.publier(produit)

    with pytest.raises(ValueError):
        cooperative.publier(produit)

    assert len(cooperative.produits) == 1

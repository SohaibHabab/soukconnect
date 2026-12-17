"""Tests unitaires des coopératives de SoukConnect."""

from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative


def test_creation_et_normalisation():
    cooperative = Cooperative("  Atlas Artisan  ", "  Marrakech  ")

    assert cooperative.nom == "Atlas Artisan"
    assert cooperative.ville == "Marrakech"


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_invalide(nom):
    with pytest.raises(ValueError):
        Cooperative(nom, "Fès")


def test_catalogue_initial_vide():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")

    assert cooperative.produits == ()
    assert isinstance(cooperative.produits, tuple)


def test_valeur_stock_initiale():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")

    valeur = cooperative.valeur_stock()

    assert isinstance(valeur, Decimal)
    assert valeur == Decimal("0")


def test_catalogue_en_lecture_seule():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")

    with pytest.raises(AttributeError):
        cooperative.produits = ()


def test_representation_lisible():
    cooperative = Cooperative("Atlas Artisan", "Marrakech")

    assert str(cooperative) == "Atlas Artisan — Marrakech"

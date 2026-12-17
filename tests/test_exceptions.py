"""Tests des exceptions métier de SoukConnect."""

import pytest

from soukconnect.exceptions import (
    ErreurSoukConnect,
    PanierVide,
    QuantiteInvalide,
    StockInsuffisant,
    TransitionInterdite,
)


@pytest.mark.parametrize(
    "exception",
    [
        StockInsuffisant,
        QuantiteInvalide,
        PanierVide,
        TransitionInterdite,
    ],
)
def test_heritage_des_exceptions(exception):
    assert issubclass(exception, ErreurSoukConnect)


def test_stock_insuffisant_conserve_les_informations():
    erreur = StockInsuffisant("TAP-01", 10, 3)

    assert erreur.sku == "TAP-01"
    assert erreur.demande == 10
    assert erreur.disponible == 3


def test_message_stock_insuffisant():
    erreur = StockInsuffisant("TAP-01", 10, 3)

    assert "TAP-01" in str(erreur)
    assert "10" in str(erreur)
    assert "3" in str(erreur)


def test_capture_exception_metier():
    with pytest.raises(ErreurSoukConnect):
        raise StockInsuffisant("TAP-01", 10, 3)


def test_capture_quantite_invalide():
    with pytest.raises(QuantiteInvalide):
        raise QuantiteInvalide("Quantité incorrecte")


def test_capture_panier_vide():
    with pytest.raises(PanierVide):
        raise PanierVide("Le panier est vide")


def test_capture_transition_interdite():
    with pytest.raises(TransitionInterdite):
        raise TransitionInterdite("Action interdite")

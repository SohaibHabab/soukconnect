"""Compléments SoukConnect aux scénarios officiels des codes promotionnels."""

from dataclasses import FrozenInstanceError
from datetime import date
from decimal import Decimal

import pytest

from soukconnect.code_promo import CodePromo, RemiseCodePromo
from soukconnect.commande import Commande
from soukconnect.exceptions import CodePromoInvalide
from soukconnect.panier import Panier

JOUR = date(2026, 3, 15)


@pytest.mark.parametrize("taux", [True, 10.5])
def test_le_taux_est_un_entier_hors_booleen(taux):
    with pytest.raises(TypeError):
        CodePromo("SOUK", taux)


@pytest.mark.parametrize("texte", ["ABC", "Z" * 21, "SOUß", "OFFRE١"])
def test_longueur_et_alphabet_du_code(texte):
    with pytest.raises(ValueError):
        CodePromo(texte, 10)


def test_code_non_textuel():
    with pytest.raises(TypeError):
        CodePromo(2026, 10)


@pytest.mark.parametrize(("texte", "taux"), [("A123", 1), ("Z" * 20, 50)])
def test_bornes_inclusives_et_code_immuable(texte, taux):
    promo = CodePromo(texte, taux)
    assert promo.remise(Decimal("100.00"), JOUR) == Decimal(taux)
    with pytest.raises(FrozenInstanceError):
        promo.code = "AUTRE"


@pytest.mark.parametrize("minimum", [Decimal("-0.01"), Decimal("NaN"), Decimal("Infinity")])
def test_minimum_invalide(minimum):
    with pytest.raises(ValueError):
        CodePromo("SOUK", 15, montant_minimum=minimum)


def test_aucun_montant_en_float():
    with pytest.raises(TypeError):
        CodePromo("SOUK", 10).remise(149.95, JOUR)


def test_minimum_exact_et_expiration_future():
    promo = CodePromo("SOUK", 15, expire_le=date(2026, 3, 16), montant_minimum=Decimal("500"))
    assert promo.remise(Decimal("500"), JOUR) == Decimal("75.00")


def test_le_net_deduit_la_remise_deja_arrondie():
    politique = RemiseCodePromo(CodePromo("SOUK", 10), JOUR)
    assert politique.appliquer(Decimal("149.95")) == Decimal("134.95")


@pytest.mark.parametrize(
    "promo",
    [
        CodePromo("SOUK", 10, expire_le=date(2026, 3, 14)),
        CodePromo("SOUK", 10, montant_minimum=Decimal("300")),
    ],
    ids=["expire", "minimum-non-atteint"],
)
def test_refus_sans_effet_sur_le_panier_ni_sur_le_stock(youssef, huile, promo):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    stock_initial = huile.stock

    with pytest.raises(CodePromoInvalide):
        Commande.depuis_panier(panier, remise=RemiseCodePromo(promo, JOUR))

    assert panier.quantite_de(huile) == 2
    assert panier.sous_total() == Decimal("299.80")
    assert huile.stock == stock_initial

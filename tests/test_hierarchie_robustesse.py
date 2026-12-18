from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure


@pytest.mark.parametrize("delai", [0, -1, True, False, 2.5, "21"])
def test_fabrication_exige_un_nombre_entier_de_jours_positif(delai):
    with pytest.raises(ValueError):
        ProduitSurMesure("TAP-90", "Tapis", Decimal("100"), delai, Decimal("6"))


@pytest.mark.parametrize(
    "poids, erreur",
    [
        (True, TypeError),
        (2.5, TypeError),
        ("6", TypeError),
        (Decimal("0"), ValueError),
        (Decimal("-1"), ValueError),
        (Decimal("NaN"), ValueError),
        (Decimal("Infinity"), ValueError),
        (Decimal("-Infinity"), ValueError),
    ],
)
def test_poids_physique_invalide(poids, erreur):
    with pytest.raises(erreur):
        ProduitEnStock("POT-12", "Tajine", Decimal("20"), poids_kg=poids)
    with pytest.raises(erreur):
        ProduitSurMesure("TAP-90", "Tapis", Decimal("100"), 1, poids)


def test_contrats_sans_stock_et_catalogue_mixte():
    coop = Cooperative("Atelier", "Safi")
    tapis = ProduitSurMesure("TAP-90", "Tapis", Decimal("100"), 1, Decimal("6"), coop)
    cours = ProduitNumerique("ATL-01", "Cours", Decimal("50"), coop)
    pot = ProduitEnStock("POT-12", "Tajine", Decimal("20"), 3, coop)
    assert (tapis.poids_kg, tapis.delai_livraison_jours()) == (Decimal("6"), 4)
    assert isinstance(cours.poids_kg, Decimal)
    assert (cours.poids_kg, cours.delai_livraison_jours()) == (0, 0)
    for produit in (pot, tapis, cours):
        coop.publier(produit)
        with pytest.raises(AttributeError):
            produit.poids_kg = Decimal("8")
    for produit in (tapis, cours):
        produit.reserver(1000)
        assert produit.est_disponible(1000)
        produit.liberer(1000)
        assert produit.valeur_stock() == Decimal("0")
    assert coop.valeur_stock() == Decimal("60")
    pot.reserver(1)
    assert coop.valeur_stock() == Decimal("40")


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5, "2"])
def test_absence_de_stock_ne_dispense_pas_de_valider_les_quantites(quantite):
    for produit in (
        ProduitNumerique("ATL-01", "Cours", Decimal("50")),
        ProduitSurMesure("TAP-90", "Tapis", Decimal("100"), 1, Decimal("6")),
    ):
        for operation in (
            produit.est_disponible,
            produit.verifier_disponibilite,
            produit.reserver,
            produit.liberer,
        ):
            with pytest.raises(QuantiteInvalide):
                operation(quantite)

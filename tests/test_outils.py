import pytest

from soukconnect.outils import mots_normalises, sans_accents


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("Théière à Fès", "Theiere a Fes"),
        ("Argan - 250 ml !", "Argan - 250 ml !"),
    ],
)
def test_sans_accents(texte, attendu):
    assert sans_accents(texte) == attendu


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("THÉIÈRE EN CUIVRE", ["theiere", "en", "cuivre"]),
        ("L'Huile d'Argan", ["l", "huile", "d", "argan"]),
        ("L’Huile d’Argan", ["l", "huile", "d", "argan"]),
        ("Argan-250, 2 pots", ["argan", "250", "2", "pots"]),
        ("", []),
        ("... !? —", []),
    ],
)
def test_mots_normalises(texte, attendu):
    assert mots_normalises(texte) == attendu

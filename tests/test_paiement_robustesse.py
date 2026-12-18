from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from soukconnect.exceptions import PaiementRefuse
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleSimulee,
    numero_carte_valide,
)

CARTE = "4111 1111 1111 1111"
INVALIDES = [
    (True, TypeError),
    (1, TypeError),
    (1.5, TypeError),
    ("1", TypeError),
    (Decimal("0"), ValueError),
    (Decimal("-1"), ValueError),
    (Decimal("NaN"), ValueError),
    (Decimal("Infinity"), ValueError),
    (Decimal("-Infinity"), ValueError),
]


@pytest.mark.parametrize("plafond, erreur", INVALIDES)
def test_plafond_invalide_des_la_construction(plafond, erreur):
    with pytest.raises(erreur):
        PasserelleSimulee(plafond)


@pytest.mark.parametrize("montant, erreur", INVALIDES)
def test_montant_invalide_avant_transaction(montant, erreur):
    passerelle = PasserelleSimulee()
    for moyen in (
        PaiementCarte(CARTE, passerelle),
        PaiementLivraison(),
        PaiementMobile("0700000000"),
        PaiementVirement(),
    ):
        with pytest.raises(erreur):
            moyen.payer(montant)
    assert passerelle.operations == []


def test_limite_livraison_et_recu_immuable():
    moyen = PaiementLivraison()
    recu = moyen.payer(Decimal("3000"))
    assert not recu.encaisse
    with pytest.raises(FrozenInstanceError):
        recu.encaisse = True
    with pytest.raises(PaiementRefuse):
        moyen.payer(Decimal("3000.01"))


def test_refus_sans_trace_ni_saut_de_reference():
    limite = Decimal("50")
    banque = PasserelleSimulee(limite)
    assert banque.debiter("test", limite) == "TX-000001"
    with pytest.raises(PaiementRefuse):
        banque.debiter("refus", Decimal("50.01"))
    assert banque.operations == [("test", limite)]
    assert banque.debiter("test", limite) == "TX-000002"
    assert PasserelleSimulee().debiter("test", limite) == "TX-000001"


def test_injection_et_masquage():
    class BanqueTest:
        def debiter(self, jeton: str, montant: Decimal) -> str:
            assert (jeton, montant) == ("tok-1111", Decimal("45"))
            return "ESSAI"

    carte = PaiementCarte(CARTE, BanqueTest())
    assert carte.payer(Decimal("45")).reference == "ESSAI"
    assert repr(carte) == "PaiementCarte(**** 1111)"
    assert CARTE.replace(" ", "") not in repr(vars(carte)).replace(" ", "")


def test_references_successives_independantes_du_depart():
    for moyen, prefixe in [(PaiementVirement(), "VIR"), (PaiementMobile("07 00 00 00 00"), "MOB")]:
        premier, second = [moyen.payer(Decimal("10")).reference for _ in range(2)]
        assert premier.startswith(prefixe + "-")
        assert second == f"{prefixe}-{int(premier.split('-')[1]) + 1:06d}"


@pytest.mark.parametrize("numero", ["０" * 16, "0" * 12, "0" * 20, "4111-1111-1111-1111", None])
def test_format_carte_invalide(numero):
    assert not numero_carte_valide(numero)


@pytest.mark.parametrize(
    "numero", ["060000000", "07000000000", "060000000０", "+212600000000", None]
)
def test_format_mobile_invalide(numero):
    with pytest.raises(ValueError):
        PaiementMobile(numero)

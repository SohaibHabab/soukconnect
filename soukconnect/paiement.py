"""Simulations pédagogiques de paiement, sans transaction bancaire réelle."""

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal
from itertools import count
from typing import Protocol

from soukconnect.exceptions import PaiementRefuse


@dataclass(frozen=True)
class RecuPaiement:
    moyen: str
    montant: Decimal
    reference: str
    encaisse: bool


class MoyenPaiement(ABC):
    libelle = "Moyen de paiement"

    @abstractmethod
    def payer(self, montant: Decimal) -> RecuPaiement:
        """Retourne le reçu ou lève PaiementRefuse en cas de refus."""

    @staticmethod
    def _verifier_montant(montant: Decimal) -> None:
        if not isinstance(montant, Decimal):
            raise TypeError("Le montant doit être un Decimal")
        if not montant.is_finite() or montant <= 0:
            raise ValueError("Le montant doit être fini et strictement positif")


class PasserelleBancaire(Protocol):
    def debiter(self, jeton: str, montant: Decimal) -> str: ...


class PasserelleSimulee:
    """Historique local des débits acceptés par cette instance."""

    def __init__(self, plafond: Decimal = Decimal("20000")) -> None:
        MoyenPaiement._verifier_montant(plafond)
        self.plafond = plafond
        self._references = count(1)
        self.operations: list[tuple[str, Decimal]] = []

    def debiter(self, jeton: str, montant: Decimal) -> str:
        MoyenPaiement._verifier_montant(montant)
        if montant > self.plafond:
            raise PaiementRefuse("Plafond bancaire dépassé")
        self.operations.append((jeton, montant))
        return f"TX-{next(self._references):06d}"


def numero_carte_valide(numero: str) -> bool:
    """Contrôle le format et la somme de Luhn."""
    if not isinstance(numero, str):
        return False
    chiffres = numero.replace(" ", "")
    if not re.fullmatch(r"\d{13,19}", chiffres, flags=re.ASCII):
        return False
    somme = 0
    for position, chiffre in enumerate(reversed(chiffres)):
        valeur = int(chiffre)
        if position % 2:
            valeur *= 2
            if valeur > 9:
                valeur -= 9
        somme += valeur
    return somme % 10 == 0


class PaiementCarte(MoyenPaiement):
    libelle = "Carte bancaire"

    def __init__(self, numero_carte: str, passerelle: PasserelleBancaire) -> None:
        if not numero_carte_valide(numero_carte):
            raise ValueError("Numéro de carte invalide")
        self._derniers = numero_carte.replace(" ", "")[-4:]
        self._passerelle = passerelle

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        # Jeton fictif réservé à la simulation.
        reference = self._passerelle.debiter(f"tok-{self._derniers}", montant)
        return RecuPaiement(self.libelle, montant, reference, encaisse=True)

    def __repr__(self) -> str:
        return f"PaiementCarte(**** {self._derniers})"


class PaiementVirement(MoyenPaiement):
    libelle = "Virement bancaire"
    _references = count(1)

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        reference = f"VIR-{next(self._references):06d}"
        return RecuPaiement(self.libelle, montant, reference, encaisse=False)


class PaiementLivraison(MoyenPaiement):
    libelle = "Paiement à la livraison"
    PLAFOND = Decimal("3000")

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        if montant > self.PLAFOND:
            raise PaiementRefuse("Plafond du paiement à la livraison dépassé")
        return RecuPaiement(self.libelle, montant, "À encaisser par le livreur", encaisse=False)


class PaiementMobile(MoyenPaiement):
    libelle = "Paiement mobile"
    _references = count(1)

    def __init__(self, telephone: str) -> None:
        numero = telephone.replace(" ", "") if isinstance(telephone, str) else ""
        if not re.fullmatch(r"0[67]\d{8}", numero, flags=re.ASCII):
            raise ValueError("Numéro de téléphone mobile invalide")
        self._telephone = numero

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        reference = f"MOB-{next(self._references):06d}"
        return RecuPaiement(self.libelle, montant, reference, encaisse=True)

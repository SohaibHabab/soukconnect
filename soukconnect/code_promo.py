"""Codes promotionnels et calcul des réductions en dirhams."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


def _verifier_montant(montant: Decimal) -> None:
    if not isinstance(montant, Decimal):
        raise TypeError("Le montant doit être un Decimal")
    if not montant.is_finite() or montant < 0:
        raise ValueError("Le montant doit être fini et positif ou nul")


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        if isinstance(self.pourcentage, bool) or not isinstance(self.pourcentage, int):
            raise TypeError("Le pourcentage doit être un entier")
        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")
        if not isinstance(self.code, str):
            raise TypeError("Le code doit être une chaîne de caractères")
        saisie = self.code.strip()
        if not re.fullmatch(r"[A-Za-z0-9]{4,20}", saisie):
            raise ValueError("Le code doit contenir 4 à 20 lettres ou chiffres ASCII")
        _verifier_montant(self.montant_minimum)
        object.__setattr__(self, "code", saisie.upper())

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Renvoie la réduction à déduire du sous-total."""
        _verifier_montant(sous_total)
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Ce code est expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Le montant minimum du panier n’est pas atteint")
        return arrondir(sous_total * self.pourcentage / 100)


@dataclass(frozen=True)
class RemiseCodePromo:
    """Adapte un code promotionnel au contrat PolitiqueRemise."""

    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        """Renvoie le sous-total net après déduction de la remise arrondie."""
        return montant - self.code.remise(montant, self.aujourd_hui)

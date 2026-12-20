"""Codes promotionnels et calcul des réductions en dirhams."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None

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
        object.__setattr__(self, "code", saisie.upper())

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Renvoie la réduction à déduire du sous-total."""
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Ce code est expiré")
        return arrondir(sous_total * self.pourcentage / 100)

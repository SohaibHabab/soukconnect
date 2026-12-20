"""Codes promotionnels et calcul des réductions en dirhams."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def __post_init__(self) -> None:
        if isinstance(self.pourcentage, bool) or not isinstance(self.pourcentage, int):
            raise TypeError("Le pourcentage doit être un entier")
        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")
        object.__setattr__(self, "code", self.code.strip().upper())

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Renvoie la réduction à déduire du sous-total."""
        return arrondir(sous_total * self.pourcentage / 100)

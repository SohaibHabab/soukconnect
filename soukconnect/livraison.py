"""Politiques de livraison en dirhams, appliquées au net après remise."""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from soukconnect.commande import Commande

SEUIL_LIVRAISON_GRATUITE = Decimal("500")
FRAIS_LIVRAISON = Decimal("35")
_FRAIS_PARTENAIRES = Decimal("25")
_VILLES_PARTENAIRES = frozenset({"casablanca", "rabat"})


class PolitiqueLivraison(Protocol):
    def frais(self, commande: Commande) -> Decimal:
        """Calculer les frais avant réservation à partir du poids et du net figés."""
        ...


class LivraisonStandard:
    def frais(self, commande: Commande) -> Decimal:
        if commande.poids_kg() == 0 or commande.sous_total() > SEUIL_LIVRAISON_GRATUITE:
            return Decimal("0")
        return FRAIS_LIVRAISON


class LivraisonParVille(LivraisonStandard):
    def frais(self, commande: Commande) -> Decimal:
        standard = super().frais(commande)
        if standard and commande.client.ville.casefold() in _VILLES_PARTENAIRES:
            return _FRAIS_PARTENAIRES
        return standard

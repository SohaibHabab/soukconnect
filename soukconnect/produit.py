"""Gestion des produits, des prix et du stock de SoukConnect."""

from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.outils import arrondir, formater_prix

MOTIF_SKU = re.compile(r"[A-Z]{3}-[0-9]{2,4}$")


def verifier_quantite(quantite: int) -> None:
    """Garantit une quantité entière strictement positive."""
    if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
        raise QuantiteInvalide(f"Quantité invalide : {quantite!r}")


class Produit:
    """Article du catalogue dont le prix et le stock sont contrôlés."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        stock: int = 0,
        cooperative: Cooperative | None = None,
    ):
        if not isinstance(sku, str) or not MOTIF_SKU.fullmatch(sku):
            raise ValueError(f"SKU invalide : {sku!r}")

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Le stock initial doit être un entier positif ou nul")

        self._sku = sku
        self.nom = nom
        self.prix = prix
        self._stock = stock
        self._cooperative = cooperative

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Le nom du produit est obligatoire")

        self._nom = valeur.strip()

    @property
    def prix(self) -> Decimal:
        return self._prix

    @prix.setter
    def prix(self, valeur: Decimal) -> None:
        if not isinstance(valeur, Decimal):
            raise TypeError("Le prix doit être un Decimal")

        if not valeur.is_finite() or valeur <= 0:
            raise ValueError("Le prix doit être fini et strictement positif")

        try:
            prix_arrondi = arrondir(valeur)
        except InvalidOperation as erreur:
            raise ValueError("Le prix ne peut pas être arrondi") from erreur

        if prix_arrondi <= 0:
            raise ValueError("Le prix doit rester positif après arrondi")

        self._prix = prix_arrondi

    @property
    def stock(self) -> int:
        return self._stock

    @property
    def cooperative(self) -> Cooperative | None:
        return self._cooperative

    def est_disponible(self, quantite: int = 1) -> bool:
        verifier_quantite(quantite)
        return quantite <= self._stock

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisant(self._sku, quantite, self._stock)

    def reserver(self, quantite: int) -> None:
        """Réserve les articles sans autoriser un stock négatif."""
        self.verifier_disponibilite(quantite)
        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        """Restitue des articles précédemment réservés."""
        verifier_quantite(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        """Ajoute de nouveaux articles au stock."""
        verifier_quantite(quantite)
        self._stock += quantite

    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, Produit) and self._sku == autre._sku

    def __hash__(self) -> int:
        return hash(self._sku)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, nom={self._nom!r}, "
            f"prix=Decimal('{self._prix}'), stock={self._stock})"
        )

    def __str__(self) -> str:
        return f"{self._nom} — {formater_prix(self._prix)}"

"""Gestion des coopératives et de leurs catalogues."""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from soukconnect.produit import Produit


class Cooperative:
    """Représente une coopérative partenaire de SoukConnect."""

    def __init__(self, nom: str, ville: str):
        nom_normalise = nom.strip()

        if not nom_normalise:
            raise ValueError("Le nom de la coopérative est obligatoire")

        self._nom = nom_normalise
        self._ville = ville.strip()
        self._produits: list[Produit] = []
        self._skus: set[str] = set()

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def ville(self) -> str:
        return self._ville

    @property
    def produits(self) -> tuple[Produit, ...]:
        """Expose le catalogue sans autoriser sa modification directe."""
        return tuple(self._produits)

    def publier(self, produit: Produit) -> None:
        """Publie un produit appartenant à cette coopérative."""

        if produit.cooperative is not self:
            raise ValueError("Impossible de publier un produit d'une autre coopérative")

        if produit.sku in self._skus:
            raise ValueError(f"Le SKU {produit.sku} est déjà publié")

        self._produits.append(produit)
        self._skus.add(produit.sku)

    def valeur_stock(self) -> Decimal:
        """Calcule la valeur commerciale du stock disponible."""
        return sum(
            (article.valeur_stock() for article in self._produits),
            Decimal("0"),
        )

    def __repr__(self) -> str:
        return f"Cooperative(nom={self._nom!r}, ville={self._ville!r})"

    def __str__(self) -> str:
        return f"{self._nom} — {self._ville}"

"""Gestion du panier et des selections de produits."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from soukconnect.client import Client
from soukconnect.produit import Produit, verifier_quantite


@dataclass(frozen=True)
class LignePanier:
    """Association immuable entre un produit et une quantite."""

    produit: Produit
    quantite: int

    def __post_init__(self) -> None:
        verifier_quantite(self.quantite)

    def sous_total(self) -> Decimal:
        return self.produit.prix * self.quantite


class Panier:
    """Panier d'achat protege par les invariants metier."""

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: Produit) -> int:
        """Retourne la quantite presente, ou zero."""
        ligne = self._lignes.get(produit.sku)

        return ligne.quantite if ligne is not None else 0

    def ajouter(self, produit: Produit, quantite: int = 1) -> None:
        """Ajoute un produit ou cumule sa quantite."""
        verifier_quantite(quantite)

        ligne = self._lignes.get(produit.sku)

        if ligne is not None:
            produit = ligne.produit
            quantite += ligne.quantite

        produit.verifier_disponibilite(quantite)

        self._lignes[produit.sku] = LignePanier(produit, quantite)

    def retirer(self, produit: Produit, quantite: int | None = None) -> None:
        """Retire une quantite ou supprime la ligne."""
        ligne = self._lignes[produit.sku]

        if quantite is None:
            del self._lignes[produit.sku]
            return

        verifier_quantite(quantite)

        if quantite >= ligne.quantite:
            del self._lignes[produit.sku]
            return

        self._lignes[produit.sku] = LignePanier(
            ligne.produit,
            ligne.quantite - quantite,
        )

    def changer_quantite(self, produit: Produit, quantite: int) -> None:
        """Remplace la quantite d'une ligne existante."""
        verifier_quantite(quantite)

        ligne = self._lignes[produit.sku]
        ligne.produit.verifier_disponibilite(quantite)

        self._lignes[produit.sku] = LignePanier(
            ligne.produit,
            quantite,
        )

    def nombre_articles(self) -> int:
        """Retourne le nombre total d'unites."""
        return sum(ligne.quantite for ligne in self._lignes.values())

    def sous_total(self) -> Decimal:
        """Calcule le montant courant du panier."""
        return sum(
            (ligne.sous_total() for ligne in self._lignes.values()),
            Decimal("0"),
        )

    def est_vide(self) -> bool:
        return not self._lignes

    def vider(self) -> None:
        self._lignes.clear()

    def __repr__(self) -> str:
        return f"Panier(articles={self.nombre_articles()}, sous_total={self.sous_total()})"

"""Observateur de l'événement commande_payee du bus Evenements."""

from dataclasses import dataclass

from soukconnect.commande import Commande, StatutCommande
from soukconnect.cooperative import Cooperative
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    """Stock constaté au moment de la notification."""

    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Signale les stocks bas aux coopératives après acceptation du paiement."""

    def __init__(self, seuil: int = 5) -> None:
        if isinstance(seuil, bool) or not isinstance(seuil, int) or seuil <= 0:
            raise ValueError("Le seuil doit être un entier strictement positif")
        self._seuil = seuil
        self._alertes: list[Alerte] = []

    @property
    def alertes(self) -> list[Alerte]:
        """Renvoie une copie de l'historique de cet observateur."""
        return self._alertes.copy()

    def sur_commande_payee(self, commande: Commande) -> None:
        """Lit le stock déjà réservé, une alerte par coopérative et SKU par notification."""
        if commande.statut is not StatutCommande.PAYEE:
            return

        signales: set[tuple[Cooperative, str]] = set()
        for ligne in commande.lignes:
            produit = ligne.produit
            if not isinstance(produit, ProduitEnStock) or produit.cooperative is None:
                continue

            cle = (produit.cooperative, produit.sku)
            restant = produit.stock
            if restant < self._seuil and cle not in signales:
                self._alertes.append(Alerte(produit.cooperative.nom, produit.sku, restant))
                signales.add(cle)

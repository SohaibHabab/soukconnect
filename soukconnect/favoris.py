"""Favoris d'un client, dans l'ordre d'ajout."""

from soukconnect.exceptions import ErreurSoukConnect
from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(ErreurSoukConnect):
    """La liste ne peut plus accueillir de nouveau produit."""


class ListeFavoris:
    """L'appelant associe une liste à un client et à un catalogue.

    Chaque SKU conserve sa première référence jusqu'au retrait explicite,
    même si le catalogue change. Pour n favoris, le dictionnaire occupe
    O(n) en mémoire. Ajout, retrait et appartenance coûtent O(1) en moyenne.
    """

    def __init__(self) -> None:
        self._par_sku: dict[str, Produit] = {}

    def ajouter(self, produit: Produit) -> bool:
        """Renvoie False pour un doublon, même si la liste est pleine."""
        if not isinstance(produit, Produit):
            raise TypeError("Un favori doit être un produit")
        if produit.sku in self._par_sku:
            return False
        if len(self._par_sku) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine(f"Liste limitée à {TAILLE_MAXIMALE} favoris")
        self._par_sku[produit.sku] = produit
        return True

    def retirer(self, produit: Produit) -> None:
        """Retire le favori par SKU. Un produit absent laisse la liste intacte."""
        if produit in self:
            del self._par_sku[produit.sku]

    def produits(self) -> list[Produit]:
        """Copie la liste des références dans l'ordre d'ajout, en O(n) temps et mémoire."""
        return list(self._par_sku.values())

    def __contains__(self, produit: object) -> bool:
        return isinstance(produit, Produit) and produit.sku in self._par_sku

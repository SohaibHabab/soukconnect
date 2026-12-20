"""Hierarchie des produits commercialises sur SoukConnect."""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from decimal import Decimal, InvalidOperation

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.outils import arrondir, formater_prix

MOTIF_SKU = re.compile(r"[A-Z]{3}-\d{2,4}", flags=re.ASCII)
DELAI_EXPEDITION_JOURS = 3


def verifier_quantite(quantite: int) -> None:
    """Garantit une quantite entiere strictement positive."""
    if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
        raise QuantiteInvalide(f"Quantité invalide : {quantite!r}")


class Produit(ABC):
    """Contrat commun a tous les types de produits."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        cooperative: Cooperative | None = None,
    ):
        if not isinstance(sku, str) or not MOTIF_SKU.fullmatch(sku):
            raise ValueError(f"SKU invalide : {sku!r}")

        self._sku = sku
        self.nom = nom
        self.prix = prix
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
    def cooperative(self) -> Cooperative | None:
        return self._cooperative

    @property
    @abstractmethod
    def poids_kg(self) -> Decimal:
        """Retourne le poids physique du produit."""

    @abstractmethod
    def delai_livraison_jours(self) -> int:
        """Retourne le delai de livraison."""

    def est_disponible(self, quantite: int = 1) -> bool:
        verifier_quantite(quantite)
        return True

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisant(self.sku, quantite, 0)

    def reserver(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self.verifier_disponibilite(quantite)

    def liberer(self, quantite: int) -> None:
        verifier_quantite(quantite)

    def valeur_stock(self) -> Decimal:
        return Decimal("0")

    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, Produit) and self._sku == autre._sku

    def __hash__(self) -> int:
        return hash(self._sku)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(sku={self._sku!r}, nom={self._nom!r})"

    def __str__(self) -> str:
        return f"{self._nom} — {formater_prix(self._prix)}"


class ProduitEnStock(Produit):
    """Produit physique fabrique et stocke a l'avance."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        stock: int = 0,
        cooperative: Cooperative | None = None,
        poids_kg: Decimal = Decimal("1"),
    ):
        super().__init__(sku, nom, prix, cooperative)

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Le stock initial doit être un entier positif ou nul")

        if not isinstance(poids_kg, Decimal):
            raise TypeError("Le poids doit être un Decimal")

        if not poids_kg.is_finite() or poids_kg <= 0:
            raise ValueError("Le poids physique doit être fini et positif")

        self._stock = stock
        self._poids_kg = poids_kg

    @property
    def stock(self) -> int:
        return self._stock

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return DELAI_EXPEDITION_JOURS

    def est_disponible(self, quantite: int = 1) -> bool:
        verifier_quantite(quantite)
        return quantite <= self._stock

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisant(self.sku, quantite, self._stock)

    def reserver(self, quantite: int) -> None:
        super().reserver(quantite)
        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        super().liberer(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self._stock += quantite

    def valeur_stock(self) -> Decimal:
        return self.prix * self._stock

    def __repr__(self) -> str:
        return (
            f"ProduitEnStock(sku={self.sku!r}, nom={self.nom!r}, "
            f"prix=Decimal('{self.prix}'), stock={self._stock})"
        )


class ProduitSurMesure(Produit):
    """Produit fabriqué à la demande, sans stock physique."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        delai_fabrication_jours: int,
        poids_kg: Decimal,
        cooperative: Cooperative | None = None,
    ) -> None:
        """Initialise les données communes et les caractéristiques de fabrication."""
        super().__init__(sku, nom, prix, cooperative)
        if (
            isinstance(delai_fabrication_jours, bool)
            or not isinstance(delai_fabrication_jours, int)
            or delai_fabrication_jours < 1
        ):
            raise ValueError("Le délai de fabrication doit être un entier strictement positif")

        if not isinstance(poids_kg, Decimal):
            raise TypeError("Le poids doit être un Decimal")
        if not poids_kg.is_finite() or poids_kg <= 0:
            raise ValueError("Le poids physique doit être fini et positif")

        self._delai_fabrication_jours = delai_fabrication_jours
        self._poids_kg = poids_kg

    @property
    def poids_kg(self) -> Decimal:
        """Poids physique en kilogrammes, en lecture seule."""
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        """Délai total de fabrication et d’expédition."""
        return self._delai_fabrication_jours + DELAI_EXPEDITION_JOURS


class ProduitNumerique(Produit):
    """Produit dématérialisé, sans stock physique."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        cooperative: Cooperative | None = None,
    ) -> None:
        """Initialise les données communes du produit numérique."""
        super().__init__(sku, nom, prix, cooperative)

    @property
    def poids_kg(self) -> Decimal:
        """Poids en kilogrammes, en lecture seule."""
        return Decimal("0")

    def delai_livraison_jours(self) -> int:
        """Délai de mise à disposition du produit numérique."""
        return 0

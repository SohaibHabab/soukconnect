"""L'arbre des catégories du catalogue (pattern Composite)."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit

SEPARATEUR = " › "


class Categorie:
    """Un nœud de l'arbre : des sous-catégories (enfants) et des produits.

    Chaque SKU ne peut figurer que dans une catégorie de l'arbre.
    Une hiérarchie exceptionnellement profonde peut dépasser la limite de
    récursion de Python lors des parcours en profondeur.
    """

    def __init__(self, nom: str):
        self._parent: Categorie | None = None
        self.nom = nom
        self._enfants: list[Categorie] = []
        self._produits: list[Produit] = []
        self._skus_arbre: set[str] = set()

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Le nom de la catégorie est obligatoire")
        nom = valeur.strip()
        if self._parent is not None:
            self._parent._verifier_nom_libre(nom, ignorer=self)
        self._nom = nom

    def _verifier_nom_libre(self, nom: str, *, ignorer: Categorie | None = None) -> None:
        if any(enfant is not ignorer and enfant.nom == nom for enfant in self._enfants):
            raise ValueError(f"« {nom} » existe déjà sous « {self.nom} »")

    # --- Construction ------------------------------------------------------------------
    def ajouter_sous_categorie(self, nom: str) -> Categorie:
        enfant = Categorie(nom)
        self._verifier_nom_libre(enfant.nom)
        enfant._parent = self
        # Toutes les branches d'une même racine partagent cet ensemble.
        enfant._skus_arbre = self._skus_arbre
        self._enfants.append(enfant)
        return enfant

    def ajouter_produit(self, produit: Produit) -> None:
        """Refuse un SKU déjà classé pour éviter de compter son stock deux fois."""
        sku = produit.sku
        if sku in self._skus_arbre:
            raise ValueError(f"Le SKU {sku} est déjà classé dans cet arbre")
        self._produits.append(produit)
        self._skus_arbre.add(sku)

    @property
    def parent(self) -> Categorie | None:
        return self._parent

    @property
    def enfants(self) -> tuple[Categorie, ...]:
        return tuple(self._enfants)

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits)

    # --- Parcours récursifs : chaque nœud est visité une fois, O(n) -------------------
    def nombre_produits(self) -> int:
        """Produits de la catégorie ET de toutes ses sous-catégories."""
        return len(self._produits) + sum(enfant.nombre_produits() for enfant in self._enfants)

    # --- Remonter vers la racine -------------------------------------------------------
    def profondeur(self) -> int:
        niveau, noeud = 0, self
        while noeud._parent is not None:
            niveau, noeud = niveau + 1, noeud._parent
        return niveau

    def chemin(self) -> str:
        """Fil d'Ariane : « Terroir › Argan › Huiles »."""
        noms, noeud = [], self
        while noeud is not None:
            noms.append(noeud.nom)
            noeud = noeud._parent
        return SEPARATEUR.join(reversed(noms))

    def valeur_stock(self) -> Decimal:
        """Valeur du stock de la catégorie ET de ses sous-catégories (récursif)."""
        total = sum((produit.valeur_stock() for produit in self._produits), Decimal("0"))
        for enfant in self._enfants:
            total += enfant.valeur_stock()
        return total

    def tous_les_produits(self) -> list[Produit]:
        """Parcours en profondeur (préfixe) : les produits du nœud, puis ceux des enfants."""
        resultat: list[Produit] = []

        def visiter(categorie: Categorie) -> None:
            resultat.extend(categorie._produits)
            for enfant in categorie._enfants:
                visiter(enfant)

        visiter(self)
        return resultat

    def trouver(self, nom: str) -> Categorie | None:
        """Recherche en profondeur d'une catégorie par son nom ; None si absente."""
        if self.nom == nom:
            return self
        for enfant in self._enfants:
            trouvee = enfant.trouver(nom)
            if trouvee is not None:
                return trouvee
        return None

    def hauteur(self) -> int:
        """Nombre de niveaux sous ce nœud (une feuille a une hauteur de 0)."""
        if not self._enfants:
            return 0
        return 1 + max(enfant.hauteur() for enfant in self._enfants)

    def parcours_largeur(self) -> list[str]:
        """Noms des catégories niveau par niveau, avec une file (collections.deque)."""
        file = deque([self])
        noms: list[str] = []
        while file:
            categorie = file.popleft()
            noms.append(categorie.nom)
            file.extend(categorie._enfants)
        return noms

    def afficher(self, niveau: int = 0) -> str:
        """Arbre indenté de deux espaces par niveau : « Catalogue (6) », puis « ␣␣Terroir (4) »…"""
        lignes: list[str] = []

        def visiter(categorie: Categorie, profondeur: int) -> int:
            # Réserver la ligne du parent puis la remplir avec le total de ses descendants.
            position = len(lignes)
            lignes.append("")
            total = len(categorie._produits)
            for enfant in categorie._enfants:
                total += visiter(enfant, profondeur + 1)
            lignes[position] = f"{'  ' * profondeur}{categorie.nom} ({total})"
            return total

        visiter(self, niveau)
        return "\n".join(lignes)

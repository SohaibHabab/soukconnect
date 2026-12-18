"""Annuler et rétablir les actions du panier avec le pattern Command.

Confier chaque action à l'historique. Une modification directe du panier ou
du stock peut ensuite empêcher une annulation ou un rétablissement.
"""

from __future__ import annotations

from typing import Protocol

from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit


class Action(Protocol):
    description: str

    def executer(self) -> None: ...

    def annuler(self) -> None: ...


class AjouterArticle:
    def __init__(self, panier: Panier, produit: Produit, quantite: int = 1):
        self.panier, self.produit, self.quantite = panier, produit, quantite
        self.description = f"Ajout de {quantite} × {produit.nom}"

    def executer(self) -> None:
        self.panier.ajouter(self.produit, self.quantite)

    def annuler(self) -> None:
        self.panier.retirer(self.produit, self.quantite)


class RetirerArticle:
    """Retire toute la ligne ; annuler() la remet avec la même quantité."""

    def __init__(self, panier: Panier, produit: Produit):
        self.panier, self.produit = panier, produit
        self.description = f"Retrait de {produit.nom}"
        self._quantite_retiree = 0

    def executer(self) -> None:
        # Deux objets de même SKU peuvent avoir des prix ou des stocks différents.
        for ligne in self.panier.lignes:
            if ligne.produit.sku == self.produit.sku:
                self.produit = ligne.produit
                self._quantite_retiree = ligne.quantite
                self.panier.retirer(self.produit)
                return
        raise KeyError(self.produit.sku)

    def annuler(self) -> None:
        self.panier.ajouter(self.produit, self._quantite_retiree)


class ChangerQuantite:
    """Change la quantité d'un produit déjà dans le panier ; annuler() remet l'ancienne."""

    def __init__(self, panier: Panier, produit: Produit, nouvelle_quantite: int):
        self.panier, self.produit, self.nouvelle = panier, produit, nouvelle_quantite
        self.description = f"Quantité de {produit.nom} passée à {nouvelle_quantite}"
        self._ancienne = 0

    def executer(self) -> None:
        ancienne = self.panier.quantite_de(self.produit)
        if ancienne == 0:
            raise KeyError(self.produit.sku)
        self.panier.changer_quantite(self.produit, self.nouvelle)
        self._ancienne = ancienne

    def annuler(self) -> None:
        self.panier.changer_quantite(self.produit, self._ancienne)


class Historique:
    """Déplace les actions entre les deux piles uniquement après succès.

    Chaque instance d'action ne peut figurer qu'une fois dans cet historique.
    Les piles conservent les objets en vie tant que leur identité est indexée.
    Une action personnalisée doit elle-même restaurer le panier si elle
    échoue après une modification partielle.
    """

    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()
        self._ids_annulables: set[int] = set()
        self._ids_retablissables: set[int] = set()

    def executer(self, action: Action) -> None:
        identifiant = id(action)
        if identifiant in self._ids_annulables or identifiant in self._ids_retablissables:
            raise ValueError("Cette instance d'action est déjà enregistrée dans cet historique")

        action.executer()
        self._annulables.empiler(action)
        self._ids_annulables.add(identifiant)
        self._retablissables.vider()
        self._ids_retablissables.clear()

    def annuler(self) -> str | None:
        if self._annulables.est_vide():
            return None
        action = self._annulables.sommet()
        action.annuler()
        identifiant = id(action)
        self._annulables.depiler()
        self._ids_annulables.remove(identifiant)
        self._retablissables.empiler(action)
        self._ids_retablissables.add(identifiant)
        return action.description

    def retablir(self) -> str | None:
        if self._retablissables.est_vide():
            return None
        action = self._retablissables.sommet()
        action.executer()
        identifiant = id(action)
        self._retablissables.depiler()
        self._ids_retablissables.remove(identifiant)
        self._annulables.empiler(action)
        self._ids_annulables.add(identifiant)
        return action.description

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()

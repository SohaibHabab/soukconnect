"""Export des lignes vendues d'une coopérative, sans accès au catalogue."""

import csv
from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator
from decimal import Decimal
from io import StringIO
from typing import NamedTuple

from soukconnect.commande import Commande, StatutCommande

_STATUTS_VENDUS = {StatutCommande.PAYEE, StatutCommande.EXPEDIEE, StatutCommande.LIVREE}


class _Vente(NamedTuple):
    commande: str
    sku: str
    quantite: int
    montant: Decimal


class ExportVentes(ABC):
    """Template Method commun aux deux formats."""

    def exporter(self, commandes: Iterable[Commande], cooperative: str) -> str:
        return self.formater(self.selectionner(commandes, cooperative))

    def selectionner(self, commandes: Iterable[Commande], cooperative: str) -> Iterator[_Vente]:
        """Une fois par commande, dans l'ordre fourni, par nom exact de coopérative."""
        vues: set[str] = set()
        for commande in commandes:
            if commande.statut not in _STATUTS_VENDUS or commande.numero in vues:
                continue
            vues.add(commande.numero)
            for ligne in commande.lignes:
                produit = ligne.produit
                if produit.cooperative is not None and produit.cooperative.nom == cooperative:
                    # Le prix de la ligne est figé. Frais et remise globale sont hors ligne.
                    yield _Vente(commande.numero, produit.sku, ligne.quantite, ligne.sous_total())

    @abstractmethod
    def formater(self, ventes: Iterable[_Vente]) -> str:
        """Présente les ventes sélectionnées en un seul parcours."""


class ExportCSV(ExportVentes):
    def formater(self, ventes: Iterable[_Vente]) -> str:
        sortie = StringIO(newline="")
        writer = csv.writer(sortie, delimiter=";")
        writer.writerow(("commande", "sku", "quantite", "montant"))
        for vente in ventes:
            writer.writerow((vente.commande, vente.sku, vente.quantite, f"{vente.montant:.2f}"))
        return sortie.getvalue()


class ExportTexte(ExportVentes):
    def formater(self, ventes: Iterable[_Vente]) -> str:
        nombre = 0
        total = Decimal("0")
        for vente in ventes:
            nombre += 1
            total += vente.montant
        return f"{nombre} ligne(s) vendue(s), total {total:.2f} DH"

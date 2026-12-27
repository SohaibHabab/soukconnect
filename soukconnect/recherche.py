"""Recherche par mots entiers dans les noms des produits d'un catalogue."""

import re
import unicodedata
from collections import defaultdict

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

_MOTS_VIDES = frozenset(["d", "de", "du", "des", "l", "la", "le", "les", "un", "une"])
# Tatweel, voyelles brèves, tanwin, shadda, sukun et alif suscrit.
_SIGNES_FACULTATIFS = re.compile(r"[\u0640\u064b-\u0652\u0670]")


def _termes(texte: str) -> set[str]:
    """Applique le même découpage aux noms et aux requêtes."""
    termes = set(mots_normalises(texte)) - _MOTS_VIDES
    # Conserver la hamza des lettres arabes, que sans_accents supprimerait.
    texte = unicodedata.normalize("NFC", _SIGNES_FACULTATIFS.sub("", texte))
    arabe = "".join(c if "\u0600" <= c <= "\u06ff" and c.isalpha() else " " for c in texte)
    termes.update(arabe.split())
    return termes


class IndexTexte:
    """Un index par catalogue, où chaque SKU désigne un seul produit.

    Indexer chaque ajout et réindexer après renommage. Après un retrait,
    reconstruire l'index à partir des produits restants.
    """

    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}
        self._termes_par_sku: dict[str, set[str]] = {}
        self._skus_par_terme: defaultdict[str, set[str]] = defaultdict(set)

    def indexer(self, produit: Produit) -> None:
        """Remplace les associations de ce SKU, même si le même objet a été renommé."""
        sku = produit.sku
        termes = _termes(produit.nom)
        anciens = self._termes_par_sku.get(sku, set())
        for terme in anciens - termes:
            skus = self._skus_par_terme[terme]
            skus.remove(sku)
            if not skus:
                del self._skus_par_terme[terme]
        for terme in termes - anciens:
            self._skus_par_terme[terme].add(sku)
        self._termes_par_sku[sku] = termes
        self._produits[sku] = produit

    def rechercher(self, requete: str) -> list[Produit]:
        """Exige tous les termes utiles et trie par nom, puis par SKU."""
        termes = _termes(requete)
        if not termes or any(terme not in self._skus_par_terme for terme in termes):
            return []

        ensembles = [self._skus_par_terme[terme] for terme in termes]
        ensembles.sort(key=len)
        skus = set.intersection(*ensembles)
        produits = (self._produits[sku] for sku in skus)
        return sorted(produits, key=lambda p: (p.nom, p.sku))

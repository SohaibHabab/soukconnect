"""Avis sur les produits livrés et calcul des notes visibles."""

from collections.abc import Iterable
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.exceptions import ErreurSoukConnect
from soukconnect.produit import Produit

LONGUEUR_MAX_COMMENTAIRE = 500
SEUIL_SIGNALEMENTS = 3


class AvisRefuse(ErreurSoukConnect):
    """La publication ou le signalement de cet avis est impossible."""


@dataclass(frozen=True, eq=False)
class Avis:
    """Un avis conserve son auteur, son produit et son contenu d'origine."""

    client: Client
    produit: Produit
    note: int
    commentaire: str
    _signalements: set[str] = field(default_factory=set, init=False, repr=False)

    def __post_init__(self) -> None:
        if not isinstance(self.client, Client) or not isinstance(self.produit, Produit):
            raise AvisRefuse("Un client et un produit sont requis")
        if isinstance(self.note, bool) or not isinstance(self.note, int) or not 1 <= self.note <= 5:
            raise AvisRefuse("La note doit être un entier de 1 à 5")
        if not isinstance(self.commentaire, str):
            raise AvisRefuse("Le commentaire doit être un texte")
        if len(self.commentaire) > LONGUEUR_MAX_COMMENTAIRE:
            raise AvisRefuse(f"Commentaire limité à {LONGUEUR_MAX_COMMENTAIRE} caractères")

    @property
    def signalements(self) -> set[str]:
        """Une copie empêche de modifier les signalements depuis l'extérieur."""
        return self._signalements.copy()

    @property
    def visible(self) -> bool:
        return len(self._signalements) < SEUIL_SIGNALEMENTS


class ServiceAvis:
    """Conserve les avis d'un catalogue, y compris les avis masqués."""

    def __init__(self) -> None:
        # Produit et Client sont identifiés par le SKU et l'e-mail normalisé.
        self._par_produit: dict[Produit, dict[Client, Avis]] = {}

    def publier(
        self,
        client: Client,
        produit: Produit,
        note: int,
        commentaire: str,
        commandes: Iterable[Commande],
    ) -> Avis:
        """Publie une seule fois si une même commande prouve la livraison au client."""
        avis = Avis(client, produit, note, commentaire)
        if client in self._par_produit.get(produit, {}):
            raise AvisRefuse("Un seul avis par client et par produit")
        if not isinstance(commandes, Iterable) or not any(
            isinstance(commande, Commande)
            and commande.statut is StatutCommande.LIVREE
            and commande.client == client
            and any(ligne.produit == produit for ligne in commande.lignes)
            for commande in commandes
        ):
            raise AvisRefuse("Seul un client qui a reçu ce produit peut le noter")

        self._par_produit.setdefault(produit, {})[client] = avis
        return avis

    def signaler(self, avis: Avis, client: Client) -> None:
        """Compte au plus un signalement par adresse pour un avis publié ici."""
        if not isinstance(client, Client):
            raise AvisRefuse("Un client est requis pour signaler un avis")
        if (
            not isinstance(avis, Avis)
            or self._par_produit.get(avis.produit, {}).get(avis.client) is not avis
        ):
            raise AvisRefuse("Avis inconnu")
        avis._signalements.add(client.email)

    def avis_visibles(self, produit: Produit) -> list[Avis]:
        """Renvoie les avis encore visibles dans l'ordre de publication."""
        return [avis for avis in self._par_produit.get(produit, {}).values() if avis.visible]

    def note_moyenne(self, produit: Produit) -> Decimal | None:
        """Calcule la moyenne des seuls avis visibles et arrondit au dixième."""
        avis = self.avis_visibles(produit)
        if not avis:
            return None
        moyenne = Decimal(sum(a.note for a in avis)) / len(avis)
        return moyenne.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

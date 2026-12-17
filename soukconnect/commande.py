"""Gestion transactionnelle des commandes de SoukConnect."""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from soukconnect.client import Client
from soukconnect.exceptions import PanierVide, TransitionInterdite
from soukconnect.outils import arrondir, formater_prix
from soukconnect.panier import Panier
from soukconnect.produit import Produit, verifier_quantite

SEUIL_LIVRAISON_GRATUITE = Decimal("500")
FRAIS_LIVRAISON = Decimal("35")


class StatutCommande(Enum):
    EN_ATTENTE = "en attente de paiement"
    PAYEE = "payée"
    EXPEDIEE = "expédiée"
    LIVREE = "livrée"
    ANNULEE = "annulée"


TRANSITIONS: dict[StatutCommande, set[StatutCommande]] = {
    StatutCommande.EN_ATTENTE: {
        StatutCommande.PAYEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.PAYEE: {
        StatutCommande.EXPEDIEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.EXPEDIEE: {
        StatutCommande.LIVREE,
    },
    StatutCommande.LIVREE: set(),
    StatutCommande.ANNULEE: set(),
}


@dataclass(frozen=True)
class LigneCommande:
    """Ligne dont le prix et la quantite sont figes."""

    produit: Produit
    prix_unitaire: Decimal
    quantite: int

    def __post_init__(self) -> None:
        verifier_quantite(self.quantite)

        if not isinstance(self.prix_unitaire, Decimal):
            raise TypeError("Le prix unitaire doit etre un Decimal")

        if (
            not self.prix_unitaire.is_finite()
            or self.prix_unitaire <= 0
            or arrondir(self.prix_unitaire) != self.prix_unitaire
        ):
            raise ValueError("Prix unitaire invalide")

    def sous_total(self) -> Decimal:
        return self.prix_unitaire * self.quantite


class Commande:
    """Commande protegee par des invariants transactionnels."""

    _numeros = itertools.count(1001)

    def __init__(self, client: Client, lignes: list[LigneCommande]):
        if not lignes:
            raise PanierVide("Une commande doit contenir au moins une ligne")

        self._client = client
        self._lignes = tuple(lignes)
        self._statut = StatutCommande.EN_ATTENTE
        self._historique = [StatutCommande.EN_ATTENTE]

        self._frais_livraison_figes = (
            Decimal("0") if self.sous_total() > SEUIL_LIVRAISON_GRATUITE else FRAIS_LIVRAISON
        )

        self._reserver_stock()
        self._numero = f"SC-{next(self._numeros)}"

    def _reserver_stock(self) -> None:
        """Reserve toutes les lignes ou restaure le stock."""

        reservees: list[tuple[Produit, int]] = []

        try:
            for ligne in self._lignes:
                ligne.produit.reserver(ligne.quantite)
                reservees.append((ligne.produit, ligne.quantite))

        except Exception:
            for produit, quantite in reversed(reservees):
                produit.liberer(quantite)

            raise

    @classmethod
    def depuis_panier(cls, panier: Panier) -> Commande:
        """Transforme un panier en commande de maniere coherente."""

        if panier.est_vide():
            raise PanierVide("Le panier est vide")

        lignes = [
            LigneCommande(
                produit=ligne.produit,
                prix_unitaire=ligne.produit.prix,
                quantite=ligne.quantite,
            )
            for ligne in panier.lignes
        ]

        commande = cls(panier.client, lignes)

        panier.vider()

        return commande

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LigneCommande, ...]:
        return self._lignes

    @property
    def statut(self) -> StatutCommande:
        return self._statut

    @property
    def historique(self) -> tuple[StatutCommande, ...]:
        return tuple(self._historique)

    def sous_total(self) -> Decimal:
        return sum(
            (ligne.sous_total() for ligne in self._lignes),
            Decimal("0"),
        )

    def frais_livraison(self) -> Decimal:
        return self._frais_livraison_figes

    def total(self) -> Decimal:
        return self.sous_total() + self.frais_livraison()

    def _changer_statut(self, nouveau: StatutCommande) -> None:
        if nouveau not in TRANSITIONS[self._statut]:
            raise TransitionInterdite(
                f"{self._numero} : transition impossible "
                f"de {self._statut.value} vers {nouveau.value}"
            )

        self._statut = nouveau
        self._historique.append(nouveau)

    def payer(self) -> None:
        self._changer_statut(StatutCommande.PAYEE)

    def expedier(self) -> None:
        self._changer_statut(StatutCommande.EXPEDIEE)

    def livrer(self) -> None:
        self._changer_statut(StatutCommande.LIVREE)

    def annuler(self) -> None:
        """Annule la commande et restitue les quantites reservees."""

        self._changer_statut(StatutCommande.ANNULEE)

        for ligne in self._lignes:
            ligne.produit.liberer(ligne.quantite)

    def __repr__(self) -> str:
        return f"Commande({self._numero}, statut={self._statut.name}, total={self.total()})"

    def __str__(self) -> str:
        return f"{self._numero} | {self._statut.value} | {formater_prix(self.total())}"

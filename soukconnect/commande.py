"""Gestion transactionnelle des commandes de SoukConnect."""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from soukconnect.client import Client
from soukconnect.exceptions import PanierVide, TransitionInterdite
from soukconnect.livraison import FRAIS_LIVRAISON as FRAIS_LIVRAISON
from soukconnect.livraison import LivraisonStandard, PolitiqueLivraison
from soukconnect.outils import arrondir, formater_prix
from soukconnect.paiement import MoyenPaiement, RecuPaiement
from soukconnect.panier import Panier
from soukconnect.produit import Produit, verifier_quantite
from soukconnect.remise import PolitiqueRemise, SansRemise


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

    def __init__(
        self,
        client: Client,
        lignes: list[LigneCommande],
        remise: PolitiqueRemise | None = None,
        livraison: PolitiqueLivraison | None = None,
    ) -> None:
        if not lignes:
            raise PanierVide("Une commande doit contenir au moins une ligne")

        self._client = client
        self._lignes = tuple(lignes)
        self._statut = StatutCommande.EN_ATTENTE
        self._historique = [StatutCommande.EN_ATTENTE]
        self._recu: RecuPaiement | None = None

        politique = SansRemise() if remise is None else remise
        brut = sum((ligne.sous_total() for ligne in self._lignes), Decimal("0"))
        net = politique.appliquer(brut)
        if not isinstance(net, Decimal):
            raise TypeError("Le montant après remise doit être un Decimal")
        if not net.is_finite() or not 0 < net <= brut or arrondir(net) != net:
            raise ValueError("Montant après remise invalide")
        self._sous_total_fige = net

        self._poids_kg = sum(
            (ligne.produit.poids_kg * ligne.quantite for ligne in self._lignes),
            Decimal("0"),
        )
        self._delai_livraison_jours = max(
            ligne.produit.delai_livraison_jours() for ligne in self._lignes
        )
        self._livraison = LivraisonStandard() if livraison is None else livraison
        self._frais_livraison_figes: Decimal | None = None
        self.frais_livraison()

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
    def depuis_panier(
        cls,
        panier: Panier,
        remise: PolitiqueRemise | None = None,
        livraison: PolitiqueLivraison | None = None,
    ) -> Commande:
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

        commande = cls(panier.client, lignes, remise=remise, livraison=livraison)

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

    @property
    def recu(self) -> RecuPaiement | None:
        return self._recu

    def sous_total(self) -> Decimal:
        """Montant net convenu à la création, hors livraison."""
        return self._sous_total_fige

    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return self._delai_livraison_jours

    def frais_livraison(self) -> Decimal:
        """Déléguer une seule fois à la création pour préserver le montant convenu."""
        if self._frais_livraison_figes is None:
            frais = self._livraison.frais(self)
            if not isinstance(frais, Decimal):
                raise TypeError("Les frais de livraison doivent être un Decimal")
            if not frais.is_finite() or frais < 0 or arrondir(frais) != frais:
                raise ValueError("Frais de livraison invalides")
            self._frais_livraison_figes = frais
        return self._frais_livraison_figes

    def total(self) -> Decimal:
        return self.sous_total() + self.frais_livraison()

    def _verifier_transition(self, nouveau: StatutCommande) -> None:
        if nouveau not in TRANSITIONS[self._statut]:
            raise TransitionInterdite(
                f"{self._numero} : transition impossible "
                f"de {self._statut.value} vers {nouveau.value}"
            )

    def _changer_statut(self, nouveau: StatutCommande) -> None:
        self._verifier_transition(nouveau)
        self._statut = nouveau
        self._historique.append(nouveau)

    def payer(self, moyen: MoyenPaiement) -> RecuPaiement:
        """PAYEE indique l'acceptation du paiement, même si l'encaissement est différé."""
        self._verifier_transition(StatutCommande.PAYEE)
        self._recu = moyen.payer(self.total())
        self._changer_statut(StatutCommande.PAYEE)
        return self._recu

    def expedier(self) -> None:
        self._changer_statut(StatutCommande.EXPEDIEE)

    def livrer(self) -> None:
        self._changer_statut(StatutCommande.LIVREE)

    def annuler(self) -> None:
        """Restitue le stock et conserve le reçu, sans effectuer de remboursement."""

        self._changer_statut(StatutCommande.ANNULEE)

        for ligne in self._lignes:
            ligne.produit.liberer(ligne.quantite)

    def __repr__(self) -> str:
        return f"Commande({self._numero}, statut={self._statut.name}, total={self.total()})"

    def __str__(self) -> str:
        return f"{self._numero} | {self._statut.value} | {formater_prix(self.total())}"

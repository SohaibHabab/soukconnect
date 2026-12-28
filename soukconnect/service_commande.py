"""Service de commande : une façade qui orchestre panier, stock, paiement et événements."""

from __future__ import annotations

from soukconnect.commande import Commande
from soukconnect.depots import DepotCommandes
from soukconnect.evenements import Evenements
from soukconnect.paiement import MoyenPaiement
from soukconnect.panier import Panier


class ServiceCommande:
    def __init__(self, commandes: DepotCommandes, evenements: Evenements):
        self._commandes = commandes
        self._evenements = evenements

    def passer_commande(self, panier: Panier, moyen: MoyenPaiement) -> Commande:
        lignes_initiales = panier.lignes
        commande = Commande.depuis_panier(panier)
        try:
            commande.payer(moyen)
        except Exception:
            # Sans retour du moyen, la commande est encore en attente.
            # Cette compensation locale ne tranche pas le sort d'un débit externe.
            commande.annuler()
            for ligne in lignes_initiales:
                panier.ajouter(ligne.produit, ligne.quantite)
            raise

        # Après acceptation, une panne ne doit pas provoquer un second paiement.
        self._commandes.ajouter(commande)
        self._evenements.publier("commande_payee", commande)  # stock bas, e-mail…
        return commande

    def expedier(self, numero: str) -> Commande:
        commande = self._commandes.obtenir(numero)
        commande.expedier()
        return commande

    def annuler(self, numero: str) -> Commande:
        commande = self._commandes.obtenir(numero)
        commande.annuler()
        return commande

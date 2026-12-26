"""Cas limites de l'observateur de stock bas (US-32)."""

from dataclasses import FrozenInstanceError
from decimal import Decimal
from typing import Any

import pytest

from soukconnect.alerte_stock import Alerte, AlerteStock
from soukconnect.client import Client
from soukconnect.commande import Commande, LigneCommande, StatutCommande
from soukconnect.cooperative import Cooperative
from soukconnect.evenements import Evenements
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure


@pytest.fixture
def commande_stock_bas(youssef: Client, huile: ProduitEnStock) -> Commande:
    panier = Panier(youssef)
    panier.ajouter(huile, 16)
    return Commande.depuis_panier(panier)


@pytest.mark.parametrize("restant", [5, 6])
def test_pas_d_alerte_au_seuil_ou_au_dessus(
    youssef: Client, huile: ProduitEnStock, restant: int
) -> None:
    panier = Panier(youssef)
    panier.ajouter(huile, huile.stock - restant)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementLivraison())
    observateur = AlerteStock()

    observateur.sur_commande_payee(commande)

    assert huile.stock == restant
    assert observateur.alertes == []


def test_reservation_seule_ne_declenche_pas_d_alerte(
    commande_stock_bas: Commande, huile: ProduitEnStock
) -> None:
    observateur = AlerteStock()
    assert huile.stock == 4
    assert commande_stock_bas.statut is StatutCommande.EN_ATTENTE

    observateur.sur_commande_payee(commande_stock_bas)

    assert observateur.alertes == []


def test_paiement_differe_sans_seconde_reservation(
    commande_stock_bas: Commande, huile: ProduitEnStock, mogador: Cooperative
) -> None:
    bus = Evenements()
    observateur = AlerteStock()
    bus.abonner("commande_payee", observateur.sur_commande_payee)
    lignes = commande_stock_bas.lignes
    assert huile.stock == 4

    recu = commande_stock_bas.payer(PaiementLivraison())
    assert not recu.encaisse
    assert commande_stock_bas.statut is StatutCommande.PAYEE
    assert observateur.alertes == []
    bus.publier("commande_payee", commande_stock_bas)

    assert observateur.alertes == [Alerte(mogador.nom, huile.sku, 4)]
    assert huile.stock == 4
    assert commande_stock_bas.lignes == lignes


def test_observateurs_independants_avec_seuils_differents(
    commande_stock_bas: Commande, huile: ProduitEnStock, mogador: Cooperative
) -> None:
    bus = Evenements()
    standard = AlerteStock()
    urgent = AlerteStock(seuil=4)
    bus.abonner("commande_payee", standard.sur_commande_payee)
    bus.abonner("commande_payee", urgent.sur_commande_payee)
    commande_stock_bas.payer(PaiementLivraison())

    bus.publier("commande_payee", commande_stock_bas)

    assert standard.alertes == [Alerte(mogador.nom, huile.sku, 4)]
    assert urgent.alertes == []


def test_commande_mixte_signale_chaque_stock_bas_a_sa_cooperative(
    youssef: Client, mogador: Cooperative, huile: ProduitEnStock
) -> None:
    safi = Cooperative("Potiers de Safi", "Safi")
    panier = Panier(youssef)
    panier.ajouter(ProduitEnStock("POT-01", "Bol", Decimal("40"), 1, safi))
    panier.ajouter(ProduitNumerique("ATL-01", "Atelier", Decimal("90"), safi))
    panier.ajouter(huile)
    panier.ajouter(ProduitSurMesure("VAS-10", "Vase", Decimal("200"), 7, Decimal("2"), safi))
    panier.ajouter(ProduitEnStock("AML-10", "Amlou", Decimal("85"), 4, mogador), 2)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementLivraison())
    observateur = AlerteStock()

    observateur.sur_commande_payee(commande)

    assert observateur.alertes == [Alerte(safi.nom, "POT-01", 0), Alerte(mogador.nom, "AML-10", 2)]


def test_produit_sans_cooperative_ignore(
    commande_en_attente: Commande, tajine: ProduitEnStock
) -> None:
    assert tajine.stock == 4
    assert tajine.cooperative is None
    commande_en_attente.payer(PaiementLivraison())
    observateur = AlerteStock()

    observateur.sur_commande_payee(commande_en_attente)

    assert observateur.alertes == []


def test_ligne_repetee_une_seule_alerte_par_notification(
    youssef: Client, huile: ProduitEnStock, mogador: Cooperative
) -> None:
    ligne = LigneCommande(huile, huile.prix, 8)
    commande = Commande(youssef, [ligne, ligne])
    commande.payer(PaiementLivraison())
    observateur = AlerteStock()

    observateur.sur_commande_payee(commande)

    assert observateur.alertes == [Alerte(mogador.nom, huile.sku, 4)]


def test_historique_conserve_chaque_stock_apres_reapprovisionnement(
    commande_stock_bas: Commande, huile: ProduitEnStock, mogador: Cooperative
) -> None:
    observateur = AlerteStock()
    commande_stock_bas.payer(PaiementLivraison())
    observateur.sur_commande_payee(commande_stock_bas)

    panier = Panier(commande_stock_bas.client)
    panier.ajouter(huile)
    suivante = Commande.depuis_panier(panier)
    suivante.payer(PaiementLivraison())
    observateur.sur_commande_payee(suivante)
    huile.reapprovisionner(10)

    assert huile.stock == 13
    assert observateur.alertes == [
        Alerte(mogador.nom, huile.sku, 4),
        Alerte(mogador.nom, huile.sku, 3),
    ]


def test_alerte_immuable_et_historique_protege(
    commande_stock_bas: Commande, huile: ProduitEnStock, mogador: Cooperative
) -> None:
    commande_stock_bas.payer(PaiementLivraison())
    observateur = AlerteStock()
    observateur.sur_commande_payee(commande_stock_bas)
    historique = observateur.alertes

    with pytest.raises(FrozenInstanceError):
        historique[0].stock_restant = 14
    historique.clear()

    assert observateur.alertes == [Alerte(mogador.nom, huile.sku, 4)]


@pytest.mark.parametrize("seuil", [0, -1, True, 2.5])
def test_seuil_invalide(seuil: Any) -> None:
    with pytest.raises(ValueError, match="seuil"):
        AlerteStock(seuil)

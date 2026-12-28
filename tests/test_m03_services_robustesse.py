"""Tests complémentaires M03 des contrats B4 à B6, indépendants de l’API."""

from decimal import Decimal
from unittest.mock import Mock
from uuid import UUID

import pytest

from soukconnect.alerte_stock import AlerteStock
from soukconnect.commande import StatutCommande
from soukconnect.depots import DepotCommandes, DepotPaniers, RessourceIntrouvable
from soukconnect.evenements import Evenements
from soukconnect.exceptions import PaiementRefuse, PanierVide, StockInsuffisant, TransitionInterdite
from soukconnect.fabrique_paiement import MoyenPaiementFactory
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleBancaire,
    PasserelleSimulee,
)
from soukconnect.panier import Panier
from soukconnect.service_commande import ServiceCommande

CARTE_TEST = "4111 1111 1111 1111"


def test_paniers_uuid4_identite_et_isolation(youssef, huile):
    depot = DepotPaniers()
    cle, panier = depot.creer(youssef)
    autre_cle, autre = depot.creer(youssef)
    assert cle != autre_cle
    for valeur in (cle, autre_cle):
        identifiant = UUID(valeur)
        assert identifiant.version == 4 and valeur == identifiant.hex
    panier.ajouter(huile)
    assert depot.obtenir(cle) is panier
    assert panier.client is youssef
    assert depot.obtenir(cle).lignes[0].produit is huile
    assert depot.obtenir(autre_cle) is autre and autre.est_vide()
    with pytest.raises(RessourceIntrouvable, match=cle):
        DepotPaniers().obtenir(cle)


def test_commandes_reinsertion_et_liste_independante(commande_en_attente):
    depot = DepotCommandes()
    depot.ajouter(commande_en_attente)
    depot.ajouter(commande_en_attente)
    numero = commande_en_attente.numero
    assert depot.obtenir(numero) is commande_en_attente
    depot.toutes().clear()
    assert depot.toutes() == [commande_en_attente]
    with pytest.raises(RessourceIntrouvable, match=numero):
        DepotCommandes().obtenir(numero)


@pytest.mark.parametrize("depot", [DepotPaniers, DepotCommandes])
@pytest.mark.parametrize("cle", ["", "inconnu"])
def test_identifiant_absent(depot, cle):
    with pytest.raises(RessourceIntrouvable):
        depot().obtenir(cle)


@pytest.fixture
def fabrique():
    return MoyenPaiementFactory(PasserelleSimulee())


@pytest.mark.parametrize(
    ("code", "details", "classe", "encaisse"),
    [
        ("carte", {"numero_carte": CARTE_TEST}, PaiementCarte, True),
        ("livraison", {}, PaiementLivraison, False),
        ("mobile", {"telephone": "0612345678"}, PaiementMobile, True),
        ("virement", {}, PaiementVirement, False),
    ],
)
def test_quatre_moyens(fabrique, code, details, classe, encaisse):
    moyen = fabrique.creer(code, details)
    assert isinstance(moyen, classe)
    recu = moyen.payer(Decimal("80"))
    assert recu.encaisse is encaisse
    assert recu.montant == Decimal("80")
    assert recu.moyen == moyen.libelle
    for valeur in details.values():
        assert valeur not in repr(recu)
        assert valeur not in repr(moyen)
        assert valeur not in repr(vars(fabrique))


def test_fabrique_extension_et_code_inconnu(fabrique):
    assert fabrique.codes() == ["carte", "livraison", "mobile", "virement"]
    with pytest.raises(ValueError, match="Moyen de paiement inconnu : futur"):
        fabrique.creer("futur", {})
    moyen = PaiementVirement()
    fabrique.enregistrer("futur", lambda details: moyen)
    assert fabrique.creer("futur", {}) is moyen
    assert "futur" not in MoyenPaiementFactory(PasserelleSimulee()).codes()


@pytest.fixture
def circuit():
    depot = DepotCommandes()
    bus = Evenements()
    notifications = []
    alertes = AlerteStock()
    bus.abonner("commande_payee", notifications.append)
    bus.abonner("commande_payee", alertes.sur_commande_payee)
    return depot, bus, notifications, alertes


@pytest.mark.parametrize(
    ("code", "details"),
    [
        ("carte", {}),
        ("carte", {"numero_carte": "4111111111111112"}),
        ("mobile", {}),
        ("mobile", {"telephone": "123"}),
    ],
)
def test_validation_avant_commande(fabrique, code, details):
    with pytest.raises(ValueError):
        fabrique.creer(code, details)


def test_succes_ordre_recu_et_notification_unique(circuit, youssef, huile):
    depot, bus, notifications, alertes = circuit
    paniers = DepotPaniers()
    cle, panier = paniers.creer(youssef)
    _, autre = paniers.creer(youssef)
    panier.ajouter(huile, 16)
    autre.ajouter(huile, 2)
    banque = PasserelleSimulee()
    moyen = MoyenPaiementFactory(banque).creer("carte", {"numero_carte": CARTE_TEST})
    suivi = Mock(wraps=depot)

    def verifier_enregistrement(commande):
        assert depot.obtenir(commande.numero) is commande
        assert commande.statut is StatutCommande.PAYEE
        assert commande.recu.reference == "TX-000001"

    bus.abonner("commande_payee", verifier_enregistrement)
    service = ServiceCommande(suivi, bus)
    commande = service.passer_commande(panier, moyen)
    suivi.ajouter.assert_called_once_with(commande)
    assert banque.operations == [("tok-1111", Decimal("2398.40"))]
    assert commande.recu.montant == commande.total() == Decimal("2398.40")
    assert commande.client is youssef
    assert paniers.obtenir(cle).est_vide() and autre.quantite_de(huile) == 2
    assert huile.stock == 4
    assert [(a.sku, a.stock_restant) for a in alertes.alertes] == [(huile.sku, 4)]
    assert service.expedier(commande.numero) is commande
    assert commande.statut is StatutCommande.EXPEDIEE
    with pytest.raises(TransitionInterdite):
        service.annuler(commande.numero)
    assert notifications == [commande]


def test_annulation_apres_paiement_conserve_le_recu(circuit, panier_rempli, huile, tajine):
    depot, bus, notifications, _ = circuit
    service = ServiceCommande(depot, bus)
    commande = service.passer_commande(panier_rempli, PaiementVirement())
    recu = commande.recu
    assert service.annuler(commande.numero) is commande
    assert commande.statut is StatutCommande.ANNULEE
    assert commande.recu is recu and not recu.encaisse
    assert (huile.stock, tajine.stock) == (20, 5)
    assert notifications == [commande]


@pytest.mark.parametrize("incident", [PaiementRefuse("refus"), TimeoutError("délai dépassé")])
def test_erreur_passerelle_compensation_locale(
    circuit, panier_rempli, huile, tajine, atelier_en_ligne, incident
):
    depot, bus, notifications, alertes = circuit
    banque = Mock(spec=PasserelleBancaire)
    moyen = MoyenPaiementFactory(banque).creer("carte", {"numero_carte": CARTE_TEST})
    panier_rempli.changer_quantite(huile, 16)
    panier_rempli.ajouter(atelier_en_ligne)
    avant = panier_rempli.lignes

    def interrompre(jeton, montant):
        assert (huile.stock, tajine.stock) == (4, 4)
        assert panier_rempli.est_vide()
        raise incident

    banque.debiter.side_effect = interrompre
    with pytest.raises(type(incident)) as erreur:
        ServiceCommande(depot, bus).passer_commande(panier_rempli, moyen)
    assert erreur.value is incident
    banque.debiter.assert_called_once_with("tok-1111", Decimal("2768.40"))
    assert panier_rempli.lignes == avant
    for actuelle, initiale in zip(panier_rempli.lignes, avant, strict=True):
        assert actuelle.produit is initiale.produit
    assert (huile.stock, tajine.stock) == (20, 5)
    assert depot.toutes() == notifications == alertes.alertes == []


def test_refus_livraison_puis_reprise_unique(circuit, youssef, huile, tapis_sur_mesure):
    depot, bus, notifications, alertes = circuit
    panier = Panier(youssef)
    panier.ajouter(huile, 17)
    panier.ajouter(tapis_sur_mesure)
    avant = panier.lignes
    service = ServiceCommande(depot, bus)
    with pytest.raises(PaiementRefuse):
        service.passer_commande(panier, PaiementLivraison())
    assert panier.lignes == avant and huile.stock == 20
    assert depot.toutes() == notifications == alertes.alertes == []
    commande = service.passer_commande(panier, PaiementVirement())
    assert depot.toutes() == notifications == [commande]
    assert panier.est_vide() and huile.stock == 3
    assert len(alertes.alertes) == 1


@pytest.mark.parametrize("vide", [True, False])
def test_creation_impossible_sans_paiement(circuit, panier_rempli, huile, tajine, vide):
    depot, bus, notifications, alertes = circuit
    if vide:
        panier_rempli.vider()
    else:
        tajine.reserver(5)
    avant = panier_rempli.lignes
    stocks = huile.stock, tajine.stock
    moyen = Mock(spec=PaiementLivraison)
    with pytest.raises(PanierVide if vide else StockInsuffisant):
        ServiceCommande(depot, bus).passer_commande(panier_rempli, moyen)
    moyen.payer.assert_not_called()
    assert (huile.stock, tajine.stock) == stocks
    assert panier_rempli.lignes == avant
    assert depot.toutes() == notifications == alertes.alertes == []


def test_echec_enregistrement_apres_debit_ne_rejoue_pas_le_paiement(circuit, panier_rempli):
    depot, bus, notifications, _ = circuit
    indisponible = Mock(wraps=depot)
    indisponible.ajouter.side_effect = OSError("dépôt indisponible")
    banque = PasserelleSimulee()
    with pytest.raises(OSError, match="indisponible"):
        ServiceCommande(indisponible, bus).passer_commande(
            panier_rempli, PaiementCarte(CARTE_TEST, banque)
        )
    indisponible.ajouter.assert_called_once()
    commande = indisponible.ajouter.call_args.args[0]
    assert commande.statut is StatutCommande.PAYEE
    assert commande.recu.encaisse and len(banque.operations) == 1
    assert panier_rempli.est_vide()
    assert depot.toutes() == notifications == []


def test_erreur_observateur_apres_enregistrement(circuit, panier_rempli):
    depot, bus, notifications, _ = circuit
    observateur = Mock(side_effect=RuntimeError("observateur indisponible"))
    bus.abonner("commande_payee", observateur)
    with pytest.raises(RuntimeError, match="observateur indisponible"):
        ServiceCommande(depot, bus).passer_commande(panier_rempli, PaiementVirement())
    (commande,) = depot.toutes()
    assert commande.statut is StatutCommande.PAYEE
    assert notifications == [commande]
    observateur.assert_called_once_with(commande)

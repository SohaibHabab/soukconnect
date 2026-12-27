"""US-36 · Priorité de la gratuité et conservation des montants historiques."""

from decimal import Decimal
from unittest.mock import Mock

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande, LigneCommande
from soukconnect.exceptions import PanierVide
from soukconnect.livraison import LivraisonParVille, LivraisonStandard
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock
from soukconnect.remise import RemiseRamadan


@pytest.mark.parametrize(
    ("ville", "frais"),
    [
        ("  cAsAbLaNcA  ", "25"),
        (" RABAT ", "25"),
        ("FÈS", "35"),
        ("Fes", "35"),
        ("SETTAT", "35"),
        ("Rábat", "35"),
        ("Casa blanca", "35"),
        ("", "35"),
        ("   ", "35"),
    ],
)
def test_seuls_les_noms_partenaires_activent_la_reduction(huile, ville, frais):
    client = Client("Client", "client@example.ma", ville)
    commande = Commande(
        client, [LigneCommande(huile, huile.prix, 1)], livraison=LivraisonParVille()
    )
    assert commande.frais_livraison() == Decimal(frais)
    assert commande.total() == huile.prix + Decimal(frais)


@pytest.mark.parametrize("ville", [None, 42])
def test_ville_non_textuelle_refusee_par_client(ville):
    with pytest.raises((TypeError, AttributeError)):
        Client("Client", "client@example.ma", ville)


@pytest.mark.parametrize(
    ("prix", "net", "frais"),
    [
        ("499.99", "499.99", "25"),
        ("500.00", "500.00", "25"),
        ("500.004", "500.00", "25"),
        ("500.005", "500.01", "0"),
    ],
)
def test_seuil_strict_apres_arrondi(youssef, prix, net, frais):
    produit = ProduitEnStock("ART-01", "Article", Decimal(prix), 1)
    panier = Panier(youssef)
    panier.ajouter(produit)
    commande = Commande.depuis_panier(panier, livraison=LivraisonParVille())
    assert commande.sous_total() == Decimal(net)
    assert commande.frais_livraison() == Decimal(frais)
    assert commande.total() == Decimal(net) + Decimal(frais)


def test_panier_vide_avant_appel_de_la_politique(youssef):
    politique = Mock(spec=LivraisonParVille)
    with pytest.raises(PanierVide):
        Commande.depuis_panier(Panier(youssef), livraison=politique)
    politique.frais.assert_not_called()


def test_standard_par_defaut_et_tarif_optionnel(youssef, huile):
    ligne = LigneCommande(huile, huile.prix, 1)
    ancienne = Commande(youssef, [ligne])
    standard = Commande(youssef, [ligne], livraison=LivraisonStandard())
    partenaire = Commande(youssef, [ligne], livraison=LivraisonParVille())
    assert partenaire.total() == Decimal("174.90")
    assert ancienne.total() == standard.total() == Decimal("184.90")
    assert ancienne.frais_livraison() == Decimal("35")


def test_remise_avant_livraison_et_frais_figes(panier_rempli, huile, tajine):
    politique = Mock(wraps=LivraisonParVille())
    commande = Commande.depuis_panier(panier_rempli, RemiseRamadan(), livraison=politique)
    assert panier_rempli.est_vide()
    assert commande.sous_total() == Decimal("441.83")
    assert commande.frais_livraison() == Decimal("25")
    assert commande.total() == Decimal("466.83")
    assert (huile.stock, tajine.stock) == (18, 4)
    assert (huile.prix, tajine.prix) == (Decimal("149.90"), Decimal("220"))
    politique.frais.return_value = Decimal("35")
    huile.prix = Decimal("220")
    recu = commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()
    assert recu.montant == commande.total() == Decimal("466.83")
    assert commande.frais_livraison() == Decimal("25")
    assert [ligne.quantite for ligne in commande.lignes] == [2, 1]
    assert (huile.stock, tajine.stock) == (18, 4)
    politique.frais.assert_called_once_with(commande)


def test_mixte_physique_numerique_et_annulation(youssef, huile, atelier_en_ligne):
    panier = Panier(youssef)
    panier.ajouter(atelier_en_ligne)
    panier.ajouter(huile)
    commande = Commande.depuis_panier(panier, livraison=LivraisonParVille())
    assert commande.total() == Decimal("324.90")
    commande.annuler()
    assert commande.total() == Decimal("324.90")
    assert huile.stock == 20


@pytest.mark.parametrize(
    ("invalide", "erreur"),
    [
        (25.0, TypeError),
        (Decimal("NaN"), ValueError),
        (Decimal("-1"), ValueError),
        (Decimal("0.001"), ValueError),
    ],
)
def test_frais_invalides_avant_reservation(panier_rempli, huile, tajine, invalide, erreur):
    politique = Mock(spec=LivraisonParVille)
    politique.frais.return_value = invalide
    avant = panier_rempli.lignes
    with pytest.raises(erreur):
        Commande.depuis_panier(panier_rempli, livraison=politique)
    assert panier_rempli.lignes == avant
    assert panier_rempli.sous_total() == Decimal("519.80")
    assert (huile.stock, tajine.stock) == (20, 5)

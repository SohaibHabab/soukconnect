"""US-34 · Identité, isolation, capacité et intégrité des favoris."""

from decimal import Decimal

import pytest

from soukconnect.avis import ServiceAvis
from soukconnect.catalogue import Catalogue
from soukconnect.client import Client
from soukconnect.favoris import TAILLE_MAXIMALE, ListeFavoris, ListeFavorisPleine
from soukconnect.paiement import PaiementLivraison
from soukconnect.produit import ProduitEnStock, ProduitNumerique


def test_retrait_absent_sur_liste_vide_puis_non_vide(huile, tajine):
    favoris = ListeFavoris()
    assert favoris.produits() == []
    assert huile not in favoris
    favoris.retirer(huile)
    favoris.ajouter(tajine)
    favoris.retirer(huile)
    assert favoris.produits() == [tajine]
    favoris.retirer(tajine)
    favoris.retirer(tajine)
    assert favoris.produits() == []


def test_reajout_en_fin_de_liste_pour_les_trois_familles(huile, tapis_sur_mesure, atelier_en_ligne):
    favoris = ListeFavoris()
    for produit in (huile, tapis_sur_mesure, atelier_en_ligne):
        assert favoris.ajouter(produit) is True
        assert produit in favoris
    favoris.retirer(tapis_sur_mesure)
    assert favoris.ajouter(tapis_sur_mesure) is True
    assert favoris.produits() == [huile, atelier_en_ligne, tapis_sur_mesure]


def test_meme_sku_preserve_la_reference_et_sa_position(huile, tajine):
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    favoris.ajouter(tajine)
    alias = ProduitEnStock(huile.sku, "Autre libellé", Decimal("75"))
    assert alias in favoris
    assert favoris.ajouter(alias) is False
    assert favoris.produits() == [huile, tajine]
    assert favoris.produits()[0] is huile
    favoris.retirer(alias)
    assert huile not in favoris
    assert favoris.produits() == [tajine]


def test_meme_nom_sku_distinct_et_stock_nul(huile):
    autre = ProduitEnStock("ARG-500", huile.nom, huile.prix, stock=0)
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    assert favoris.ajouter(autre) is True
    assert favoris.produits() == [huile, autre]
    assert autre.stock == 0


@pytest.mark.parametrize("invalide", [None, "ARG-250"])
def test_seul_un_produit_peut_etre_ajoute(huile, invalide):
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    assert invalide not in favoris
    with pytest.raises(TypeError):
        favoris.ajouter(invalide)
    assert favoris.produits() == [huile]


def test_liste_pleine_doublon_refus_sans_mutation_et_place_liberee(huile):
    favoris = ListeFavoris()
    assert TAILLE_MAXIMALE == 50
    produits = [ProduitNumerique(f"NUM-{i:02d}", f"Cours {i}", Decimal("20")) for i in range(50)]
    for produit in produits:
        assert favoris.ajouter(produit) is True
    assert favoris.ajouter(produits[0]) is False
    with pytest.raises(ListeFavorisPleine):
        favoris.ajouter(huile)
    assert favoris.produits() == produits
    assert huile not in favoris
    favoris.retirer(produits[0])
    assert favoris.ajouter(huile) is True
    assert favoris.produits() == [*produits[1:], huile]


def test_listes_par_client_et_acces_par_email_normalise(youssef, huile, tajine):
    fatima = Client("Fatima", "fatima@example.ma", "Rabat")
    alias = Client("Y.", youssef.email.upper(), "Settat")
    # Comme le constructeur est sans argument, l'appelant fournit l'association.
    listes = {youssef: ListeFavoris(), fatima: ListeFavoris()}
    listes[youssef].ajouter(huile)
    assert listes[fatima].produits() == []
    listes[fatima].ajouter(huile)
    listes[alias].ajouter(tajine)
    listes[fatima].retirer(huile)
    assert listes[youssef].produits() == [huile, tajine]
    assert listes[fatima].produits() == []


def test_meme_sku_dans_deux_catalogues_independants(huile):
    autre = ProduitEnStock(huile.sku, "Miel", Decimal("80"), 4)
    premier, second = Catalogue(), Catalogue()
    premier.ajouter(huile)
    second.ajouter(autre)
    gauche, droite = ListeFavoris(), ListeFavoris()
    gauche.ajouter(premier.trouver(huile.sku))
    droite.ajouter(second.trouver(autre.sku))
    assert gauche.produits()[0] is huile
    assert droite.produits()[0] is autre
    gauche.retirer(huile)
    assert droite.produits()[0] is autre


def test_consultation_protege_la_liste_et_reflete_le_renommage(huile, tajine):
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    resultat = favoris.produits()
    resultat.clear()
    resultat.append(tajine)
    huile.nom = "Huile renommée"
    assert favoris.produits() == [huile]
    assert favoris.produits()[0] is huile
    assert favoris.produits()[0].nom == "Huile renommée"


def test_retrait_du_catalogue_puis_reutilisation_du_sku(huile):
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    catalogue.retirer(huile.sku)
    assert favoris.produits()[0] is huile
    remplacement = ProduitNumerique(huile.sku, "Fiche produit", Decimal("10"))
    catalogue.ajouter(remplacement)
    assert favoris.ajouter(remplacement) is False
    assert favoris.produits()[0] is huile
    favoris.retirer(huile)
    assert favoris.ajouter(remplacement) is True
    assert favoris.produits()[0] is remplacement
    assert catalogue.trouver(huile.sku) is remplacement


def test_favoris_sans_effet_sur_catalogue_commande_ou_avis(
    commande_en_attente, youssef, huile, tajine, mogador
):
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    catalogue.ajouter(tajine)
    commande = commande_en_attente
    commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()
    avis = ServiceAvis()
    publication = avis.publier(youssef, huile, 5, "Excellent", [commande])
    articles = [(p.sku, p.nom, p.prix, p.stock) for p in catalogue]
    historique = (commande.statut, commande.historique, commande.lignes, commande.total())

    favoris = ListeFavoris()
    favoris.ajouter(huile)
    favoris.ajouter(tajine)
    favoris.retirer(huile)
    assert favoris.produits() == [tajine]

    assert [(p.sku, p.nom, p.prix, p.stock) for p in catalogue] == articles
    assert catalogue.trouver(huile.sku) is huile
    assert catalogue.par_cooperative(mogador.nom) == [huile]
    assert (commande.statut, commande.historique, commande.lignes, commande.total()) == historique
    assert avis.avis_visibles(huile) == [publication]
    assert publication.signalements == set()
    assert avis.note_moyenne(huile) == Decimal("5.0")

"""Compléments aux scénarios d'acceptation du moteur de recherche."""

from decimal import Decimal

import pytest

from soukconnect.catalogue import Catalogue
from soukconnect.cooperative import Cooperative
from soukconnect.produit import ProduitEnStock
from soukconnect.recherche import IndexTexte


def test_index_vide_puis_ajout(huile):
    index = IndexTexte()
    assert index.rechercher("argan") == []
    index.indexer(huile)
    assert index.rechercher("argan") == [huile]


@pytest.mark.parametrize("requete", ["", "   \t", "… !? —", "DE LA", "l’ d'"])
def test_sans_mot_utile(requete):
    index = IndexTexte()
    index.indexer(ProduitEnStock("HUI-01", "L’huile de la vallée d’Ourika", Decimal("75")))
    assert index.rechercher(requete) == []


@pytest.mark.parametrize(
    "requete",
    ["L'HUILE D’ARGAN", "  argan   huile ", "huile-de-la-vallée", "250 ML", "valle\u0301e"],
)
def test_normalisation_identique_du_nom_et_de_la_requete(huile, requete):
    huile.nom = "L’huile d'argan de la VALLÉE – 250-ml"
    index = IndexTexte()
    index.indexer(huile)
    assert index.rechercher(requete) == [huile]


@pytest.mark.parametrize("requete", ["argan absent", "argan safi", "arga", "25", "ARG", "Mogador"])
def test_exige_chaque_mot_entier_dans_le_nom(huile, tajine, requete):
    index = IndexTexte()
    index.indexer(huile)
    index.indexer(tajine)
    assert index.rechercher(requete) == []


def test_intersection_sans_doublons_et_sans_reduire_les_recherches_suivantes(huile):
    index = IndexTexte()
    autre = ProduitEnStock("ARG-500", "Huile d'argan 500 ml", Decimal("200"))
    index.indexer(autre)
    index.indexer(huile)
    index.indexer(huile)
    assert index.rechercher("250 argan huile argan") == [huile]
    assert index.rechercher("huile argan 250") == [huile]
    assert index.rechercher("argan") == [huile, autre]


def test_tri_par_nom_puis_sku_pour_les_homonymes():
    index = IndexTexte()
    for sku, nom in [("THE-20", "Thé vert"), ("THE-10", "Thé vert"), ("THE-30", "Thé noir")]:
        index.indexer(ProduitEnStock(sku, nom, Decimal("25")))
    assert [p.sku for p in index.rechercher("the")] == ["THE-30", "THE-10", "THE-20"]


def test_resultat_independant_et_objets_originaux(huile, tapis_sur_mesure, atelier_en_ligne):
    catalogue = Catalogue()
    index = IndexTexte()
    for produit in (huile, tapis_sur_mesure, atelier_en_ligne):
        catalogue.ajouter(produit)
    avant = [(p.sku, p.nom, p.prix) for p in catalogue]
    stock = huile.stock
    for produit in catalogue:
        index.indexer(produit)

    resultat = index.rechercher("huile")
    assert resultat[0] is huile
    resultat.clear()
    assert index.rechercher("huile") == [huile]
    assert index.rechercher("azilal")[0] is tapis_sur_mesure
    assert index.rechercher("tissage")[0] is atelier_en_ligne
    assert [(p.sku, p.nom, p.prix) for p in catalogue] == avant
    assert huile.stock == stock


def test_meme_sku_dans_deux_catalogues_independants(huile):
    autre = ProduitEnStock(huile.sku, "Miel", Decimal("80"), 3, Cooperative("Atlas", "Ifrane"))
    premier, second = IndexTexte(), IndexTexte()
    premier.indexer(huile)
    second.indexer(autre)
    assert premier.rechercher("huile")[0] is huile
    assert premier.rechercher("miel") == []
    assert second.rechercher("huile") == []
    assert second.rechercher("miel")[0] is autre


def test_reindexer_apres_renommage_preserve_les_termes_partages(huile):
    index = IndexTexte()
    autre = ProduitEnStock("ARG-310", "Amlou à l’argan", Decimal("89"))
    index.indexer(huile)
    index.indexer(autre)
    huile.nom = "Huile de noix"
    index.indexer(huile)
    assert index.rechercher("250") == []
    assert index.rechercher("argan") == [autre]
    assert index.rechercher("huile noix") == [huile]


def test_reindexer_un_sku_remplace_aussi_la_reference(huile):
    index = IndexTexte()
    index.indexer(huile)
    nouvelle = ProduitEnStock(huile.sku, "Huile de sésame", Decimal("60"))
    index.indexer(nouvelle)
    assert index.rechercher("argan") == []
    assert index.rechercher("huile")[0] is nouvelle


def test_reconstruction_apres_retrait_du_catalogue(huile, tajine):
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    catalogue.ajouter(tajine)
    initial = IndexTexte()
    for produit in catalogue:
        initial.indexer(produit)
    catalogue.retirer(huile.sku)
    assert initial.rechercher("argan") == [huile]
    reconstruit = IndexTexte()
    for produit in catalogue:
        reconstruit.indexer(produit)
    assert reconstruit.rechercher("argan") == []
    assert reconstruit.rechercher("safi") == [tajine]


@pytest.mark.parametrize(
    "requete",
    ["أركان", "زيت أركان", "أَرْكَان، زَيْت", "زيت ا\u0654ركان", "BIO زيت", "زيت bio 250"],
)
def test_arabe_diacritiques_tatweel_ponctuation_et_texte_mixte(huile, requete):
    huile.nom = "زَيْــت، أركان Bio 250 ml"
    index = IndexTexte()
    index.indexer(huile)
    index.indexer(ProduitEnStock("OLI-10", "زيت زيتون", Decimal("85")))
    assert index.rechercher(requete) == [huile]


def test_tous_les_mots_arabes_sont_requis():
    index = IndexTexte()
    amlou = ProduitEnStock("AML-10", "أملو عسل", Decimal("50"))
    miel = ProduitEnStock("MIE-10", "عسل زعفران", Decimal("65"))
    index.indexer(amlou)
    index.indexer(miel)
    assert index.rechercher("عسل") == [amlou, miel]
    assert index.rechercher("زعفران عسل") == [miel]
    assert index.rechercher("عسل أملو") == [amlou]
    assert index.rechercher("أملو زعفران") == []


def test_pas_de_traduction_ni_de_fusion_des_lettres(huile):
    index = IndexTexte()
    index.indexer(huile)
    assert index.rechercher("زيت") == []
    assert index.rechercher("argan زيت") == []
    index.indexer(ProduitEnStock("ARG-99", "أركان", Decimal("60")))
    assert index.rechercher("اركان") == []
    assert index.rechercher("إركان") == []

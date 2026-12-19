"""Unicité des noms entre catégories voisines et des SKU dans un arbre."""

from decimal import Decimal

import pytest

from soukconnect.categories import Categorie
from soukconnect.produit import ProduitEnStock, ProduitNumerique


def test_renommer_actualise_les_chemins_sans_deplacer_la_branche():
    racine = Categorie("Catalogue")
    branche = racine.ajouter_sous_categorie("Terroir")
    feuille = branche.ajouter_sous_categorie("Huiles")
    voisine = racine.ajouter_sous_categorie("Poterie")

    branche.nom = "  Argan  "
    assert branche.nom == "Argan"
    branche.nom = "Argan"  # Réutiliser son propre nom est permis.

    assert racine.enfants == (branche, voisine)
    assert racine.trouver("Terroir") is None
    assert racine.trouver("Argan") is branche
    assert feuille.chemin() == "Catalogue › Argan › Huiles"
    with pytest.raises(ValueError):
        racine.ajouter_sous_categorie(" Argan ")


def test_renommer_comme_une_categorie_voisine_echoue_sans_mutation():
    racine = Categorie("Catalogue")
    racine.ajouter_sous_categorie("Terroir")
    autre = racine.ajouter_sous_categorie("Décoration")
    avant = racine.afficher()

    with pytest.raises(ValueError):
        autre.nom = "  Terroir "

    assert racine.afficher() == avant
    assert racine.trouver("Décoration") is autre


def test_le_meme_nom_reste_permis_sous_deux_parents_distincts():
    racine = Categorie("Catalogue")
    maison = racine.ajouter_sous_categorie("Maison")
    jardin = racine.ajouter_sous_categorie("Jardin")
    premier = maison.ajouter_sous_categorie("Tapis")
    second = jardin.ajouter_sous_categorie("Textile")

    second.nom = "Tapis"

    assert racine.trouver("Tapis") is premier
    assert jardin.trouver("Tapis") is second


@pytest.mark.parametrize("nom", ["", " \t ", None])
def test_un_nom_invalide_ne_remplace_pas_le_nom_existant(nom):
    racine = Categorie("Catalogue")
    with pytest.raises(ValueError):
        racine.nom = nom
    assert racine.nom == "Catalogue"


@pytest.mark.parametrize(
    ("origine", "cible"),
    [
        ("Huiles", "Huiles"),
        ("Catalogue", "Huiles"),
        ("Huiles", "Catalogue"),
        ("Huiles", "Amlou"),
    ],
)
def test_refuser_un_doublon_preserve_le_stock_et_le_classement(origine, cible):
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    huiles = terroir.ajouter_sous_categorie("Huiles")
    amlou = terroir.ajouter_sous_categorie("Amlou")
    categories = {c.nom: c for c in (racine, huiles, amlou)}
    huile = ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 10)
    categories[origine].ajouter_produit(huile)
    avant = racine.afficher()

    with pytest.raises(ValueError, match="ARG-250"):
        categories[cible].ajouter_produit(huile)

    assert racine.afficher() == avant
    assert racine.nombre_produits() == 1
    assert racine.valeur_stock() == Decimal("1499.00")
    assert racine.tous_les_produits() == [huile]
    assert categories[origine].produits == (huile,)


def test_un_autre_objet_de_meme_sku_ne_remplace_pas_le_produit_initial():
    racine = Categorie("Catalogue")
    huile = ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 10)
    racine.ajouter_produit(huile)
    cadeaux = racine.ajouter_sous_categorie("Cadeaux")
    doublon = ProduitEnStock("ARG-250", "Autre huile", Decimal("1"), 1)

    with pytest.raises(ValueError, match="ARG-250"):
        cadeaux.ajouter_produit(doublon)

    assert racine.produits[0] is huile
    assert cadeaux.produits == ()
    atelier = ProduitNumerique("ATL-01", "Atelier", Decimal("149.90"))
    cadeaux.ajouter_produit(atelier)
    assert racine.tous_les_produits() == [huile, atelier]
    assert racine.valeur_stock() == Decimal("1499.00")


def test_deux_arbres_independants_peuvent_contenir_le_meme_sku():
    premier = Categorie("Catalogue")
    second = Categorie("Catalogue")
    premier.ajouter_produit(ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 10))
    second.ajouter_produit(ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 1))
    assert premier.valeur_stock() == Decimal("1499.00")
    assert second.valeur_stock() == Decimal("149.90")

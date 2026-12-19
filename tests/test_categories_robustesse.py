"""Renommage des catégories et unicité des noms sous un même parent."""

import pytest

from soukconnect.categories import Categorie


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

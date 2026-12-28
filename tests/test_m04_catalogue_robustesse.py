"""Tests complémentaires M04 du catalogue et de l'assemblage en mémoire."""

from decimal import Decimal

import pytest

from soukconnect.catalogue import Catalogue, ProduitIntrouvable
from soukconnect.categories import Categorie
from soukconnect.depots import RessourceIntrouvable
from soukconnect.donnees_demo import creer_catalogue, creer_etat_demo
from soukconnect.favoris import ListeFavoris
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure
from soukconnect.service_catalogue import ServiceCatalogue


@pytest.fixture
def service():
    return ServiceCatalogue(*creer_catalogue())


def test_cooperatives_et_identite_des_publications(service):
    catalogue = service.catalogue
    assert len(catalogue) == len({p.sku for p in catalogue}) == 12
    cooperatives = {p.cooperative for p in catalogue}
    assert len(cooperatives) == 4
    assert {(c.nom, c.ville, len(c.produits)) for c in cooperatives} == {
        ("Coopérative Argan Mogador", "Essaouira", 5),
        ("Coopérative Fakhar Safi", "Safi", 2),
        ("Coopérative Zarbia Azilal", "Azilal", 3),
        ("Coopérative Jeld Fès", "Fès", 2),
    }
    for coop in cooperatives:
        for produit in coop.produits:
            assert produit.cooperative is coop
            assert produit is catalogue.trouver(produit.sku)


@pytest.mark.parametrize(
    ("sku", "nom", "prix", "stock", "poids", "jours", "categorie", "ville"),
    [
        (
            "ARG-250",
            "Huile d'argan cosmétique 250 ml",
            "149.90",
            40,
            "0.4",
            3,
            "Huiles",
            "Essaouira",
        ),
        ("ARG-260", "Huile d'argan alimentaire 250 ml", "139", 25, "0.4", 3, "Huiles", "Essaouira"),
        ("ARG-500", "Huile d'argan cosmétique 500 ml", "269", 6, "0.7", 3, "Huiles", "Essaouira"),
        ("ARG-310", "Amlou aux amandes 300 g", "89", 30, "0.4", 3, "Amlou", "Essaouira"),
        ("POT-12", "Tajine de Safi émaillé", "220", 8, "2.5", 3, "Poterie", "Safi"),
        ("POT-20", "Service à thé en céramique", "340", 4, "1.8", 3, "Poterie", "Safi"),
        ("TAP-01", "Tapis Azilal 2 × 1 m", "1200", 3, "5", 3, "Tapis", "Azilal"),
        ("TAP-90", "Tapis Azilal sur mesure", "2400", None, "6", 24, "Tapis", "Azilal"),
        ("CUI-07", "Babouches en cuir de Fès", "180", 15, "0.6", 3, "Maroquinerie", "Fès"),
        ("CUI-15", "Sac en cuir tanné à la main", "650", 5, "0.9", 3, "Maroquinerie", "Fès"),
        (
            "ATL-01",
            "Atelier en ligne : initiation au tissage",
            "150",
            None,
            "0",
            0,
            "Ateliers en ligne",
            "Azilal",
        ),
        (
            "ATL-02",
            "Guide des recettes à l'argan",
            "49",
            None,
            "0",
            0,
            "Ateliers en ligne",
            "Essaouira",
        ),
    ],
)
def test_donnees_b8(service, sku, nom, prix, stock, poids, jours, categorie, ville):
    produit = service.catalogue.trouver(sku)
    assert produit.nom == nom
    assert isinstance(produit.prix, Decimal) and produit.prix == Decimal(prix)
    assert produit.poids_kg == Decimal(poids)
    assert produit.delai_livraison_jours() == jours
    assert produit.cooperative.ville == ville
    assert service.categorie_de(produit) == categorie
    assert any(p is produit for p in service.categories.trouver(categorie).produits)
    if stock is not None:
        assert isinstance(produit, ProduitEnStock)
        assert produit.stock == stock
    elif jours:
        assert isinstance(produit, ProduitSurMesure)
    else:
        assert isinstance(produit, ProduitNumerique)


def test_arbre_et_descendants(service):
    racine = service.categories
    assert racine.nom == "Catalogue"
    assert racine.nombre_produits() == 12
    assert [(c.nom, c.nombre_produits()) for c in racine.enfants] == [
        ("Terroir", 4),
        ("Décoration", 4),
        ("Maroquinerie", 2),
        ("Ateliers en ligne", 2),
    ]
    assert racine.trouver("Huiles").chemin() == "Catalogue › Terroir › Argan › Huiles"
    assert racine.trouver("Amlou").parent is racine.trouver("Argan")
    assert [p.sku for p in service.rechercher(categorie="Terroir")] == [
        "ARG-310",
        "ARG-260",
        "ARG-250",
        "ARG-500",
    ]
    assert [p.sku for p in service.rechercher(categorie="Décoration")] == [
        "POT-12",
        "POT-20",
        "TAP-01",
        "TAP-90",
    ]


def test_liste_triee_sans_mutation_du_catalogue(service):
    avant = list(service.catalogue)
    produits = service.rechercher()
    assert produits == sorted(avant, key=lambda p: p.prix)
    produits.clear()
    assert list(service.catalogue) == avant


@pytest.mark.parametrize(
    ("bas", "haut", "attendus"),
    [
        ("139", "150", ["ARG-260", "ARG-250", "ATL-01"]),
        ("149.90", "149.90", ["ARG-250"]),
        (None, "89", ["ATL-02", "ARG-310"]),
        ("1200", None, ["TAP-01", "TAP-90"]),
        ("150", "139", []),
        (None, "0", []),
    ],
)
def test_intervalle_inclusif(service, bas, haut, attendus):
    produits = service.rechercher(
        prix_min=Decimal(bas) if bas else None, prix_max=Decimal(haut) if haut else None
    )
    assert [p.sku for p in produits] == attendus
    assert all(service.catalogue.trouver(p.sku) is p for p in produits)


@pytest.mark.parametrize(
    ("texte", "attendus"),
    [
        ("THE CERAMIQUE", ["POT-20"]),
        ("cuir fes", ["CUI-07"]),
        ("argan", ["ATL-02", "ARG-260", "ARG-250", "ARG-500"]),
        ("cosmetique alimentaire", []),
        ("huile", ["ARG-260", "ARG-250", "ARG-500"]),
        ("huil", []),
    ],
)
def test_mots_entiers_accents_et_ordre_prix(service, texte, attendus):
    assert [p.sku for p in service.rechercher(texte=texte)] == attendus


def test_intersection_des_trois_filtres(service):
    resultats = service.rechercher(
        texte="argan", categorie="Terroir", prix_min=Decimal("140"), prix_max=Decimal("200")
    )
    assert [p.sku for p in resultats] == ["ARG-250"]


def test_index_arabe_sur_fixture_hors_demo(huile):
    huile.nom = "Huile زيت الأركان"
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    service = ServiceCatalogue(catalogue, Categorie("Catalogue"))
    assert service.rechercher(texte="زَيْت الأركان")[0] is huile
    assert service.rechercher(texte="huile زيت") == [huile]
    assert service.rechercher(texte="زيت عسل") == []


def test_categorie_vide_inconnue_et_produit_non_classe(huile):
    racine = Categorie("Catalogue")
    vide = racine.ajouter_sous_categorie("Huiles")
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    service = ServiceCatalogue(catalogue, racine)
    assert vide.nombre_produits() == 0
    assert service.categorie_de(huile) is None
    assert service.rechercher(categorie="Huiles") == []
    assert service.rechercher(categorie="absente") == []


def test_sku_absent(service):
    with pytest.raises(ProduitIntrouvable, match="XXX-000"):
        service.catalogue.trouver("XXX-000")


def test_etats_neufs_et_publications_independantes():
    a, b = creer_etat_demo(), creer_etat_demo()
    assert a.catalogue.categories is not b.catalogue.categories
    for produit in a.catalogue.catalogue:
        autre = b.catalogue.catalogue.trouver(produit.sku)
        assert produit is not autre
        assert produit.cooperative is not autre.cooperative
    a.paiements.enregistrer("essai", lambda details: a.paiements.creer("livraison", details))
    assert "essai" not in b.paiements.codes()


def test_stock_partage_et_evenements_isoles(youssef):
    a, b = creer_etat_demo(), creer_etat_demo()
    identifiant, panier = a.paniers.creer(youssef)
    with pytest.raises(RessourceIntrouvable):
        b.paniers.obtenir(identifiant)
    service = a.catalogue
    huile = service.catalogue.trouver("ARG-500")
    favoris = ListeFavoris()
    favoris.ajouter(huile)
    valeur = huile.cooperative.valeur_stock()
    panier.ajouter(huile, 2)
    assert a.paniers.obtenir(identifiant).lignes[0].produit is huile
    commande = a.service_commande.passer_commande(panier, a.paiements.creer("virement", {}))
    assert a.commandes.obtenir(commande.numero) is commande
    assert commande.lignes[0].produit is huile
    assert huile.stock == 4
    assert favoris.produits()[0] is huile
    assert huile.cooperative.valeur_stock() == valeur - Decimal("538")
    assert service.rechercher(texte="cosmetique 500")[0] is huile
    assert service.rechercher(prix_min=Decimal("269"), prix_max=Decimal("269"))[0] is huile
    assert service.rechercher(categorie="Argan")[-1] is huile
    assert [(x.sku, x.stock_restant) for x in a.alertes.alertes] == [("ARG-500", 4)]
    assert b.commandes.toutes() == []
    assert b.alertes.alertes == []
    autre = b.catalogue.catalogue.trouver("ARG-500")
    assert autre.stock == 6
    _, second = b.paniers.creer(youssef)
    second.ajouter(autre, 3)
    b.service_commande.passer_commande(second, b.paiements.creer("livraison", {}))
    assert [x.stock_restant for x in b.alertes.alertes] == [3]
    assert [x.stock_restant for x in a.alertes.alertes] == [4]
    assert a.commandes.toutes() == [commande]
    a.service_commande.annuler(commande.numero)
    assert huile.stock == 6 and autre.stock == 3


def test_categorie_produit_local():
    etat = creer_etat_demo()
    produit = etat.catalogue.catalogue.trouver("ARG-500")

    assert etat.catalogue.categorie_de(produit) == "Huiles"


def test_categorie_refuse_produit_autre_etat():
    a = creer_etat_demo()
    b = creer_etat_demo()
    produit_a = a.catalogue.catalogue.trouver("ARG-500")
    produit_b = b.catalogue.catalogue.trouver("ARG-500")

    assert produit_a == produit_b
    assert produit_a is not produit_b
    assert a.catalogue.categorie_de(produit_b) is None
    assert a.catalogue.catalogue.trouver("ARG-500") is produit_a
    assert b.catalogue.categorie_de(produit_b) == "Huiles"


def test_categorie_sku_inconnu_du_catalogue_courant(huile):
    autre = Catalogue()
    autre.ajouter(huile)
    courant = Catalogue()
    service = ServiceCatalogue(courant, Categorie("Catalogue"))

    assert service.categorie_de(autre.trouver(huile.sku)) is None
    assert huile.sku not in courant


def test_categorie_produit_local_non_classe(huile):
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    service = ServiceCatalogue(catalogue, Categorie("Catalogue"))

    assert service.categorie_de(huile) is None
    assert catalogue.trouver(huile.sku) is huile


def test_identite_produit_recherche_categorie_et_favoris(service):
    produit = service.catalogue.trouver("ARG-500")
    (resultat,) = service.rechercher(texte="cosmetique 500", categorie="Argan")
    favoris = ListeFavoris()
    favoris.ajouter(resultat)

    assert resultat is produit
    assert favoris.produits()[0] is produit
    nom = service.categorie_de(favoris.produits()[0])
    assert nom == "Huiles"
    assert any(article is produit for article in service.categories.trouver(nom).produits)

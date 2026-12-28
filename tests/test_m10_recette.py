"""Recette complémentaire M10 des douze produits de démonstration."""

from fastapi.testclient import TestClient

from soukconnect.api import creer_app


def test_bornes_inclusives_et_detail_de_chaque_produit():
    with TestClient(creer_app()) as client:
        chemin = "/api/v1/produits"
        produits = client.get(chemin).json()
        assert len(produits) == 12
        for produit in produits:
            assert client.get(chemin + "/" + produit["sku"]).json() == produit
            prix = produit["prix"]
            selection = client.get(chemin, params={"prixMin": prix, "prixMax": prix})
            assert selection.json() == [p for p in produits if p["prix"] == prix]


def test_panier_mixte_conserve_sur_erreur_de_quantite():
    with TestClient(creer_app()) as client:
        produits = client.get("/api/v1/produits").json()
        panier = "/api/v1/paniers/" + client.post("/api/v1/paniers").json()["id"]
        total = 0
        for nature in ("numerique", "sur_mesure", "en_stock"):
            article = next(p for p in produits if p["type"] == nature and p["disponible"])
            ligne = {"sku": article["sku"], "quantite": 2}
            avant = client.post(panier + "/lignes", json=ligne)
            assert avant.status_code == 200
            total += 2 * article["prix"]
            assert avant.json()["sous_total"] == total
            refus = client.post(panier + "/lignes", json=ligne | {"quantite": 100})
            assert refus.status_code == 422
            assert client.get(panier).json() == avant.json()

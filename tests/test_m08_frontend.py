"""Contrats HTTP complémentaires M08. Les parcours JavaScript sont vérifiés dans Chrome."""

from html.parser import HTMLParser
from urllib.parse import urljoin

import pytest
from fastapi.testclient import TestClient

from soukconnect.api import DOSSIER_WEB, creer_app


class Boutique(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.ressources = {}
        self.formulaires = {}
        self.moyens = []
        self.formulaire = None
        self.select = None
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        attributs = dict(attrs)
        if tag == "link" and attributs.get("rel") == "stylesheet":
            self.ressources["css"] = attributs["href"]
        if tag == "script" and attributs.get("type") == "module":
            self.ressources["js"] = attributs["src"]
        if tag == "form":
            self.formulaire = attributs["id"]
            self.formulaires[self.formulaire] = set()
        if tag in {"input", "select", "textarea"} and self.formulaire:
            self.formulaires[self.formulaire].add(attributs["name"])
        if tag == "select":
            self.select = attributs["name"]
        if tag == "option" and self.select == "moyen":
            self.moyens.append(attributs["value"])

    def handle_endtag(self, tag):
        if tag == "form":
            self.formulaire = None
        if tag == "select":
            self.select = None


@pytest.fixture
def client():
    with TestClient(creer_app()) as navigateur:
        yield navigateur


def test_racine_et_ressources_relatives(client):
    page = client.get("/")
    assert page.status_code == 200
    assert page.headers["content-type"].startswith("text/html")
    assert page.content == (DOSSIER_WEB / "index.html").read_bytes()
    boutique = Boutique(page.text)
    assert boutique.ressources == {"css": "boutique.css", "js": "boutique.js"}
    types = {"css": {"text/css"}, "js": {"text/javascript", "application/javascript"}}
    for extension, chemin in boutique.ressources.items():
        ressource = client.get(urljoin(str(page.url), chemin))
        assert ressource.status_code == 200
        assert ressource.headers["content-type"].split(";")[0] in types[extension]
        assert ressource.content == (DOSSIER_WEB / chemin).read_bytes()
        assert ressource.content


@pytest.mark.parametrize(
    "chemin",
    [
        "/.env",
        "/.git/config",
        "/soukconnect/api.py",
        "/donnees/faq/paiement.md",
        "/donnees/produits.json",
        "/IA.md",
        "/%2e%2e/requirements.txt",
    ],
)
def test_fichiers_internes_inaccessibles(client, chemin):
    assert client.get(chemin).status_code == 404


def test_formulaires_conformes_a_openapi(client):
    page = Boutique(client.get("/").text)
    docs = client.get("/docs")
    assert docs.status_code == 200 and "/openapi.json" in docs.text
    schema = client.get("/openapi.json").json()
    routes = schema["paths"]
    assert sum(len(actions) for actions in routes.values()) == 12
    assert all(chemin.startswith("/api/v1/") for chemin in routes)
    filtres = routes["/api/v1/produits"]["get"]["parameters"]
    assert page.formulaires["filtres"] == {p["name"] for p in filtres}
    modeles = schema["components"]["schemas"]
    commande = modeles["CommandeIn"]["properties"]
    assert page.formulaires["form-commande"] | {"panier_id"} == set(commande)
    assert sorted(page.moyens) == sorted(commande["moyen"]["enum"])
    assert page.formulaires["form-assistant"] == set(modeles["QuestionIn"]["properties"])


def test_parcours_http_de_la_boutique(client):
    base = "/api/v1"
    produits = client.get(base + "/produits", params={"q": "cosmétique", "prixMax": 20000})
    (huile,) = produits.json()
    assert huile["prix"] == 14990
    panier = client.post(base + "/paniers").json()["id"]
    chemin = f"{base}/paniers/{panier}"
    for quantite in (1, 2):
        ajout = client.post(chemin + "/lignes", json={"sku": huile["sku"], "quantite": 1})
        assert ajout.json()["sous_total"] == quantite * huile["prix"]
    assert client.get(chemin).json() == ajout.json()
    corps = {"panier_id": panier, "moyen": "carte", "numero_carte": "4111 1111 1111 1111"}
    achat = client.post(base + "/commandes", json=corps)
    assert achat.status_code == 201
    assert achat.json()["total"] == 33480
    assert achat.json()["statut"] == "payée"
    assert not client.get(chemin).json()["lignes"]
    assert client.get(base + "/produits/" + huile["sku"]).json()["stock"] == huile["stock"] - 2
    question = {"question": "Puis-je payer en espèces ?"}
    reponse = client.post(base + "/assistant/questions", json=question).json()
    assert "espèces" in reponse["reponse"]
    assert reponse["sources"] == ["paiement.md › Moyens de paiement acceptés"]

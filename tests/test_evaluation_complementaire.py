"""Évaluation pédagogique via l'API, distincte des 14 questions de référence."""

import json

import pytest
from fastapi.testclient import TestClient

from soukconnect.api import creer_app
from soukconnect.assistant import decouper
from soukconnect.donnees_demo import DOSSIER_FAQ

JEU = DOSSIER_FAQ.parent / "eval_assistant_complementaire.json"
CAS = json.loads(JEU.read_text(encoding="utf-8"))
TAPIS = "Puis-je retourner un tapis ?"
REGLE = "retours.md › Retourner un article"
EXCEPTION = "retours.md › Articles qui ne peuvent pas être retournés"


@pytest.fixture(scope="module")
def passages():
    fichier = DOSSIER_FAQ / "retours.md"
    extraits = decouper(fichier.name, fichier.read_text(encoding="utf-8"))
    return {f"{p.source} › {p.titre}": p.texte for p in extraits}


def test_contrat_du_jeu_complementaire(passages):
    assert isinstance(CAS, list) and CAS
    for cas in CAS:
        assert isinstance(cas, dict) and set(cas) == {"id", "question", "sources"}
        for cle in ("id", "question"):
            assert isinstance(cas[cle], str) and cas[cle].strip()
        sources = cas["sources"]
        assert isinstance(sources, list) and sources
        assert all(isinstance(source, str) and source in passages for source in sources)
        assert len(set(sources)) == len(sources)
    for cle in ("id", "question"):
        assert len({cas[cle] for cas in CAS}) == len(CAS)
    attentes = {cas["question"]: cas["sources"] for cas in CAS}
    assert attentes[TAPIS] == [REGLE, EXCEPTION]
    assert attentes["Puis-je retourner un tapis standard ?"] == [REGLE]
    assert attentes["Puis-je retourner un tapis sur mesure ?"] == [EXCEPTION]


@pytest.mark.parametrize("cas", CAS, ids=[cas["id"] for cas in CAS])
def test_reponse_documentaire_api(cas, passages):
    with TestClient(creer_app()) as client:
        reponse = client.post("/api/v1/assistant/questions", json={"question": cas["question"]})
    assert reponse.status_code == 200
    donnees = reponse.json()
    assert donnees["sources"] == cas["sources"]
    assert donnees["reponse"] == "\n\n".join(passages[source] for source in cas["sources"])
    if cas["question"] == TAPIS:
        assert "7 jours" in donnees["reponse"]
        assert "sur mesure" in donnees["reponse"]
        assert "ni repris ni échangés" in donnees["reponse"]

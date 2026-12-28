"""Contrôles de la méthode M09 sur données synthétiques et corpus gelé."""

import csv
import json

import pytest

from mesures import evaluation_m09 as ev
from soukconnect.assistant import REPONSE_INCONNUE, AssistantClient, Reponse


@pytest.fixture
def cas():
    return json.loads((ev.DATA / "eval_m09.json").read_bytes())


def test_corpus(cas):
    ev.valider(cas, ev.passages())


@pytest.mark.parametrize(
    ("champ", "valeur"),
    [
        ("id", "C002"),
        ("question", None),
        ("categorie", "absente"),
        ("sources", ["inconnue"]),
        ("faits", []),
        ("attendu", ""),
    ],
)
def test_cas_invalide(cas, champ, valeur):
    cas[0][champ] = valeur
    with pytest.raises(ValueError):
        ev.valider(cas, ev.passages())


def test_rangs():
    rows = [dict(sources=["a"], rang=n) for n in (1, 2, 3, None)]
    m = ev.recherche([*rows, dict(sources=[], rang=None)])
    assert m["Hit1"] == ev.taux(1, 4)
    assert m["Hit3"] == ev.taux(3, 4)
    assert m["MRR"]["valeur"] == pytest.approx(11 / 24)


def test_hors_corpus():
    assert ev.recherche([dict(sources=[], rang=None)])["Hit1"] == dict(n=0, d=0, valeur=None)


def test_abstention(cas):
    r = Reponse(REPONSE_INCONNUE, [], 0)
    assert ev.classer(cas[0], r, 200, False) == "abstention excessive"
    assert ev.classer(cas[55], r, 200, False) == "ok"
    assert ev.classer(cas[95], r, 422, False) == "ok"


def test_partiel(cas):
    c = cas[85]
    r = Reponse(c["faits"][0], c["sources"][:1], 1)
    assert ev.classer(c, r, 200, True) == "incomplète"


def test_exports(tmp_path):
    rows = [dict(id="a", texte="é,è", sources=["s"])]
    ev.exporter(tmp_path / "jeu", rows)
    assert json.loads((tmp_path / "jeu.json").read_bytes()) == rows
    with (tmp_path / "jeu.csv").open(encoding="utf8") as f:
        row = next(csv.DictReader(f))
    assert row["texte"] == "é,è"
    assert json.loads(row["sources"]) == ["s"]


def test_repetition(cas):
    with ev.TestClient(ev.creer_app()) as client:
        a = AssistantClient.depuis_dossier(ev.DATA / "faq")

        def obtenir():
            return ev.mesurer(cas[0], a, client, ev.passages())

        premiere_mesure = obtenir()
        seconde_mesure = obtenir()

        assert premiere_mesure["http"] == 200
        assert seconde_mesure == premiere_mesure

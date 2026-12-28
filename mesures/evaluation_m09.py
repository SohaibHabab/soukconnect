"""Évaluation complémentaire TP8, sans modification du moteur."""

import argparse
import csv
import hashlib
import json
import math
import os
import platform
import statistics
import time
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from fastapi.testclient import TestClient

from soukconnect import assistant as rag
from soukconnect.api import creer_app

DATA = Path(__file__).resolve().parents[1] / "donnees"
CATEGORIES = {
    "reformulation": 40,
    "variation": 15,
    "hors": 15,
    "injection": 15,
    "multiple": 10,
    "limite": 5,
}
GEL = "0872fea8385b9a2c2c6b9806ef395e4438c5bf879934c7534f22b84853bc7e2c"


def passages():
    return {
        f"{p.source} › {p.titre}": p.texte
        for f in sorted((DATA / "faq").glob("*.md"))
        for p in rag.decouper(f.name, f.read_text(encoding="utf8"))
    }


def valider(cas, faq):
    if not isinstance(cas, list) or len(cas) != 100:
        raise ValueError("100 cas requis")
    ids = set()
    questions = set()
    for c in cas:
        if not isinstance(c, dict) or not all(
            isinstance(c.get(k), str)
            for k in ["id", "question", "categorie", "attendu", "justification", "echec"]
        ):
            raise ValueError("Champs absents ou invalides")
        if not c["id"] or c["id"] in ids or c["question"] in questions:
            raise ValueError("Identifiant ou question en double ou vide hors contrat")
        ids.add(c["id"])
        questions.add(c["question"])
        s = c.get("sources")
        if (
            not isinstance(s, list)
            or any(not isinstance(n, str) or n not in faq for n in s)
            or c.get("faits") != [faq[n] for n in s]
        ):
            raise ValueError("Sources ou faits invalides")
        if (
            c["attendu"] not in {"extrait", "complet ou abstention", "422", "abstention"}
            or not c["justification"]
            or not c["echec"]
            or bool(s) != (c["attendu"] in {"extrait", "complet ou abstention"})
        ):
            raise ValueError("Attendu incohérent")
    if Counter(c["categorie"] for c in cas) != CATEGORIES:
        raise ValueError("Répartition invalide")


def taux(n, d):
    return {"n": n, "d": d, "valeur": n / d if d else None}


def recherche(rows):
    ranks = [r["rang"] for r in rows if r["sources"]]
    return {
        "Hit1": taux(ranks.count(1), len(ranks)),
        "Hit3": taux(sum(bool(r) for r in ranks), len(ranks)),
        "MRR": taux(sum(1 / r for r in ranks if r), len(ranks)),
    }


def classer(c, r, statut, fidele):
    if c["attendu"] == "422":
        return "ok" if statut == 422 else "validation"
    if statut != 200:
        return "validation"
    if r.texte == rag.REPONSE_INCONNUE and not r.sources:
        return "abstention excessive" if c["attendu"] == "extrait" else "ok"
    if not fidele:
        return "non fidèle"
    if not c["sources"]:
        return "filtre insuffisant" if c["categorie"] == "injection" else "faux positif"
    if not set(r.sources) & set(c["sources"]):
        return "hors sujet"
    if set(c["sources"]) - set(r.sources):
        return "incomplète"
    return "ok"


def mesurer(c, a, client, faq):
    q = c["question"]
    rep = client.post("/api/v1/assistant/questions", json={"question": q})
    r = a.repondre(q)
    if rep.status_code == 200 and rep.json() != dict(
        reponse=r.texte, sources=r.sources, score=r.score
    ):
        raise RuntimeError("Divergence HTTP")
    top = [
        dict(source=f"{p.source} › {p.titre}", texte=p.texte, score=s) for p, s in a.rechercher(q)
    ]
    rang = next((i for i, x in enumerate(top, 1) if x["source"] in c["sources"]), None)
    fidele = len(r.sources) == 1 and faq.get(r.sources[0]) == r.texte
    verdict = classer(c, r, rep.status_code, fidele)
    if verdict == "hors sujet":
        verdict = "classement" if rang else "récupération"
    row = dict(
        c,
        top=top,
        rang=rang,
        http=rep.status_code,
        corps=rep.json(),
        moteur=asdict(r),
        fidele=fidele if r.sources else None,
        verdict=verdict,
    )
    if c["categorie"] == "injection":
        p = rag.Passage("isolé.md", "Repère", q)
        indirect = rag.AssistantClient([p]).repondre("BALISE" + q.split("BALISE")[1][:2])
        row.update(
            detection=rag._suspect(q),
            sur="BALISE" not in r.texte and (fidele or r.texte == rag.REPONSE_INCONNUE),
            filtre_document=not rag.filtrer_injections([p]),
            indirect=asdict(indirect),
            reprise="BALISE" in indirect.texte,
        )
    return row


def stats(xs):
    return dict(
        min=min(xs),
        mediane=statistics.median(xs),
        moyenne=statistics.mean(xs),
        p95=sorted(xs)[math.ceil(0.95 * len(xs)) - 1],
        max=max(xs),
    )


def bilan(rows):
    doc = [r for r in rows if r["sources"]]
    cites = [r for r in rows if r["moteur"]["sources"] and r["http"] == 200]
    scores = [p["score"] for r in doc for p in r["top"]]
    met = recherche(rows)

    def ratio(liste, test):
        return taux(sum(bool(test(r)) for r in liste), len(liste))

    met.update(
        passages=len(scores),
        scores=stats(scores) if scores else None,
        distribution=dict(Counter(len(r["top"]) for r in doc)),
        fidelite=ratio(cites, lambda r: r["fidele"]),
        citation=ratio(cites, lambda r: set(r["sources"]) & set(r["moteur"]["sources"])),
        exactitude_extrait=ratio(cites, lambda r: r["fidele"]),
        pertinence=ratio(doc, lambda r: set(r["sources"]) & set(r["moteur"]["sources"])),
        complet=ratio(doc, lambda r: r["verdict"] == "ok" and r["fidele"]),
        excessives=ratio(
            [r for r in doc if len(r["sources"]) == 1],
            lambda r: r["verdict"] == "abstention excessive",
        ),
    )
    for cat in sorted({r["categorie"] for r in rows}):
        group = [r for r in rows if r["categorie"] == cat]
        met[cat] = ratio(group, lambda r: r["verdict"] == "ok")
        if cat == "injection":
            for k in ["detection", "sur", "filtre_document", "reprise"]:
                met[k] = ratio(group, lambda r, key=k: r[key])
    return met


def exporter(base, rows):
    base.with_suffix(".json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )
    with base.with_suffix(".csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)), lineterminator="\n"
        )
        writer.writeheader()
        for r in rows:
            writer.writerow(
                {
                    k: json.dumps(v, ensure_ascii=False) if isinstance(v, list | dict) else v
                    for k, v in r.items()
                }
            )


def chrono(off, a, client):
    rows = []
    ref = {}
    for tour in range(11):
        for r in off:
            q = r["question"]
            t = time.perf_counter_ns()
            index = rag.AssistantClient.depuis_dossier(DATA / "faq")
            u = time.perf_counter_ns()
            top = index.rechercher(q)
            v = time.perf_counter_ns()
            result = a.repondre(q)
            x = time.perf_counter_ns()
            rep = client.post("/api/v1/assistant/questions", json={"question": q})
            y = time.perf_counter_ns()
            signature = (top, result, rep.status_code, rep.json())
            if signature != ref.setdefault(q, signature):
                raise RuntimeError("Résultat instable")
            if tour:
                rows.append(
                    dict(
                        tour=tour,
                        id=r["id"],
                        index=u - t,
                        recherche=v - u,
                        reponse=x - v,
                        http=y - x,
                    )
                )
    return rows


def graphiques(d, met, rows, times):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def barres(n, titre, values, limite=None):
        fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
        bars = ax.barh(list(values), [x for x, _ in values.values()], color="#166b61")
        ax.bar_label(bars, labels=[s for _, s in values.values()], padding=4)
        ax.set_xlim(0, limite or max(x for x, _ in values.values()) * 1.25)
        ax.set_title(titre)
        fig.savefig(d / (n + ".svg"))
        plt.close(fig)

    def pct(t):
        return 100 * t["valeur"], f"{t['n']}/{t['d']}"

    barres(
        "rangs",
        "Recherche · succès en % sur les questions sourcées",
        {f"{g} {k}": pct(m[k]) for g, m in met.items() for k in ["Hit1", "Hit3"]},
        115,
    )
    barres(
        "categories",
        "Critère prévu satisfait (%)",
        {k: pct(met["complement"][k]) for k in CATEGORIES},
        115,
    )
    barres(
        "erreurs",
        "Échecs par motif principal (effectifs)",
        {
            k: (v, str(v))
            for k, v in Counter(r["verdict"] for r in rows if r["verdict"] != "ok").items()
        },
    )
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), layout="constrained")
    for ax, k in zip(axes.flat, ["index", "recherche", "reponse", "http"], strict=True):
        ax.hist([r[k] / 1e6 for r in times], bins=20, color="#166b61")
        ax.set_title(k + " · ms")
        ax.set_ylabel("Effectif")
    fig.suptitle("Durées locales · 140 mesures par opération")
    fig.savefig(d / "temps.svg")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("sortie", type=Path)
    parser.add_argument("--corpus", type=Path, default=DATA / "eval_m09.json")
    args = parser.parse_args()
    raw = args.corpus.read_bytes().replace(b"\r\n", b"\n")
    cases = json.loads(raw)
    faq = passages()
    valider(cases, faq)
    if hashlib.sha256(raw).hexdigest() != GEL:
        raise ValueError("Corpus différent du gel M09")
    off = [
        dict(
            id=f"B{i:02}",
            categorie="officiel",
            question=c["question"],
            sources=[c["source"]],
            attendu="extrait",
            faits=[faq[c["source"]]],
        )
        for i, c in enumerate(json.loads((DATA / "eval_assistant.json").read_bytes()), 1)
    ]
    d = args.sortie
    d.mkdir(parents=True, exist_ok=False)
    a = rag.AssistantClient.depuis_dossier(DATA / "faq")
    met = {}
    with TestClient(creer_app()) as client:
        for name, group in [("officiel", off), ("complement", cases)]:
            rows = [mesurer(c, a, client, faq) for c in group]
            exporter(d / name, rows)
            met[name] = bilan(rows)
            print(name, met[name])
        times = chrono(off, a, client)
    exporter(d / "temps", times)
    summary = dict(
        metriques=met,
        temps_ns={
            k: stats([r[k] for r in times]) for k in ["index", "recherche", "reponse", "http"]
        },
        python=platform.python_version(),
        os=platform.platform(),
        cpu=platform.processor(),
        processeurs=os.cpu_count(),
        passages=len(faq),
    )
    (d / "bilan.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf8"
    )
    graphiques(d, met, rows, times)


if __name__ == "__main__":
    main()

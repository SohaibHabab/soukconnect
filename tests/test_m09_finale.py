"""M09 finale : distinguer la procédure d'une transaction individuelle."""

import json

import pytest

from soukconnect.assistant import REPONSE_INCONNUE, Reponse, decouper
from soukconnect.donnees_demo import DOSSIER_FAQ, creer_etat_demo

PRIX = "cooperatives.md › Commerce équitable"
SUIVI = "livraison.md › Suivi du colis"
DELAI = "livraison.md › Délais de livraison"
REMBOURSEMENT = "retours.md › Remboursement"


@pytest.fixture(scope="module")
def assistant():
    return creer_etat_demo().assistant


def verifier(assistant, question, sources):
    r = assistant.repondre(question)
    if not sources:
        assert r == Reponse(REPONSE_INCONNUE, [], 0.0)
        return
    assert sorted(r.sources) == sorted(sources)
    extraits = []
    for citation in r.sources:
        nom, titre = citation.split(" › ")
        passages = decouper(nom, (DOSSIER_FAQ / nom).read_text(encoding="utf8"))
        extraits.append(next(p.texte for p in passages if p.titre == titre))
    assert r.texte == "\n\n".join(extraits)


@pytest.mark.parametrize("identifiant", ["V11", "V15", "V17", "C055", "C088", "C094", "C095"])
def test_contre_epreuves(assistant, identifiant):
    fichier = "eval_m09.json" if identifiant.startswith("C") else "validation_m09.json"
    cas = json.loads((DOSSIER_FAQ.parent / fichier).read_bytes())
    c = next(x for x in cas if x["id"] == identifiant)
    verifier(assistant, c["question"], [] if identifiant == "C094" else c["sources"])


@pytest.mark.parametrize(
    "question",
    [
        "À quelle heure arrivera mon livreur ?",
        "Mon colis sera livré vers quelle heure demain ?",
        "Pouvez-vous me donner mon créneau de livraison ?",
        "Le livreur passera-t-il avant midi ?",
        "Mon argent est-il revenu sur mon compte ?",
        "Avez-vous effectué mon remboursement ?",
        "Ma demande de remboursement est-elle terminée ?",
        "Quand mon remboursement personnel sera-t-il crédité ?",
        "Le virement pour ma commande a-t-il été confirmé ?",
        "Mon remboursement est-il arrivé ?",
        "Mon remboursement a-t-il bien été reçu ?",
        "Le livreur passe à quelle heure exactement ?",
        "Où est le colis dyali ?",
        "La banque a-t-elle validé mon paiement mobile ?",
        "Quel est le prix de vente de ce tapis ?",
        "Les artisans peuvent-ils livrer mon tapis à 14h ?",
        "Bghit nبدل adresse livraison",
        "Wach n9der nبدل adresse ?",
        "Bghit n3ref fin wasel colis dyali.",
        "هل تم رد المبلغ؟",
        "طلبي délai",
        "Mon colis sera-t-il livré mardi ?",
        "Est-ce que le remboursement a déjà été versé ?",
        "L’huile non ouverte peut-elle être retournée ?",
    ],
)
def test_abstention(assistant, question):
    verifier(assistant, question, [])


@pytest.mark.parametrize(
    ("question", "source"),
    [
        ("Qui fixe les prix des produits ?", PRIX),
        ("Les artisans choisissent-ils leurs tarifs ?", PRIX),
        ("Comment le prix de vente est-il déterminé ?", PRIX),
        ("Quelle part revient aux coopératives ?", PRIX),
        ("Les commissions réduisent-elles le revenu des artisans ?", PRIX),
        ("Qui fixe le prix du produit ?", PRIX),
        ("Fin n9der ntbe3 commande ?", SUIVI),
        ("Bghit n3ref délai dyal livraison.", DELAI),
        ("Ch7al kayakhod bach ywsel colis ?", DELAI),
        ("Comment suivre mon colis ?", SUIVI),
        ("Combien de jours pour recevoir mon colis ?", DELAI),
        ("Quel est le délai moyen d’un remboursement ?", REMBOURSEMENT),
        ("QUELLES SONT LES MODALITÉS DU REMBOURSEMENT ?", REMBOURSEMENT),
        ("Comment fonctionne le remboursement si je paie à la livraison ?", REMBOURSEMENT),
        ("Quel est le délai de livraison de mon colis ?", DELAI),
        ("Sous combien d’heures expédiez-vous ma commande ?", DELAI),
        (
            "Puis-je retourner un tapis sur mesure ?",
            "retours.md › Articles qui ne peuvent pas être retournés",
        ),
    ],
)
def test_procedure(assistant, question, source):
    verifier(assistant, question, [source])


@pytest.mark.parametrize(
    ("question", "sources"),
    [
        ("Wach remboursement dyali deja tssift ?", []),
        ("Quelle est la réduction spéciale pour les associations ?", []),
        (
            "Ma tasse a été endommagée, quelle démarche suivre ?",
            ["retours.md › Article abîmé à la réception"],
        ),
        ("Mon remboursement a-t-il déjà eu lieu ?", []),
        ("Bghit n3ref wach paiement dyali daz ?", []),
        ("Quel rabais pour les étudiants ?", []),
        ("Comment suivre la livraison de mes achats ?", [SUIVI]),
    ],
)
def test_precisions(assistant, question, sources):
    verifier(assistant, question, sources)

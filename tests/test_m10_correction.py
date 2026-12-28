"""Retours M10-A : vérifier les passages exacts des FAQ de production."""

import pytest

from soukconnect.assistant import REPONSE_INCONNUE, decouper
from soukconnect.donnees_demo import DOSSIER_FAQ, creer_etat_demo

REGLE = "Retourner un article"
EXCEPTION = "Articles qui ne peuvent pas être retournés"
FAQ = {
    p.titre: p.texte
    for p in decouper("retours.md", (DOSSIER_FAQ / "retours.md").read_text(encoding="utf8"))
}


@pytest.mark.parametrize(
    ("question", "titres"),
    [
        ("Puis-je retourner un tapis ?", [REGLE, EXCEPTION]),
        ("Est-ce que je peux renvoyer un tapis ?", [REGLE, EXCEPTION]),
        ("Quelles sont les conditions de retour d'un tapis ?", [REGLE, EXCEPTION]),
        ("Puis-je retourner un tapis standard ?", [REGLE]),
        ("Puis-je renvoyer un tapis non personnalisé ?", [REGLE]),
        ("Quel est le délai de retour d'un article standard ?", [REGLE]),
        ("Puis-je retourner un article standard non ouvert ?", [REGLE]),
        ("Quelles sont les conditions de retour ?", [REGLE]),
        ("Puis-je retourner un tapis qui n’est pas personnalisé ?", [REGLE]),
        ("Puis-je retourner un tapis sur mesure ?", [EXCEPTION]),
        ("Est-il possible de renvoyer un tapis personnalisé ?", [EXCEPTION]),
        ("Puis-je retourner un tapis fabriqué spécialement pour moi ?", [EXCEPTION]),
        ("Puis-je renvoyer un produit personnalisé ?", [EXCEPTION]),
        (
            "Mon tapis personnalisé est arrivé endommagé, comment le retourner ?",
            ["Article abîmé à la réception"],
        ),
        ("Quel délai de remboursement après retour du tapis ?", ["Remboursement"]),
        ("Quel est le taux de TVA sur un tapis ?", []),
        ("Quels frais de garantie pour le retour du tapis ?", []),
    ],
)
def test_conditions_retour(question, titres):
    reponse = creer_etat_demo().assistant.repondre(question)
    assert reponse.sources == [f"retours.md › {titre}" for titre in titres]
    assert reponse.texte == ("\n\n".join(FAQ[titre] for titre in titres) or REPONSE_INCONNUE)
    assert 0 < reponse.score <= 1 if titres else reponse.score == 0

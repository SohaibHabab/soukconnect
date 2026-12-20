# Documentation du projet SoukConnect

## Conception

1. [Modèle objet du domaine](conception/modele.md)
2. [Héritage et interfaces du TP3](conception/hierarchie.md)
3. [Règles métier](conception/regles_metier.md)
4. [Cycle de commande et paiement](conception/cycle_commande.md)
5. [Décisions architecturales](conception/decisions.md)
6. [Stratégie, traçabilité et résultats des tests](conception/strategie_tests.md)

## TP4

- [Structures linéaires, historique et indexation](conception/structures_lineaires.md)
- [Prédictions, mesures et analyse des résultats](mesures/predictions_tp4.md)

## TP5

- [Rapport de mesures](mesures/rapport_tp5.md) · [Données CSV](mesures/resultats_tp5.csv) · [Courbe](mesures/courbe_tp5.png)
- [Catégories](../soukconnect/categories.py) · [Recherche par prix](../soukconnect/arbre_prix.py) · [Protocole de mesure](../mesures/bench_tp5.py)

## TP6

- [Tests, couverture et analyse continue](conception/strategie_tests.md#tp6-tests-et-qualité)
- [Codes promotionnels](../soukconnect/code_promo.py) · [Kata](../tests/test_code_promo.py) · [Cas complémentaires](../tests/test_code_promo_robustesse.py)
- [Workflow GitHub Actions](../.github/workflows/ci.yml) · [Configuration SonarQube](../sonar-project.properties) · [Résultats de la PR #7](../README.md#qualité-du-tp6)

## Documents prévus pour les prochains TP

- `architecture.md` : découpage et choix d'architecture (atelier A9, TP8)

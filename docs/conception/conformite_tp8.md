# TP8 · Conformité pédagogique avant publication

Source M114, chapitre « API web et volet IA », étapes 1 à 9 et annexes « Données et fichiers ». Le repérage B1–B54 suit l’ordre du relevé M01. Le document de 879066 octets a pour SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`. Les 54 blocs, les quatre archives et les 26 fichiers du kit ont été vérifiés. Les blocs d’exemple ne fixent ni le nombre de tests du projet ni ses scores.

Les fichiers Python indiqués sans dossier sont dans soukconnect. Les preuves de session sont dans le ZIP M11-A-Preuves, hors dépôt. Voir aussi la [recette](recette_tp8.md) et le [README](../../README.md).

| ID | Étape et blocs | Exigence | Nature | Réalisation | Preuve | Résultat | Réserve |
|---|---|---|---|---|---|---|---|
| 01 | Prérequis, B45–53 | Acquis TP1–7 et journal IA | Obligatoire | docs/sprint.md, IA.md, modules US31–36 | tests/test_us*.py et tests historiques | Conforme avec réserve | Projet individuel déclaré, gabarits adaptés, aucun tag tp7 supposé |
| 02 | 1, B1–3 et B38 | Environnement et données | Obligatoire | requirements.txt, donnees/ | pip check et simulation hors ligne | Conforme avec réserve | Environnement existant, installation vierge non rejouée |
| 03 | 1, B29–33 | Quatre FAQ et jeu officiel | Obligatoire | donnees/faq et eval_assistant.json | support.json, comparaison des octets avec LF final | Conforme | — |
| 04 | 2, B4 | Repository en mémoire, UUID | Obligatoire | depots.py | tests/test_m03_services_robustesse.py | Conforme | État volatil |
| 05 | 2, B5 | Factory de quatre moyens | Obligatoire | fabrique_paiement.py | M03 et M07 | Conforme | Simulation |
| 06 | 2, B6 | Façade, réservation, compensation et événement | Obligatoire | service_commande.py | M03 et M07, refus et nouvelle tentative | Conforme | Compensation locale |
| 07 | 3, B7 | Arbres, index inversé US-33 et filtres | Obligatoire | service_catalogue.py, recherche.py | tests/test_m04_catalogue_robustesse.py | Conforme | — |
| 08 | 3, B8 | Démo et réemploi US-32 | Obligatoire | donnees_demo.py, alerte_stock.py | M04 et M07, 12 produits et 4 coopératives | Conforme | Alerte locale |
| 09 | 4, B9 | DTO et prix en centimes | Obligatoire | schemas.py | 11 modèles, M06 et M10-A | Conforme avec réserve | Coercitions documentées B05 de la revue M10-B |
| 10 | 5, B10 | REST /api/v1 et erreurs métier | Obligatoire | api.py | 12 opérations, openapi.json et B12 | Conforme | Courriel déclaratif |
| 11 | 5, B11 | Swagger et filtre prixMax=30000 | Obligatoire | api.py | lancement.json, 8 prix triés, HTTP 200 | Conforme avec réserve | Appel HTTP direct, bouton Swagger non manipulé |
| 12 | 6, B12–13 | Tests API et exercice expédier/annuler | Obligatoire | api.py | B12 original 21/21, dont 204 sans corps et conflit 409 | Conforme | tests/test_api.py permanent |
| 13 | 7, B14 et B35–37 | Boutique fetch, deux huiles, carte et question espèces | Obligatoire | web/index.html, boutique.css, boutique.js | M10-A-Correction Chrome et tests/test_m08_frontend.py | Conforme | Recette Chrome antérieure, pas de nouveau parcours M11-A |
| 14 | 8, B15–16 | TF-IDF, filtrage, abstention et citations | Obligatoire | assistant.py | tests/test_m05_assistant_robustesse.py et M09 | Conforme avec réserve | Cinq abstentions excessives connues |
| 15 | 8, B17–20 | Tester et mesurer les 14 questions | Obligatoire | assistant.py, donnees/eval_assistant.json | B17 8/8, B18 Hit@1 et Hit@3 14/14 | Conforme | B20 illustratif, B17 et B18 permanents |
| 16 | 8, exercice « améliorer sans régresser » | Évaluer la question ambiguë du tapis après amélioration | Obligatoire | donnees/eval_assistant_complementaire.json, tests/test_evaluation_complementaire.py | question exacte permanente et deux extraits, B33 intact | Conforme | Six cas complémentaires avec vérification API, B33 intact |
| 17 | 9, B21 | README, choix technique, contrat et limites | Obligatoire | README.md | vérification des chemins et de la table HTTP | Conforme avec réserve | Relecture humaine et rendu GitHub à venir |
| 18 | 9, B22–23, B39–40 | Tests, Ruff et seuil de 80 % | Obligatoire | pyproject.toml, .gitignore | 922 tests et 98,73 % en local | Conforme | 206 est un exemple du support |
| 19 | 9, B41–42 | CI distante et Quality Gate verte | Obligatoire | .github/workflows/ci.yml, sonar-project.properties | PR #15 | À contrôler sur chaque SHA | Exiger les résultats du SHA TP8 |
| 20 | 9, B22 | Tag v1.0.0 et release avec notes de lancement | Obligatoire | livraison_tp8.md | plan M11-D | En attente de publication | Sous réserve des contrôles post-fusion |
| 21 | 9, soutenance | 10 minutes, Youssef, assistant, décision et limite | Obligatoire | soutenance_tp8.md | conducteur préparé | Non exécuté | Passage oral à venir |
| 22 | Bonus, B24–25 | Ollama local et comparaison | Facultatif | assistant.py | repli testé par B17 | Partiellement conforme | Aucun modèle réel comparé |
| 23 | Bonus, B26–28 et B43–44 | Conteneur | Facultatif | kit seulement | sans exécution | Facultatif non réalisé | — |
| 24 | Ateliers A4/A6, B34 | Catalogue JSON des ateliers | Facultatif | kit, catalogue TP8 en Python | contrôle du kit | Non exécuté | Distinct du catalogue TP8 |
| 25 | Variante Java, B54 | Spring Boot | Facultatif | kit seulement | pile Python retenue | Facultatif non réalisé | — |

Les deux réserves techniques de M11-A sont levées localement. B12 et B17 sont collectés par pytest. B17 vérifie les seuils de classement. La CI prévoit ensuite B18 via python -m mesures.evaluer_assistant. Les trois fichiers conservent les blocs extraits avec un LF final autorisé pour Ruff. L’exercice demande « Ajoutez au jeu d’évaluation la question qui vous a fait progresser. » Le support ne prescrit pas un fichier unique. La question exacte est évaluée dans un jeu distinct permanent, avec contrôle des deux citations et des textes. Cette interprétation ne présume pas d’accord du professeur. Vérifier B18 sur les deux jobs de la révision finale.

Les perspectives de persistance et d’identité sont traitées dans la [clôture de sécurité](securite_tp8.md).

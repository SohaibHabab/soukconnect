# TP8 M10-A · Recette fonctionnelle locale du 28 décembre 2026

**Bilan M11-C.** Les deux écarts de M10-A ont fait l’objet de la correction décrite plus bas. Sous Windows, 922 tests passent avec 98,73 % de couverture. Les 170 évaluations et le contrat OpenAPI restent identiques. Les réserves de sécurité M10-B demeurent.

### Historique M10-A

Sohaib a autorisé la recette locale. Les tests permanents passent. Deux écarts fonctionnels restent à examiner avant validation. Aucun changement de production. L’audit de sécurité reste ouvert et distinct.

## Référence et méthode

Windows, Python 3.13.15 de .venv, branche feature/tp8-api-ia. HEAD, main et origin/main local valent 5179a5a052d9b4dbdc615601820b6f115ac33bec. La référence réelle inclut les 35 chemins M02–M09-Correction-Finale déjà différents de HEAD. Sauvegarde externe de 125 fichiers suivis ou non ignorés. Les cinq copies du support concordent et les 54 blocs ont été comparés aux empreintes M01. Les quatre FAQ et B33 correspondent aux blocs avec LF final.

## Matrice de conformité

| Étape et blocs | Attendu et réalisation | Preuve et résultat |
|---|---|---|
| 1 · B1–3, B29–33, B38 | requirements.txt, donnees/faq et eval_assistant.json | pip check conforme, données vérifiées |
| 2 · B4–6 | depots.py, fabrique_paiement.py, service_commande.py | M03 et M07 passent, compensation du refus en mémoire |
| 3 · B7–8 | service_catalogue.py et donnees_demo.py | M04 et contrats.py, 4 coopératives, 9 produits en stock, 1 sur mesure, 2 numériques |
| 4 · B9 | schemas.py, montants en centimes | 11 DTO examinés, contrats.json et M06 |
| 5 · B10–11 | api.py, 12 opérations versionnées | /docs répond 200. Requête directe prixMax=30000, huit résultats triés de 4900 à 26900. Bouton Swagger non manipulé |
| 6 · B12–13 | exercice expédier et annuler | 21/21 du bloc original extrait temporairement, transitions M07 conformes |
| 7 · B14, B35–37 | web/index.html, boutique.css, boutique.js | parcours Chrome, deux huiles par carte et citation. Réserve M10-A-01 |
| 8 · B15–20 | assistant.py, recherche et évaluation | B17 temporaire 8/8, B18 Hit@1 et Hit@3 14/14, fidélité 14/14. Exercice tapis partiel, M10-A-02 |
| 9 · B21–23 | README, livraison et soutenance | README encore à compléter, Quality Gate TP8 non vérifiée, livraison hors mission |
| B24–28, B43–44 | bonus Ollama et Docker | hors recette |
| B34, B39–42, B45–54 | données ateliers, configurations, modèles historiques et variante Java | configuration Python examinée, aucun remplacement des fichiers historiques. Java hors périmètre |

## Contrats vérifiés

Préfixe /api/v1. Les statuts ci-dessous sont ceux des parcours nominaux enregistrés dans contrats.json. Les tests B12, M06 et M07 complètent ces parcours avec les erreurs métier.

| Opération | Statut | Observation |
|---|---:|---|
| GET /produits | 200 | recherche accentuée, arabe selon les données, catégories, prix et résultat vide |
| GET /produits/{sku} | 200 | chaque détail concorde avec la liste |
| GET /categories | 200 | arbre de catégories |
| POST /paniers | 201 | identifiant et panier vide |
| GET /paniers/{id} | 200 | relecture après écriture ou refus |
| POST /paniers/{id}/lignes | 200 | cumul et total du panier mixte |
| DELETE /paniers/{id}/lignes/{sku} | 200 | retrait et panier actualisé |
| POST /commandes | 201 | commande payée, stock et panier recalculés |
| GET /commandes/{numero} | 200 | égalité avec la commande créée |
| POST /commandes/{numero}/expedition | 200 | expédition puis transition incompatible refusée |
| DELETE /commandes/{numero} | 204 | corps vide, stock restitué selon le domaine |
| POST /assistant/questions | 200 | texte et sources |

Les onze modèles ont reçu un exemple valide puis des variations champ par champ. CategorieDto, ProduitDto, PanierDto, LignePanierDto, CommandeDto, LigneCommandeDto et ReponseDto ont été alimentés par les réponses réelles. PanierIn accepte ses valeurs par défaut. CommandeIn contraint le moyen. LigneIn accepte 1 à 99, convertit true, "1" et 1.0 en 1 et rejette 1.5, 0 et 100. QuestionIn accepte 3 et 300 caractères, refuse 2, 301 et les blancs seuls. Les modèles ignorent les champs supplémentaires. Ces observations Pydantic ne créent aucune nouvelle règle métier.

## Parcours et concurrence

Chrome a confirmé quatre commandes simulées avec un POST par validation. Carte 334,80 DH, virement 3 600 DH, mobile 49 DH et livraison 255 DH. Le refus 402 conserve les trois tapis et le stock avant nouvel essai. Les tests M07 couvrent aussi les conflits 409, événements, montants et transitions répétées. Aucun encaissement réel.

Les 15 scénarios M07 ont réussi lors de 20 séries supplémentaires avec fixtures neuves, soit 300 exécutions. Synchronisation par événements, verrou par Etat, aucune garantie entre processus. Voir repetitions.txt.

## Évaluation documentaire

Résultats M09 reproduits à l’identique dans rag1. Critères 98/100, complétude 62/65, validation antérieure 23/26, finale 24/24. Abstentions excessives C053, C054, V03, V04 et V12. Ces jeux déjà connus ne constituent pas une nouvelle validation indépendante.

## Navigateur et anomalies ouvertes

Chrome 159.0.8154.109 piloté par Playwright, Uvicorn local à un seul worker. Le parcours principal passe 17 groupes de contrôles. Les vues 360×800, 390×844, 768×1024, 1024×768 et 1440×900 passent les contrôles de largeur, libellés, clavier et focus. Les parcours métier ne sont pas répétés intégralement à chaque taille. Les erreurs réseau, réponses tardives, redémarrage, stockage indisponible et interruptions autour du paiement ont été simulés ou provoqués localement. Aucun échec JavaScript inattendu dans le parcours principal. Fermeture vérifiée des ports après les essais. Aucune conclusion WCAG ou multi-navigateur.

### M10-A-01 · Compteur incohérent après réponse incomplète · gravité moyenne

Avec un article, intercepter la réponse d’ajout et retourner HTTP 200 avec {}. Dans web/boutique.js, afficherPanier remplace courant et le compteur avant de consulter les lignes. Le compteur devient (undefined) au lieu de rester à (1). Le bouton de relecture retrouve le même panier et son article. Un JSON syntaxiquement illisible conserve le compteur. La réponse incomplète a été simulée, aucune perte serveur constatée. Preuves incident.log, regression.log (assertion rouge hors pytest), proof/incomplet.png et proof/apres-relecture.png. Proposition soumise à autorisation, valider le DTO entier avant de remplacer l’état et le DOM.

### M10-A-02 · Retour d’un tapis · gravité moyenne

Dans la boutique, « Puis-je retourner un tapis ? » donne la règle des sept jours seule, score 0,341, source retours.md › Retourner un article. Le support demande aussi de considérer l’exception sur mesure. La question B33 précisant « sur mesure » réussit. Voir tapis.log et proof/tapis.png. Proposer une clarification ou citer aussi l’exception, puis réévaluer sur un jeu complémentaire dédié en préservant B33. Aucune modification du moteur ou du corpus.

## Qualité et préparation CI

848/848 historiques avant et après, empreinte SHA-256 des identifiants joints par LF sans LF terminal 6d7a30f26bbed9f5a878d1b5353536a0bce8f9605a28e2f2fbd43de84cd590c5. Les deux tests complémentaires de tests/test_m10_recette.py vérifient les prix inclusifs et la conservation du panier mixte. Total 850/850. Couverture identique de 98,71794871794872 % avec 1890/1910 lignes et 420/430 branches. API, assistant, schemas et donnees_demo à 100 %. OpenAPI inchangé, SHA-256 66db579674026fb1cbb593484630e74ebe8d991742bf20335ba14e398ef176e2 avec json.dumps(app.openapi(), sort_keys=True) en UTF-8. Ruff conforme sur 111 fichiers, pip check conforme et démonstration à 423,80 DH.

Le workflow ci.yml installe requirements.txt, contrôle Ruff, exécute pytest avec couverture XML sous Ubuntu et Python 3.12 et 3.15. L’analyse SonarCloud conditionnelle sous 3.15 utilise coverage.xml, soukconnect et tests, projet SohaibHabab_soukconnect de sohaibhabab. Les fichiers TP8 non suivis doivent être inclus dans une éventuelle livraison autorisée. Aucun déclenchement distant ni validation de ces deux interpréteurs ici.

## Reproduction

Depuis la racine avec .venv, lancer python -m pytest --ignore=tests/test_m10_recette.py puis python -m pytest --cov=soukconnect --cov-branch --cov-report=term-missing, python -m ruff check ., python -m ruff format --check ., python -m pip check, python -m soukconnect.demo et git diff --check. Les blocs officiels temporaires et les essais navigateur ne sont pas comptés dans pytest. Les scripts et résultats bruts sont dans le ZIP de preuves. Avec PYTHONPATH pointant sur la racine, exécuter contrats.py, repeter.py puis comparaison_finale.py avec un nouveau dossier de sortie. Pour Chrome, utiliser Node avec playwright-core disponible et lancer avec Python serve.py suivi du nom du script audit.cjs, incident.cjs, regression.cjs ou tapis.cjs depuis une copie des preuves. regression.cjs doit échouer tant que M10-A-01 reste présent. Le script de validation dépend des copies locales du support et de l’environnement Windows d’origine.

## M10-A-CORRECTION

### Périmètre et référence du 28 décembre 2026

Sohaib a autorisé uniquement la correction du panier et des réponses de retour, les tests et leur traçabilité. Windows, Python 3.13.15 de .venv. Branche feature/tp8-api-ia à 5179a5a052d9b4dbdc615601820b6f115ac33bec, identique aux références locales main et origin/main. Les 37 chemins différents de HEAD étaient déjà présents. Sauvegarde vérifiée de 127 fichiers, SHA-256 4b69249a8afeaa51b29410fd8c0a6e4826cbf312f16b476c327b767f935fe5f6. Les quatre exports M10-A et les six tags ont été contrôlés.

### M10-A-01 · Panier

Sur une réponse HTTP 200 simulée contenant {}, afficherPanier affectait courant et le compteur, puis effaçait la liste avant de lire les lignes. Chrome a reproduit (undefined) au lieu de (1). La relecture retrouvait le même identifiant et un article. Le test original regression.cjs échouait réellement.

Dans web/boutique.js, la validation des champs de PanierDto et LignePanierDto précède désormais la préparation du fragment DOM et du total. Les montants sont des centimes entiers représentables, les quantités positives et les totaux cohérents avec les lignes du panier. Aucune limite de 99 sur un cumul. La création écrit l’identifiant local après validation. Les lectures et mutations vérifient l’identité du panier. Une réponse invalide préserve le dernier affichage valide et bloque les mutations jusqu’à actualisation. Au premier chargement sans état valide, le compteur reste vierge et le total indisponible. Aucun panier vide fictif.

Le même test regression.cjs passe avec (1). Le script panier.cjs vérifie 42 états et observe 43 requêtes panier émises par la page. Les lectures de référence par le pilote sont distinctes. Il contrôle compteur, lignes, total, boutons, messages, identifiant et requêtes. Les objets vides, valeurs nulles, tableaux, chaînes, champs absents, identifiant différent, lignes mal typées ou incomplètes, quantité ou prix invalide, cumul incohérent, JSON illisible et HTTP 500 conservent l’état. Création invalide, restauration initiale, panier vide puis plusieurs lignes, relecture et réponse tardive avec tentative de retrait sont couverts. Après ajout ou suppression, le pilote livre une réponse incomplète avec ou sans transmission au serveur. Une seule mutation part de la page, puis le GET explicite retrouve le vrai panier. Aucun échec JavaScript non géré. Le navigateur ne peut pas déduire le résultat serveur d’une réponse perdue.

### M10-A-02 · Retour d’un tapis

La question « Puis-je retourner un tapis ? » renvoyait uniquement le délai général, score 0,341. La sélection thématique ne reconnaissait aucune exception en l’absence de précision. L’exercice 8 demande d’améliorer la complétude sans régression et suggère notamment deux passages. Il ne prescrit pas une formulation unique. Le choix retenu utilise la réponse multiple existante et distingue les deux possibilités sans présumer le type du tapis. Aucun texte commercial généré.

Réponse exacte affichée dans Chrome après correction, score 0,438 calculé par le mécanisme existant de minimum des scores des passages sélectionnés, arrondi à trois décimales.

> Vous disposez de 7 jours après la réception pour retourner un article qui ne vous convient pas. Il doit être renvoyé dans son emballage d'origine, non utilisé. Signalez le retour depuis la page « Mes commandes » avant de renvoyer le colis.
>
> Les produits sur mesure, comme un tapis tissé aux dimensions demandées, ne sont ni repris ni échangés. Les produits cosmétiques ouverts, comme une huile d'argan dont le flacon a été entamé, ne peuvent pas être retournés pour des raisons d'hygiène.

Sources affichées dans l’ordre, retours.md › Retourner un article et retours.md › Articles qui ne peuvent pas être retournés. Le second extrait entier mentionne aussi les cosmétiques. Le tapis standard obtient la première source seule, le sur-mesure la seconde. Le moteur distingue les négations de personnalisation, la fabrication spéciale, les dégâts à réception et la demande de remboursement. Aucun changement de FAQ, API, DTO, domaine, modèle de score ou jeu historique.

### Résultats avant et après

| Contrôle | Avant | Après |
|---|---:|---:|
| Tests historiques isolés | 850/850 | 850/850 |
| Nouveaux tests de retour isolés | 9 réussites, 8 échecs | 17/17 |
| Suite permanente | 850/850 | 867/867 |
| Lignes | 1890/1910 | 1900/1920 |
| Branches | 420/430 | 426/436 |
| Couverture combinée | 98,71794871794872 % | 98,72665534804754 % |
| assistant, api, schemas, donnees_demo | 100 % chacun | 100 % chacun |
| B12 et B17 extraits du support | 21/21 et 8/8 | 21/21 et 8/8 |
| B18 Hit@1, Hit@3 et fidélité | 14/14 chacun | 14/14 chacun |
| Concurrence M07 | 15/15 | 15/15 |
| Ruff check et format | conforme, 112 fichiers | conforme, 113 fichiers |
| pip check et git diff --check | conformes | conformes |
| Démonstration | 423,80 DH | 423,80 DH |

Les essais navigateur, blocs extraits et corpus ne s’ajoutent pas au total pytest. L’avertissement Git sur les fins de ligne de web/index.html préexistait. Le fichier est inchangé. Ruff compte un fichier de plus au départ que lors du précédent contrôle avant création de la documentation M10-A.

Empreintes SHA-256 des identifiants collectés, joints par LF sans LF terminal.

- 848 antérieurs — 6d7a30f26bbed9f5a878d1b5353536a0bce8f9605a28e2f2fbd43de84cd590c5
- 850 avant et après — fc7d09b6d54dcd4fdfac5748897b6585e7a28c49032c4f94b18bd28f4a01ac95
- 867 finaux — 3707abd9b6298ff13d64dac905bf69369287c9e6365223d7825be425f3fe184d
- OpenAPI inchangé — 66db579674026fb1cbb593484630e74ebe8d991742bf20335ba14e398ef176e2 selon json.dumps(app.openapi(), sort_keys=True) en UTF-8.

### Évaluations documentaires

Les sorties M09 avant et après sont identiques octet par octet, y compris les résultats individuels, scores et citations. Critères 98/100, complétude 62/65, validation précédente 23/26, finale 24/24. C055, V10, V11, V15 et V17 inchangés. Les cinq abstentions excessives C053, C054, V03, V04 et V12 subsistent hors périmètre.

Corpus synthétiques figés avant interrogation. R désigne la règle générale, E les exclusions, M le remboursement, D les dégâts. RE attend les deux passages dans cet ordre. La clé vide impose l’abstention. Les tests comparent les extraits intégraux et les sources.

- Développement, mêmes 17 questions que les tests ciblés, 9/17 puis 17/17. SHA-256 07ebbe31db906ea6d70854e09b8cbdc559de2a049ec8ba72566eb77ab289eab4.
- Réserve, 12 autres formulations, 7/12 puis 12/12. SHA-256 5acee3c7a79d51f535391092dff3bdf1811d4fb8c2bbc79c6f58bf109c86f9cc.

Les cinq écarts initiaux de réserve concernent trois retours ambigus, un tapis non personnalisé et un tapis tissé aux dimensions du client. Les cas hors corpus sur la TVA, la garantie et le stock restent sans réponse commerciale. Les questions de réserve étaient connues du rédacteur et le résultat agrégé initial était visible. Il ne s’agit pas d’une validation humaine indépendante. La détection lexicale ne couvre pas toutes les paraphrases.

### Navigateur et reproduction

Chrome 159.0.8154.109 seul, Playwright et Uvicorn sur 127.0.0.1 avec un worker. Le parcours M10-A a réussi ses 17 groupes, avec 149 événements réseau et 11 captures. Catalogue, clavier, focus, restauration, paiements simulés, refus, double soumission et citations contrôlés. Vues 360×800, 390×844, 768×1024, 1024×768 et 1440×900. Les erreurs réseau provoquées figurent dans les journaux. Fermeture des ports confirmée. Sept captures complémentaires dans complement/proof et 23 PNG au total avec les reproductions.

Depuis la racine, utiliser le Python de .venv et les commandes de la section M10-A en remplaçant l’exclusion historique par --ignore=tests/test_m10_correction.py. Lancer séparément python -m pytest -q tests/test_m10_correction.py et la collecte --collect-only -q. Dans une copie des preuves, créer un dossier de sortie neuf et passer son nom à corpus.py puis un sous-dossier inédit à comparaison_finale.py. Les scripts de validation dépendent du support Windows local. Pour Chrome, lancer avec Python vert/serve.py regression.cjs, vert/serve.py audit.cjs puis complement/serve.py panier.cjs depuis la racine, avec Node et playwright-core disponibles. Reproduire le rouge sur une copie M10-A uniquement. Les journaux rouge et vert, états, corpus et couvertures sont archivés séparément.

### Verdict

Les deux anomalies reproduites sont corrigées sur les parcours contrôlés. Proposition de validation soumise à Sohaib et à l’audit indépendant ChatGPT. Aucun lancement de M10-B ou M11, aucune publication. La sécurité reste hors de cette recette.

## M11-A · Préparation locale

M10 est clos pédagogiquement [avec réserves](securite_tp8.md). Le 28 décembre 2026, la suite Windows de 867 tests a conservé 98,72665534804754 % de couverture. B12, B17, B18, les 15 scénarios de concurrence et les résultats individuels M09 sont préservés. La boutique, /docs, /openapi.json et le filtre prixMax=30000 ont répondu 200 sur le port local 8000, fermé après vérification. Les parcours Chrome détaillés plus haut datent de M10. Les vérifications distantes restent [à effectuer](livraison_tp8.md).

## M11-B · Correction pédagogique après W292

Les mentions de blocs temporaires et les nombres des sections précédentes décrivent les campagnes historiques. La copie binaire des trois blocs avec un LF final supplémentaire conserve les sources officielles. Les seuils B17 sont inchangés. Depuis la racine, suivre les [commandes du README](../../README.md).

La suite historique passe seule (867), avec B12 (888), puis avec B12 et B17 (896). La suite de M11-B passe avec 903 identifiants uniques et conserve les 867 identifiants dans leur ordre. Couverture combinée de 98,72665534804754 % (1900/1920 lignes, 426/436 branches). Les 15 cas de concurrence M07 passent. Ruff, pip check et la démonstration à 423,80 DH sont conformes. OpenAPI reste identique.

B18 affiche Hit@1 et Hit@3 à 14/14 sur B33 et termine avec le code 0. La comparaison séparée des réponses aux extraits de FAQ confirme 14/14. Le jeu complémentaire contient six cas de régression connus. Un test vérifie son contrat et six cas paramétrés interrogent l’API. La question du tapis reçoit les passages « Retourner un article » et « Articles qui ne peuvent pas être retournés », score 0,438. Les sorties M09 restent identiques, avec 98 critères satisfaits sur 100 et 62 réponses complètes sur 65. Les populations restent séparées.

Le workflow existant ajoute uniquement l’exécution de B18. Vérification YAML locale par comparaison des structures avant/après. La CI GitHub et SonarCloud restent à observer. Les réserves de sécurité M10-B demeurent.

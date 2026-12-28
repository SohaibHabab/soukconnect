# SoukConnect

SoukConnect est une marketplace pédagogique de coopératives marocaines développée par [Sohaib HABAB](https://github.com/SohaibHabab) pour le module M114 à INNIA Settat. Le parcours relie la recherche d’un produit à sa commande, puis à une réponse documentée du service client.

**Version cible v1.0.0 en préparation locale.** La release officielle reste à publier. Démonstration sur la boucle locale, avec des données fictives uniquement.

## Essayer la boutique

Dans un état neuf, limiter le prix à 200 DH, ajouter deux huiles d’argan ARG-250 et choisir la carte de test du support. Le total attendu est de 334,80 DH, dont 35 DH de livraison. Demander ensuite « Puis-je retourner un tapis ? » et examiner les deux sources.

| Surface | Fonctionnalités disponibles |
|---|---|
| Boutique HTML, CSS et JavaScript | 12 produits de 4 coopératives, recherche par mots, arbre de catégories, prix, ajout et retrait, relecture du panier, paiement simulé par carte, virement, mobile ou livraison, confirmation et assistant |
| API FastAPI | Parcours de la boutique, détail produit, consultation, expédition et annulation des commandes |
| Domaine Python | Réservation et libération du stock, prix figés, alertes locales de stock bas après paiement, remises, codes promotionnels et acquis des TP précédents |

Les avis, favoris, exports des ventes, tarifs par ville, codes promotionnels et l’historique annuler/rétablir ne disposent pas de commandes dédiées dans la boutique TP8. L’alerte de stock utilise un événement interne sans envoi réel de courrier.

## Installation et lancement

Python 3.12 minimum. Sur le poste de préparation, utiliser la copie locale contenant le TP8. Le clonage ci-dessous s’adresse aux lecteurs après publication du code sur main. Un clone antérieur ne contient pas les ajouts locaux.

```sh
git clone https://github.com/SohaibHabab/soukconnect.git
cd soukconnect
```

Windows PowerShell avec Python installé dans le PATH

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS, sous un shell compatible avec Bash

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Depuis la racine, environnement activé

```sh
python -m pip install -r requirements.txt
python -m pytest
python -m soukconnect.demo
python -m uvicorn soukconnect.api:app --host 127.0.0.1 --port 8000 --workers 1
```

Ouvrir la [boutique](http://127.0.0.1:8000/), [Swagger UI](http://127.0.0.1:8000/docs) ou le [schéma OpenAPI](http://127.0.0.1:8000/openapi.json). Arrêter avec Ctrl+C. Les paniers et commandes disparaissent au redémarrage. La démo Python utilise un autre jeu de données et affiche 423,80 DH.

## Contrat HTTP

Préfixe `/api/v1`. Montants en centimes entiers, par exemple 14990 pour 149,90 DH. Le tableau donne le statut nominal et les principales erreurs métier. OpenAPI déclare aussi 422 pour la validation des paramètres ou du corps sur toutes ces opérations sauf la lecture des catégories. Les gestionnaires métier de [api.py](soukconnect/api.py) complètent le schéma.

| Méthode | Chemin relatif au préfixe | Entrée et résultat | Succès | Erreurs métier courantes |
|---|---|---|---|---|
| GET | /produits | q, categorie, prixMin, prixMax facultatifs, liste triée | 200 | — |
| GET | /produits/{sku} | ProduitDto | 200 | 404 |
| GET | /categories | CategorieDto récursif | 200 | — |
| POST | /paniers | PanierIn facultatif, PanierDto | 201 | 400 |
| GET | /paniers/{panier_id} | PanierDto | 200 | 404 |
| POST | /paniers/{panier_id}/lignes | LigneIn, PanierDto | 200 | 404, 409 |
| DELETE | /paniers/{panier_id}/lignes/{sku} | PanierDto actualisé | 200 | 404 |
| POST | /commandes | CommandeIn, CommandeDto | 201 | 400, 402, 404, 409 |
| GET | /commandes/{numero} | CommandeDto | 200 | 403, 404 |
| POST | /commandes/{numero}/expedition | CommandeDto | 200 | 404, 409 |
| DELETE | /commandes/{numero} | Aucun corps | 204 | 404, 409 |
| POST | /assistant/questions | QuestionIn, ReponseDto | 200 | — |

Exemple de parcours avec Swagger. Créer un panier avec `{}`, reprendre son champ `id` dans le chemin d’ajout et envoyer `{"sku":"ARG-250","quantite":2}`. Pour commander, remplacer ID par cet identifiant dans `{"panier_id":"ID","moyen":"virement"}`. Pour interroger l’assistant, envoyer `{"question":"Puis-je retourner un tapis ?"}`.

L’en-tête facultatif `X-Client-Email` de consultation des commandes est déclaratif. Il ne prouve aucune identité.

## Architecture et choix de la pile

FastAPI réutilise le domaine Python, valide les entrées avec Pydantic et génère OpenAPI. Les montants restent en Decimal dans le domaine. Le frontend appelle l’API de même origine par fetch. Ce choix permet la démonstration dans un processus avec un état partagé. Voir les [décisions TP8](docs/conception/decisions_tp8.md).

```mermaid
flowchart TD
    Boutique[Interface web] --> API[FastAPI et DTO]
    API --> Catalogue[ServiceCatalogue]
    API --> Factory[MoyenPaiementFactory]
    API --> Service[ServiceCommande]
    API --> Paniers[DepotPaniers]
    Service --> Domaine[Commande et Panier]
    Service --> Commandes[DepotCommandes]
    Service --> Bus[Evenements]
    Bus --> Alertes[AlerteStock]
    API --> Assistant[AssistantClient]
    Assistant --> FAQ[Passages des quatre FAQ]
```

| Patron | Mise en œuvre |
|---|---|
| Repository · TP8 | DepotPaniers et DepotCommandes dans [depots.py](soukconnect/depots.py) isolent le stockage mémoire |
| Factory · TP8 | MoyenPaiementFactory dans [fabrique_paiement.py](soukconnect/fabrique_paiement.py) construit le moyen choisi |
| Facade · TP8 | ServiceCommande dans [service_commande.py](soukconnect/service_commande.py) orchestre réservation, paiement, compensation, enregistrement et événement |
| DTO · TP8 | PanierDto, CommandeDto et les autres modèles de [schemas.py](soukconnect/schemas.py) définissent les échanges |
| Observer · TP7 | [Evenements](soukconnect/evenements.py) notifie [AlerteStock](soukconnect/alerte_stock.py) |
| Strategy · domaine et TP8 | [PolitiqueRemise](soukconnect/remise.py), [PolitiqueLivraison](soukconnect/livraison.py) et [Generateur](soukconnect/assistant.py) rendent les stratégies interchangeables |
| Template Method · TP7 | [ExportVentes](soukconnect/export_ventes.py) organise la sélection puis le formatage par ExportCSV ou ExportTexte |
| Command et Composite | [Historique et AjouterArticle](soukconnect/actions_panier.py) gèrent les actions, [Categorie](soukconnect/categories.py) organise les sous-catégories |

## Assistant documentaire

Le chargement de production vérifie le dossier, les noms et les empreintes des [quatre FAQ](donnees/faq). Les titres délimitent les passages. La normalisation traite notamment casse et accents. La recherche pondère les termes par TF-IDF et classe les passages par similarité cosinus. La sélection par thème peut restituer deux passages. Les extraits sont cités avec leur fichier et leur titre. L’assistant s’abstient si les indices manquent ou si le score retenu est inférieur à 0,12. Le mode actif est extractif. GenerateurOllama est optionnel et désactivé par défaut. Il accepte uniquement HTTPS avec un port explicite pour localhost ou 127.0.0.1 ; la connexion se fait sur 127.0.0.1 avec validation du certificat et de son identité. Pour l’utiliser, configurer un service TLS local (par exemple un proxy local distinct du serveur Ollama HTTP) avec un certificat de confiance valable pour 127.0.0.1, puis renseigner son URL. Ollama standard sur le port 11434 ne fournit pas ce TLS ; en cas de HTTP refusé, de TLS indisponible, de certificat invalide ou d’erreur de transport, le repli extractif reste actif. Aucun essai avec un modèle réel ni un proxy TLS configuré dans cette recette.

Sur les [14 questions de référence](donnees/eval_assistant.json), Hit@1, Hit@3 et fidélité documentaire atteignent chacun 14/14. Le [jeu M09](docs/conception/robustesse_assistant_m09.md) satisfait 98 critères sur 100 et 62 cas documentaires sur 65 sont complets. Ces critères propres au corpus ne mesurent pas la précision générale. C053, C054, V03, V04 et V12 restent des abstentions excessives.

## Qualité et limites de la démonstration

```sh
python -m pytest --cov=soukconnect --cov-branch --cov-report=term-missing
python -m ruff check .
python -m ruff format --check .
python -m pip check
```

Sous Windows avec Python 3.13.15, 903 tests permanents réussis, couverture combinée de 98,73 % pour un seuil de 80 %. Ruff et pip check conformes. Exécutions distinctes des blocs B12 (21/21), B17 (8/8), B18 (14/14) et des 15 cas de concurrence M07. La [CI](.github/workflows/ci.yml) cible Python 3.12 et 3.15 sous Ubuntu. La [CI de référence TP8](https://github.com/SohaibHabab/soukconnect/actions/runs/52308959286) au commit b7abdd4 a réussi sur les deux versions Python. SonarCloud a signalé deux alertes (fiabilité C, sécurité B). La correction M11-C préparée sur une copie Linux porte la suite à 922 tests et conserve 98,73 % de couverture combinée, mais sa nouvelle CI et son Quality Gate restent à vérifier après publication autorisée.

M10 est clos pédagogiquement avec réserves. Aucune authentification réelle, données en mémoire et verrou limité à une instance Etat dans un processus. Daybreak indisponible, avis de dépendances incomplets. Déploiement public déconseillé. Voir les [limites de sécurité](docs/conception/securite_tp8.md).

### Rejouer les évaluations

Les blocs officiels [B12](tests/test_api.py), [B17](tests/test_assistant.py) et [B18](mesures/evaluer_assistant.py) sont désormais permanents. Chaque fichier reprend les octets du bloc HTML suivis d’un seul LF terminal. Depuis la racine, environnement activé, lancer les commandes suivantes.

```sh
python -m pytest tests/test_api.py -v
python -m pytest tests/test_assistant.py -v
python -m mesures.evaluer_assistant
python -m pytest tests/test_evaluation_complementaire.py -v
```

Le workflow lance pytest sur toute la suite. Le test B17 impose Hit@1 ≥ 0,75 et Hit@3 ≥ 0,90. Après pytest, B18 affiche les scores sur les 14 questions B33 sans imposer lui-même les seuils. La fidélité des extraits a été contrôlée séparément en local. La CI de référence b7abdd4 a exécuté avec succès cette étape sur les deux versions ; la réanalyse de la correction M11-C reste à obtenir.

Le [jeu complémentaire](donnees/eval_assistant_complementaire.json) contient six cas connus de retour. Son test de structure et les six appels à l’API sont inclus dans le total permanent. « Puis-je retourner un tapis ? » exige les deux extraits, règle générale et exception sur mesure. Les autres cas distinguent standard, sur mesure, non personnalisé, dégât à réception et remboursement. Ce jeu de régression est distinct de B33 et des mesures M09.

## Dossier de livraison

[Conformité](docs/conception/conformite_tp8.md) · [Recette](docs/conception/recette_tp8.md) · [Plan de livraison](docs/conception/livraison_tp8.md) · [Soutenance](docs/conception/soutenance_tp8.md) · [Journal IA](IA.md)

## Historique du domaine Python

TP1 a posé l’environnement et Git, TP2 le modèle objet, TP3 l’héritage et les interfaces.

Une coopérative publie des produits en stock, sur mesure ou numériques. Le panier vérifie leur disponibilité et la commande réserve le stock, applique une remise facultative et fige les conditions de livraison. Quatre moyens de paiement simulés produisent des reçus. Aucun débit bancaire réel n’est effectué.

Le TP4 ajoute l’annulation et le rétablissement dans le panier, une file de préparation des commandes acceptées et un catalogue indexé par SKU et nom de coopérative. Chaque historique refuse la réinscription d’une action encore présente dans l’une de ses deux piles. Pour rejouer une action annulée, utiliser `retablir()`. Voir les [structures linéaires](docs/conception/structures_lineaires.md) et le [rapport de mesures](docs/mesures/predictions_tp4.md).

Le TP5 organise les catégories en arbre et permet de rechercher des produits dans une fourchette de prix, bornes incluses. Le [rapport de mesures](docs/mesures/rapport_tp5.md) compare le filtre linéaire, l’arbre binaire de recherche et une liste triée avec `bisect`.

Le TP6 permet d’appliquer un code promotionnel à une commande. Par exemple, le code `BIENVENUE` à 10 % retire 29,98 DH d’un panier de 299,80 DH. Le sous-total après remise est de 269,82 DH. Le code reste valable le jour de son expiration.

Consulter la [documentation technique](docs/README.md) et le [journal IA](IA.md).

Le TP7 ajoute les avis, les alertes de stock, la recherche par mots-clés, les favoris, les exports et la livraison par ville. Voir le [sprint](docs/sprint.md). Les tags historiques sont `tp1`, `tp2`, `tp3`, `tp4`, `tp5` et `tp6`. Le TP7 est intégré à la base du TP8 sans tag tp7.

Au TP6, les 377 tests regroupaient 340 cas du TP5, 6 cas avec doublures et 31 cas sur les promotions. Voir la [stratégie de tests](docs/conception/strategie_tests.md).

## Qualité du TP6

Pour vérifier le seuil de 80 % sur les lignes et les branches combinées, lancer cette commande depuis la racine. Ouvrir ensuite `htmlcov/index.html` pour repérer les chemins non couverts.

```powershell
python -m pytest --cov --cov-report=term-missing --cov-report=html --cov-report=xml
```

Résultats de la [PR #7](https://github.com/SohaibHabab/soukconnect/pull/7) au commit [c7fe218](https://github.com/SohaibHabab/soukconnect/commit/c7fe2188c50221e08fd27b3e16f93bd1a563259b) du 20 décembre 2026.

| Contrôle | Résultat | Périmètre |
|---|---|---|
| [GitHub Actions · Python 3.12](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610/job/156263436591) | 377 tests réussis, Ruff conforme, 97,50 % | Couverture globale Pytest |
| [GitHub Actions · Python 3.15](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610/job/156263436381) | 377 tests réussis, Ruff conforme, 97,49 % | Couverture globale Pytest |
| [SonarQube Cloud](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) | **Quality Gate réussi**, 100 % de couverture et 0 % de duplication | Nouveau code de la PR |

Le [bilan SonarQube](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) indique zéro nouvelle anomalie de code, zéro point sensible de sécurité et un risque de dépendance de sévérité faible. Le [suivi de Pillow](docs/conception/strategie_tests.md#suivi-de-pillow) décrit la dépendance concernée.

### Tableau de bord SonarQube de la PR #7

[![Quality Gate réussi sur le nouveau code de la PR #7, couverture de 100 % et duplication de 0 %](docs/qualite/sonarqube-tp6-pr7.jpg)](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7)

Capture du 20 décembre 2026 pour la révision [8507c8f](https://github.com/SohaibHabab/soukconnect/commit/8507c8f40b82d49270b56e8bb1d6665584e6c43d). Les [deux jobs](https://github.com/SohaibHabab/soukconnect/actions/runs/50667165303) ont chacun exécuté les 377 tests avec succès.

## Mesures

Les mesures se lancent depuis la racine du dépôt. Les temps dépendent de la machine.

- TP4 · `python -m mesures.mesure_tp4`
- TP5 · `python -m mesures.bench_tp5`. Chaque exécution remplace le [CSV](docs/mesures/resultats_tp5.csv) et la [courbe](docs/mesures/courbe_tp5.png). Utiliser une copie de travail distincte pour conserver les mesures du rapport.

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           boutique du TP8
docs/          conception, mesures, documentation
mesures/       mesures TP4 et TP5 et évaluation TP8
donnees/       FAQ et jeux d’évaluation
IA.md          journal d'utilisation de l'IA
```

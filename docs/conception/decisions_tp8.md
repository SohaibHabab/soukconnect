# TP8 · Décision d’architecture de la boutique et de l’assistant

**Statut — proposition M02 à auditer.** La base est le contenu de la PR #14, commit
`5179a5a052d9b4dbdc615601820b6f115ac33bec`. Les modules TP8 décrits ici sont futurs.
M02 prépare les dépendances et les documents. La validation humaine reste à faire.

## Cadre du professeur

Le support M114, vue `v-tp8`, étapes 1 à 9, définit le parcours Python. Les numéros B
reprennent le repérage des blocs du rapport M01. Les étapes 2 à 5 séparent domaine,
services, dépôts et contrat HTTP. L’étape 7 fournit la boutique statique et l’étape 8
l’assistant évalué. Le contrat transporte des centimes entiers. Le domaine calcule en
`Decimal`. L’étape 9 demande une justification de la pile, une documentation utilisable,
des tests, une couverture minimale de 80 % et une Quality Gate verte à la livraison.

## Décision proposée

Retenir une application Python unique, avec séparation logique des couches. Elle conserve
les règles testées du TP7 et permet de tester les cas d’usage sans ouvrir de port réseau.
Une même origine suffit pour servir les fichiers web et le JSON. Le navigateur ne décide
ni du montant à payer, ni de la disponibilité des produits.

| Couche ou module prévu | Responsabilité et limites |
|---|---|
| Domaine existant | Client, coopérative, produit, panier, commande, paiement, remises et livraison conservent leurs signatures et invariants. Aucune dépendance vers FastAPI. |
| `depots.py` · Repository | Ranger les paniers sous UUID aléatoires et les commandes sous leurs numéros. Signaler les absences. Aucun calcul de prix. |
| `fabrique_paiement.py` · Factory | Traduire le choix carte, virement, livraison ou mobile en moyen de paiement. Recevoir la passerelle simulée par injection. |
| `service_commande.py` · Facade | Coordonner réservation, paiement, compensation, enregistrement et notification. Déléguer les transitions à Commande. |
| `service_catalogue.py` | Combiner Catalogue, Categorie, ArbrePrix et IndexTexte, en conservant le tri par prix. Partager les objets produits pour que le stock affiché reste cohérent. |
| `donnees_demo.py` | Construire les objets de démonstration, assembler Etat, relier les observateurs et charger les FAQ au démarrage. |
| `schemas.py` · DTO Pydantic | Valider les entrées, sélectionner les champs publics et convertir les montants à la frontière avec arrondi commercial. Exclure les données de carte des réponses. |
| `api.py` · FastAPI | Recevoir, valider, déléguer, traduire les erreurs et documenter le contrat versionné avec OpenAPI. Monter les ressources statiques après les routes. |
| `web/` · HTML, CSS, JavaScript | Présenter le catalogue, le panier, le paiement et les réponses sourcées. Utiliser fetch et textContent. Seul l’identifiant de panier est à conserver côté navigateur. |
| `assistant.py` · RAG | Découper les sections Markdown, filtrer les consignes suspectes, indexer par TF-IDF, chercher par similarité et produire une réponse extractive sourcée ou un refus. |

## Flux et injection

1. À la création de l’application, assembler un Etat par instance. Les dépendances vont
   de la frontière HTTP vers les services et le domaine. Aucun service n’importe le routeur.
   FastAPI fournit l’état à partir de la requête. Les tests pourront injecter un état neuf.
2. Pour une recherche, convertir les bornes en dirhams, combiner les filtres sur les SKU,
   puis projeter les résultats en DTO. Réindexer après modification du catalogue.
3. Pour un achat, retrouver le panier, construire le moyen puis déléguer à la façade.
   La commande réserve et vide le panier. Si le paiement est refusé, annuler, libérer
   le stock et restituer les lignes. Une réussite entraîne l’enregistrement puis
   `commande_payee`. Ne jamais publier cet événement lors d’un refus.
4. Pour une question, limiter l’entrée HTTP à 3–300 caractères, traiter seulement les FAQ
   de confiance et refuser sous le seuil de pertinence de 0,12. Le corpus et le jeu
   d’évaluation restent distincts. Aucun accès aux données de commande n’est nécessaire.

Les blocs B8 et B10 dépendent de l’assistant B16 dès l’import. Prévoir son chargement
avant les essais intégrés. La lecture du panier utilisée par B37 est à préserver malgré
son omission dans le tableau B21. Les exercices personnels des étapes 6 et 8 restent ouverts.

## Continuité avec les six stories du TP7

| Story | Réemploi et décision de périmètre |
|---|---|
| US-32 | Abonner AlerteStock au bus Evenements après paiement. Vérifier qu’un seul événement est émis et que la baisse du stock est visible. |
| US-33 | Réutiliser IndexTexte pour les mots utiles puis appliquer l’ordre du service catalogue. |
| US-31 | Préserver ServiceAvis, la preuve de livraison et l’unicité. Une expédition ne suffit pas pour publier un avis. |
| US-34 | Préserver ListeFavoris et sa limite par liste. Une future exposition nécessiterait un propriétaire fiable. |
| US-35 | Préserver les exports des ventes et les prix historiques. Un filtrage par nom ne suffit pas pour autoriser une coopérative. |
| US-36 | Garder les deux politiques. B6 utilise la livraison standard et B29 la décrit. La stratégie ville reste injectable sans activation implicite. |

Le support branche explicitement US-32 et US-33. Les autres services restent disponibles
et couverts par la non-régression. Leur exposition publique demanderait un périmètre validé.

## Limites et sécurité

- Le processus détient les paniers, les commandes, les alertes et les stocks de démonstration.
  Un redémarrage efface cet état. Des processus multiples ne le partagent pas. La compensation
  métier ne garantit ni atomicité concurrente ni reprise après une panne de paiement.
- L’en-tête facultatif de courriel simule l’identité. L’UUID ne prouve pas la propriété.
  Recommandation pour toute ouverture publique future — authentifier, contrôler propriétaire
  et rôle, isoler les coopératives par identifiant et protéger les réservations concurrentes.
- Utiliser exclusivement des données fictives. Écarter les corps sensibles des journaux et
  des outils IA. Rendre les contenus comme texte et traiter les extraits comme des données.
  Le filtre lexical ne suffit pas à garantir l’absence d’injection.
- Les réponses pédagogiques ne créent aucune nouvelle politique du domaine. Le jeu enrichi
  et l’amélioration des réponses relèvent d’une étape ultérieure.

## Alternatives examinées

Le parcours Java nécessiterait une seconde pile et un raccord au métier Python.
Next.js ajouterait une chaîne de construction sans nécessité pour les trois fichiers fournis.
Une base transactionnelle serait utile pour la concurrence mais dépasse la démo mémoire.
Le générateur Ollama et le conteneur sont des bonus. Aucun de ces choix n’est engagé ici.

## Compatibilité et vérification


Le fichier B1 conserve les quatre outils existants et ajoute fastapi>=0.160,
uvicorn>=0.50 et httpx2>=2.18. Les essais Windows isolés sur Python 3.12.16 et 3.15.3
ont validé les trois bornes exactes 0.160.0, 0.50.0 et 2.18.0 ainsi que la résolution
0.169.1, 0.58.0 et 2.18.2. Dans les deux configurations, Starlette 1.11.2 utilise
httpx2.Client pour TestClient. La requête du schéma OpenAPI d’une application vide a
renvoyé 200. Le même contrôle a réussi sous Python 3.13.15 avec la résolution récente.
Ces observations portent sur les combinaisons testées, sans garantie pour toute
version ultérieure admise par les bornes ouvertes.

Pour les futurs tests, recréer Etat et ses dépôts par cas et ne pas supposer que les
compteurs globaux redémarrent. Comparer la collecte aux 539 identifiants historiques.
Distinguer les tests du domaine, les tests HTTP fournis et le parcours navigateur.
Évaluer séparément les 14 questions de référence avant tout enrichissement du corpus.

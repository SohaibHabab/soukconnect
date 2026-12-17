# SoukConnect — Règles métier

> Version 0.2 · TP2 — Domain Core

## 1. Principes fondamentaux

Le domaine métier de SoukConnect est indépendant de l'interface utilisateur, de la base de données et des services externes.

Chaque objet protège ses propres invariants. Toute opération métier refusée doit préserver la cohérence des données.

## 2. Catalogue et coopératives

| Identifiant | Règle métier |
|---|---|
| RM-COOP-001 | Le nom d'une coopérative ne peut pas être vide. |
| RM-COOP-002 | Une coopérative ne peut publier que ses propres produits. |
| RM-COOP-003 | Un SKU ne peut pas être publié deux fois dans le même catalogue. |
| RM-COOP-004 | Le catalogue est consultable sans permettre sa modification directe. |
| RM-COOP-005 | La valeur du stock correspond à la valeur totale des articles disponibles au prix de vente courant. |

## 3. Produits, prix et stock

| Identifiant | Règle métier |
|---|---|
| RM-PRD-001 | Le SKU constitue l'identité stable du produit. |
| RM-PRD-002 | Le SKU respecte le format de trois lettres majuscules suivies d'un tiret et de deux à quatre chiffres. |
| RM-PRD-003 | Le nom du produit est obligatoire. |
| RM-PRD-004 | Le prix est exclusivement représenté par un Decimal fini. |
| RM-PRD-005 | Le prix reste strictement positif après arrondi au centime. |
| RM-PRD-006 | Le stock est un entier positif ou nul, hors booléens. |
| RM-PRD-007 | Toute quantité de mouvement est un entier strictement positif, hors booléens. |
| RM-PRD-008 | Une réservation supérieure au stock disponible est refusée sans modification du stock. |
| RM-PRD-009 | Le stock est modifié uniquement par les opérations métier autorisées. |
| RM-PRD-010 | Les SKU doivent être globalement uniques. Leur contrôle global sera introduit avec le catalogue centralisé. |

## 4. Intégrité financière

| Identifiant | Règle métier |
|---|---|
| RM-FIN-001 | La devise initiale est le dirham marocain (MAD). |
| RM-FIN-002 | Aucun calcul monétaire n'utilise de float. |
| RM-FIN-003 | L'arrondi monétaire utilise ROUND_HALF_UP au centime. |
| RM-FIN-004 | Les prix NaN et infinis sont refusés. |
| RM-FIN-005 | Le prix unitaire d'une ligne de commande est figé lors de sa création. |
| RM-FIN-006 | Les frais de livraison sont figés lors de la création de la commande. |
| RM-FIN-007 | La livraison est gratuite lorsque le sous-total dépasse strictement 500 DH. Sinon, elle coûte 35 DH. |

## 5. Clients

| Identifiant | Règle métier |
|---|---|
| RM-CLI-001 | Le nom du client est obligatoire. |
| RM-CLI-002 | L'adresse électronique doit respecter le format de validation défini. |
| RM-CLI-003 | L'adresse électronique est normalisée en minuscules. |
| RM-CLI-004 | Deux clients possédant la même adresse électronique normalisée représentent la même identité métier. |
| RM-CLI-005 | Un client peut être particulier ou professionnel. |
| RM-CLI-006 | L'identité du client ne peut pas être modifiée arbitrairement après sa création. |

## 6. Panier

| Identifiant | Règle métier |
|---|---|
| RM-PAN-001 | Un panier appartient à un seul client. |
| RM-PAN-002 | Un produit apparaît au maximum une fois dans un panier, selon son SKU. |
| RM-PAN-003 | Ajouter un produit existant cumule les quantités. |
| RM-PAN-004 | La quantité totale demandée ne peut pas dépasser le stock disponible au moment de l'ajout ou de sa modification. |
| RM-PAN-005 | Le panier vérifie le stock sans le réserver. |
| RM-PAN-006 | Retirer une quantité supérieure ou égale à celle présente supprime la ligne. |
| RM-PAN-007 | Retirer un produit absent déclenche une erreur explicite. |
| RM-PAN-008 | Les lignes du panier sont protégées contre les modifications externes non contrôlées. |
| RM-PAN-009 | Le sous-total d'un panier vide vaut Decimal("0"). |
| RM-PAN-010 | Le panier utilise les prix courants du catalogue avant la validation de la commande. |

## 7. Commandes

| Identifiant | Règle métier |
|---|---|
| RM-CMD-001 | Une commande ne peut pas être créée à partir d'un panier vide. |
| RM-CMD-002 | Toute commande possède un numéro unique dans le processus d'exécution courant. |
| RM-CMD-003 | La création d'une commande réserve les quantités de tous ses produits. |
| RM-CMD-004 | Si une réservation échoue, toutes les réservations précédentes de la même opération sont restaurées. |
| RM-CMD-005 | Le panier est vidé uniquement après la création réussie de la commande. |
| RM-CMD-006 | Une commande existante reste indépendante des modifications ultérieures du panier. |
| RM-CMD-007 | Les lignes de commande protègent les quantités et les prix enregistrés. |
| RM-CMD-008 | Toute transition de statut respecte la table TRANSITIONS. |
| RM-CMD-009 | Une annulation autorisée restitue le stock une seule fois. |
| RM-CMD-010 | L'historique des statuts est consultable en lecture seule. |
| RM-CMD-011 | Une commande peut contenir des produits de plusieurs coopératives, avec un statut global au TP2. |

## 8. Évolutions futures

Les fonctionnalités suivantes sont volontairement reportées :

- Unicité persistante des identifiants et des SKU.
- Transactions concurrentes avec une base de données.
- Expiration automatique des commandes non payées.
- Remboursements financiers réels.
- Gestion des expéditions par coopérative.
- Traçabilité de l'origine des produits artisanaux.
- Tarification professionnelle et multidevise.

Ces évolutions ne doivent pas compromettre la simplicité ni la compatibilité du modèle objet actuel.

## 9. Validation

Chaque invariant doit être associé à des scénarios de test pertinents. Une règle métier n'est considérée comme validée qu'après vérification de son implémentation.

**État :** proposition de conception à valider par les tests du TP2.
# SoukConnect — Règles métier

> TP3 à TP5 · Catalogue et transactions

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
| RM-COOP-005 | La coopérative additionne les valeurs de stock de ses produits. Seuls les articles en stock contribuent au prix de vente courant. |

## 3. Produits, prix et stock

| Identifiant | Règle métier |
|---|---|
| RM-PRD-001 | Le SKU constitue l'identité stable du produit. |
| RM-PRD-002 | Le SKU respecte le format de trois lettres majuscules suivies d'un tiret et de deux à quatre chiffres. |
| RM-PRD-003 | Le nom du produit est obligatoire. |
| RM-PRD-004 | Le prix est exclusivement représenté par un Decimal fini. |
| RM-PRD-005 | Le prix reste strictement positif après arrondi au centime. |
| RM-PRD-006 | Le stock de ProduitEnStock est un entier positif ou nul, hors booléens. |
| RM-PRD-007 | Toute quantité de mouvement est un entier strictement positif, hors booléens. |
| RM-PRD-008 | Une réservation supérieure au stock disponible est refusée sans modification du stock. |
| RM-PRD-009 | Le stock est modifié uniquement par les opérations métier autorisées. |
| RM-PRD-010 | Le SKU est unique dans chaque instance de Catalogue. Il n’existe pas de registre persistant partagé entre instances. |
| RM-PRD-011 | Produit est abstrait. ProduitEnStock réserve les unités disponibles et expédie en 3 jours. |
| RM-PRD-012 | ProduitSurMesure ajoute à ces 3 jours un délai de fabrication entier positif hors booléens. Les deux familles physiques exigent un poids Decimal fini strictement positif. |
| RM-PRD-013 | ProduitNumerique a un poids Decimal nul et un délai nul. Comme le sur-mesure, il accepte toute quantité valide sans stock à réserver, restituer ou valoriser. |

## 4. Intégrité financière

| Identifiant | Règle métier |
|---|---|
| RM-FIN-001 | La devise initiale est le dirham marocain (MAD). |
| RM-FIN-002 | Aucun calcul monétaire n'utilise de float. |
| RM-FIN-003 | L'arrondi monétaire utilise ROUND_HALF_UP au centime. |
| RM-FIN-004 | Les prix NaN et infinis sont refusés. |
| RM-FIN-005 | Le prix unitaire d'une ligne de commande est figé lors de sa création. |
| RM-FIN-006 | Les frais de livraison sont figés lors de la création de la commande. |
| RM-FIN-007 | La livraison est gratuite si le poids total est nul ou si le net après remise dépasse strictement 500 DH. Sinon, elle coûte 35 DH. |
| RM-FIN-008 | L’appelant choisit la politique. Par défaut SansRemise conserve le brut. RemisePro déduit 10 % et RemiseRamadan 15 %, avec arrondi du net au centime. |
| RM-FIN-009 | Appliquer une seule fois la stratégie. Avant réservation, refuser tout net autre qu’un Decimal fini au centime, strictement positif et inférieur ou égal au brut. |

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
| RM-PAN-004 | Le panier vérifie la disponibilité de la quantité cumulée à chaque ajout ou modification. Seul ProduitEnStock impose une limite de stock. |
| RM-PAN-005 | Le panier vérifie la disponibilité sans réserver de stock. |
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
| RM-CMD-011 | Une commande peut contenir des produits de plusieurs coopératives, avec un statut global. |
| RM-CMD-012 | Figer le net, la somme des poids multipliés par les quantités et le délai maximal avant réservation. |
| RM-CMD-013 | Si une réservation échoue, libérer les lignes déjà réservées dans l’ordre inverse. |

## Paiements simulés

| Identifiant | Règle métier |
|---|---|
| RM-PAY-001 | Tout montant et tout plafond bancaire initial doivent être des Decimal finis strictement positifs. |
| RM-PAY-002 | Carte de 13 à 19 chiffres ASCII après retrait des espaces, contrôle de Luhn et conservation des quatre derniers chiffres seulement. Plafond bancaire par défaut de 20 000 DH inclus. Seuls les débits acceptés sont enregistrés. |
| RM-PAY-003 | Mobile de dix chiffres ASCII commençant par 06 ou 07 après retrait des espaces. Carte et mobile simulent un encaissement immédiat. |
| RM-PAY-004 | Virement et paiement à la livraison restent à encaisser. La livraison accepte jusqu’à 3 000 DH inclus. |
| RM-PAY-005 | Vérifier la transition avant l’appel pour interdire un second débit séquentiel. Après acceptation, conserver un reçu immuable (moyen, montant, référence, encaissement) et passer à PAYEE. |
| RM-PAY-006 | PaiementRefuse laisse la commande en attente sans reçu et conserve historique et réservations. Une autre tentative ou une annulation reste possible. |
| RM-PAY-007 | Une annulation après acceptation conserve le reçu sans remboursement réel. |

## Structures linéaires du TP4

| Identifiant | Règle métier |
|---|---|
| RM-FILE-001 | Seule une commande PAYEE peut être ajoutée à la file de préparation, même en cas d’encaissement différé. La file ne surveille pas les changements ultérieurs de statut. |
| RM-FILE-002 | La prochaine commande est la première admise encore en attente de préparation. Son rang vaut 1. La consultation ne la retire pas. |
| RM-HIS-001 | Une action réussie devient annulable et efface les rétablissements possibles. Une action refusée laisse les piles intactes. |
| RM-HIS-002 | Transférer une action seulement après une annulation ou un rétablissement réussi. La restauration reste soumise au stock disponible. |
| RM-HIS-003 | Retirer ou modifier une ligne absente lève KeyError. L’annulation d’un retrait rétablit le produit réel et sa quantité avec une instance d’action dédiée. |
| RM-HIS-004 | Dans un historique, executer refuse par ValueError toute instance déjà annulable ou rétablissable, avant mutation. Deux instances égales restent distinctes, même sans hachage. |
| RM-HIS-005 | Transférer les identifiants avec les actions après succès. Un échec préserve les deux index. Effacer le futur libère les identifiants correspondants et permet une nouvelle inscription. |
| RM-CAT-001 | Refuser tout ajout en double sans modifier les index. Un retrait met à jour les deux index et supprime une liste secondaire devenue vide. |
| RM-CAT-002 | Regrouper les produits par nom de coopérative, homonymes compris. Retourner une copie de la liste dans l’ordre d’ajout. |

## Catégories du TP5

| Identifiant | Règle métier |
|---|---|
| RM-ARB-001 | Un SKU ne peut être classé qu’une fois dans un arbre de catégories. Un nouvel ajout du même SKU lève `ValueError` sans modifier le classement ni la valeur du stock. Deux racines indépendantes peuvent utiliser le même SKU. |

## 8. Évolutions futures

Les fonctionnalités suivantes sont volontairement reportées :

- Unicité persistante des identifiants et des SKU.
- Transactions concurrentes avec une base de données.
- Expiration automatique des commandes non payées.
- Remboursements financiers réels.
- Gestion des expéditions par coopérative.
- Traçabilité de l'origine des produits artisanaux.
- Sélection automatique du tarif professionnel et gestion multidevise.

Ces évolutions ne doivent pas compromettre la simplicité ni la compatibilité du modèle objet actuel.

## 9. Validation

Chaque invariant doit être associé à des scénarios de test pertinents. Une règle métier n'est considérée comme validée qu'après vérification de son implémentation.

Voir la [matrice de traçabilité](strategie_tests.md) pour les scénarios vérifiés du TP3 au TP5.

# SoukConnect — Stratégie de tests

> Version 0.2 · TP2 — Quality Engineering

## 1. Objectif

Garantir la conformité du modèle objet aux exigences du module M114 et vérifier la robustesse des règles métier propres à SoukConnect.

La qualité du projet repose sur des comportements vérifiés, et non uniquement sur l'absence d'erreurs de syntaxe.

## 2. Méthodologie

Le développement suit une démarche incrémentale inspirée du Test-Driven Development :

1. Identifier une règle métier.
2. Définir les scénarios de validation.
3. Écrire les tests.
4. Implémenter le comportement.
5. Exécuter les tests.
6. Améliorer le code sans modifier son comportement.
7. Enregistrer les modifications dans Git.

## 3. Principes de validation

Les tests doivent être :

- Indépendants.
- Reproductibles.
- Déterministes.
- Lisibles.
- Rapides.
- Sans dépendance à des services externes.

Les données utilisées dans les tests sont fictives.

## 4. Organisation des fichiers

| Fichier | Responsabilité |
|---|---|
| tests/test_environnement.py | Non-régression du TP1 |
| tests/test_cooperative.py | Publication et catalogue |
| tests/test_produit.py | Prix, identité et stock |
| tests/test_client.py | Identité et validation du client |
| tests/test_panier.py | Articles, quantités et sous-total |
| tests/test_commande.py | Transactions et cycle de vie |
| tests/test_demo.py | Parcours métier complet |

## 5. Matrice de traçabilité

### Coopératives

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-COOP-001 | Nom vide | Refus |
| RM-COOP-002 | Publication d'un produit appartenant à une autre coopérative | Refus |
| RM-COOP-003 | Publication répétée du même SKU | Refus |
| RM-COOP-004 | Modification directe du catalogue | Impossible via l'interface publique |
| RM-COOP-005 | Calcul de la valeur du stock | Montant Decimal exact |

### Produits

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-PRD-001 | Deux produits possédant le même SKU | Identité équivalente |
| RM-PRD-002 | SKU mal formaté | Refus |
| RM-PRD-003 | Nom vide | Refus |
| RM-PRD-004 | Prix de type float | Refus |
| RM-PRD-005 | Prix nul ou négatif | Refus |
| RM-PRD-005 | Prix positif devenant nul après arrondi | Refus |
| RM-PRD-006 | Stock initial négatif | Refus |
| RM-PRD-006 | Stock initial booléen | Refus |
| RM-PRD-007 | Quantité nulle, négative, booléenne ou non entière | Refus |
| RM-PRD-008 | Réservation supérieure au stock | Exception et stock inchangé |
| RM-PRD-009 | Modification directe du stock | Refus via l'interface publique |
| RM-PRD-010 | Unicité globale des SKU | Validation reportée au catalogue centralisé |

### Intégrité financière

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-FIN-002 | Calcul monétaire | Résultat de type Decimal |
| RM-FIN-003 | Arrondi de 1.005 DH | 1.01 DH |
| RM-FIN-004 | Prix NaN ou infini | Refus |
| RM-FIN-005 | Modification du prix après commande | Montant historique inchangé |
| RM-FIN-006 | Modification de la politique de livraison après commande | Frais historiques inchangés |
| RM-FIN-007 | Sous-total de 499.99 DH | Livraison de 35 DH |
| RM-FIN-007 | Sous-total de 500 DH | Livraison de 35 DH |
| RM-FIN-007 | Sous-total de 500.01 DH | Livraison gratuite |

### Clients

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-CLI-001 | Nom vide | Refus |
| RM-CLI-002 | Adresse électronique invalide | Refus |
| RM-CLI-003 | Adresse contenant des majuscules | Normalisation |
| RM-CLI-004 | Deux clients de même adresse normalisée | Égalité et hash identique |
| RM-CLI-005 | Client professionnel | est_pro() retourne True |
| RM-CLI-006 | Modification directe de l'identité | Refus via l'interface publique |

### Panier

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-PAN-001 | Création du panier | Client associé |
| RM-PAN-002 | Ajout répété du même produit | Une seule ligne |
| RM-PAN-003 | Ajout de quantités successives | Quantités cumulées |
| RM-PAN-004 | Dépassement du stock disponible | Refus sans modification du panier |
| RM-PAN-005 | Ajout d'un produit | Stock inchangé |
| RM-PAN-006 | Retrait supérieur à la quantité présente | Suppression de la ligne |
| RM-PAN-007 | Retrait d'un produit absent | KeyError |
| RM-PAN-008 | Modification externe d'une ligne | Refus |
| RM-PAN-009 | Panier vide | Decimal("0") |
| RM-PAN-010 | Modification du prix catalogue | Sous-total actualisé |

### Commandes

| Règle | Scénario | Résultat attendu |
|---|---|---|
| RM-CMD-001 | Commande depuis un panier vide | PanierVide |
| RM-CMD-002 | Création de plusieurs commandes | Numéros distincts |
| RM-CMD-003 | Création réussie | Stock réservé |
| RM-CMD-004 | Échec après réservation partielle | Restauration des stocks |
| RM-CMD-005 | Création réussie | Panier vidé |
| RM-CMD-005 | Création échouée | Panier conservé |
| RM-CMD-006 | Modification du panier après commande | Commande inchangée |
| RM-CMD-007 | Modification directe d'une ligne | Refus |
| RM-CMD-008 | Expédition avant paiement | TransitionInterdite |
| RM-CMD-008 | Paiement après annulation | TransitionInterdite |
| RM-CMD-008 | Annulation après paiement et avant expédition | Autorisée |
| RM-CMD-008 | Annulation après expédition | TransitionInterdite |
| RM-CMD-009 | Double annulation | Aucune double restitution |
| RM-CMD-010 | Modification directe de l'historique | Refus |
| RM-CMD-011 | Commande contenant plusieurs coopératives | Statut global cohérent |

## 6. Non-régression

Les quatre tests du TP1 doivent continuer à passer pendant toute l'évolution de SoukConnect.

Après chaque modification significative, la suite complète des tests est exécutée.

## 7. Commandes de validation

```powershell
python -m pytest -v
ruff check .
ruff format --check .
```

## 8. Critères de livraison

- Tous les tests disponibles du professeur réussissent.
- Les tests supplémentaires de robustesse réussissent.
- Aucune erreur Ruff.
- Tous les fichiers concernés sont correctement formatés.
- Chaque comportement critique est couvert par des tests.
- Les limites architecturales sont documentées.
- Les usages de l'IA sont déclarés dans IA.md.

Le support pédagogique annonce 52 tests réussis. Les tests supplémentaires de SoukConnect pourront augmenter ce nombre.

## 9. Évolutions futures

La couverture de code, SonarQube, les tests de sécurité, les tests de performance et la validation automatisée par intégration continue seront introduits progressivement selon les exigences des prochains TP.

## 10. État de validation

Cette stratégie définit les scénarios à implémenter.

Aucun scénario supplémentaire n'est considéré comme réussi avant l'exécution effective de son test automatisé.
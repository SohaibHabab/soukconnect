# SoukConnect — Stratégie de tests

> TP3 à TP6 · Validation technique · 20 décembre 2026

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

Les trois fichiers officiels TP3 sont `test_hierarchie.py` (10 cas), `test_paiement.py` (16) et `test_remise.py` (4). Les compléments historiques regroupent aussi les tests des exceptions et les fichiers de robustesse du client, du produit, du panier et de la commande.

| Fichier supplémentaire M07 | Cas collectés | Objet |
|---|---:|---|
| `test_hierarchie_robustesse.py` | 20 | Invariants physiques et catalogue mixte |
| `test_paiement_robustesse.py` | 32 | Validation et simulation des paiements |
| `test_commande_tp3_robustesse.py` | 18 | Calculs figés, erreurs et transitions |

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
| RM-FIN-007 | Net physique de 499.99 DH | Livraison de 35 DH |
| RM-FIN-007 | Net physique de 500 DH | Livraison de 35 DH |
| RM-FIN-007 | Net physique de 500.01 DH | Livraison gratuite |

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

### Extensions TP3

Les noms abrégés désignent les suites officielles et leurs compléments de robustesse.

| Règles | Scénario et résultat contrôlé | Suite |
|---|---|---|
| RM-PRD-011 à 013, RM-COOP-005 | Poids ou délai invalide refusé, aucun stock fictif, catalogue valorisé après réservation | Hiérarchie |
| RM-FIN-007 à 009 | Seuil sur le net, gratuité numérique, remise mutable appelée une fois, erreur avant réservation | Remise et commande TP3 |
| RM-CMD-001 à 011 | Panier vide refusé, lignes et prix figés, cycle et annulation contrôlés | Commande historique et robustesse |
| RM-CMD-012 et 013 | Poids et délai stables, restauration inverse après rupture sur la dernière ligne | Commande TP3 |
| RM-PAY-001 à 004 | Types, bornes, Luhn, mobile, références, refus sans opération et encaissement différé | Paiement |
| RM-PAY-005 à 007 | Seconde tentative après refus, aucun débit après annulation, reçu conservé | Paiement et commande TP3 |

### TP4 — Structures linéaires

Les 16 cas officiels de `tests/test_structures_lineaires.py` sont conservés. Les 22 cas de `tests/test_structures_lineaires_robustesse.py` les complètent sans seuil de temps. Les [mesures](../mesures/predictions_tp4.md) se reproduisent séparément.

| Contrats | Vérifications complémentaires |
|---|---|
| Pile et FileChainee | Sommet et tête sans retrait, erreurs à vide et réutilisation |
| RM-FILE-001 et 002 | File vide, admission avec encaissement différé, statut annulé refusé |
| RM-HIS-001 à 003 | Produit absent, identité réelle, échecs puis reprises, invalidation du futur, trois annulations et rétablissements avec des instances distinctes |
| RM-HIS-004 et 005 | Refus de A, B, A au troisième appel, rétablissement après refus, conservation des index après trois types d’échec, réutilisation après effacement et instances égales non hachables |
| RM-PRD-010, RM-CAT-001 et 002, RM-COOP-003 et 005 | Doublon, copie, homonymes, catalogue mixte, nettoyage des index, ordre et valorisation |
| Outils de mesure | Frontière 9 999 / 10 000, format et unicité jusqu’à 100 000 références, accès au petit catalogue |

Le [contrôle d’identité](structures_lineaires.md) a été ajouté en M05. Les sept nouveaux cas vérifient les effets sur le panier et les transferts. Trois scénarios vérifient aussi les ensembles privés après une erreur pour détecter un identifiant présent dans les deux piles.

### TP5 — Arbres et complexité

Les [34 cas officiels](../../tests/test_arbres.py) comprennent 8 cas sur les catégories, 6 sur l’arbre de prix et 20 comparaisons paramétrées avec le filtre linéaire. Une catégorie sans enfant a une hauteur de 0. Un arbre de prix vide a une hauteur de 0 et un arbre de prix limité à sa racine a une hauteur de 1.

Les [12 cas supplémentaires](../../tests/test_categories_robustesse.py) couvrent deux règles.

- Six cas vérifient le renommage, la mise à jour des chemins, le refus des doublons entre catégories voisines et les noms invalides. Deux parents distincts peuvent avoir des enfants homonymes.
- Six cas vérifient [RM-ARB-001](regles_metier.md#catégories-du-tp5). Le refus d’un SKU déjà classé préserve le stock, y compris entre deux branches ou avec un autre objet de même SKU. Chaque arbre possède son propre ensemble de SKU. La vérification coûte O(1) en moyenne et l’ensemble occupe O(p) pour p produits classés.

Deux limites guident l’utilisation. Il faut reconstruire l’index après un changement de prix. Les parcours récursifs des catégories dépendent de la limite de récursion de Python.

Les [temps de recherche](../mesures/rapport_tp5.md) sont relevés séparément de Pytest. Pour une requête qui renvoie k produits, le parcours de l’arbre coûte O(h + k), où h est sa hauteur. La liste déjà triée avec `bisect` coûte O(log n + k), copie comprise. Le filtre parcourt n produits puis trie les k résultats, soit O(n + k log k) au pire.

### TP6 Tests et qualité

| Fichier | Cas | Comportement vérifié |
|---|---:|---|
| [Panier](../../tests/test_panier.py) | 10 historiques | Les scénarios utilisent les [fixtures partagées](../../tests/conftest.py) et conservent leurs préconditions de stock. |
| [Doublures](../../tests/test_doublures.py) | 6 nouveaux | Parcours complet, débit unique du bon montant, refus sans encaissement et trois positions par rapport au plafond. |
| [Kata](../../tests/test_code_promo.py) | 14 nouveaux | Calcul de la remise, arrondi, normalisation, refus, expiration, minimum et intégration à la commande. |
| [Robustesse](../../tests/test_code_promo_robustesse.py) | 17 nouveaux | Bornes, immuabilité, types, montants invalides et préservation du panier et du stock lors d’un refus. |

Les huit fixtures fournissent les objets de départ. Pour les paiements, la passerelle simulée exécute un scénario complet en mémoire (fake). Le mock vérifie un appel unique à `debiter` pour 519,80 DH. Le stub impose un refus et le test vérifie que la commande reste en attente sans reçu. Ces vérifications ont renforcé les assertions sans faire varier la couverture initiale de 97,38 % sous Windows.

Le kata a suivi neuf tours assistés, consignés dans le [journal IA](../../IA.md). Le test du dernier jour de validité passait déjà lors de son ajout. À 10 % sur 149,95 DH, `CodePromo.remise` renvoie 15,00 DH après arrondi. La politique `RemiseCodePromo.appliquer` déduit cette somme et renvoie 134,95 DH. La date est passée explicitement pour que le test reste reproductible.

La vérification des numéros construit deux commandes distinctes. Un essai temporaire avec un numéro répété a provoqué l’échec attendu avant et après la reformulation de l’assertion signalée par `python:S5863`.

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

Le support TP2 annonçait 52 tests. Les résultats ci-dessous incluent les compléments du projet.

## 9. Couverture et intégration continue

Le [workflow](../../.github/workflows/ci.yml) exécute Ruff et Pytest pour les pull requests et les push sur `main`. Le [seuil de 80 %](../../pyproject.toml) s’applique à la couverture combinée des lignes et des branches du paquet `soukconnect`. Avec Python 3.13.15 sous Windows, la suite couvre 1 003 instructions sur 1 024 et 208 branches sur 218, soit 1 211 éléments sur 1 242 (97,50 %). Un chemin exécuté peut encore manquer d’assertions métier.

Pour la PR interne #7, le job Python 3.15 a transmis `coverage.xml` à SonarQube Cloud. Le journal du [premier run](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610) confirme sa lecture par le capteur Cobertura. Le [Quality Gate](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) évalue le nouveau code de la PR. Les résultats de la branche principale se vérifient séparément.

Les trois modules corrigés ont été réanalysés dans VS Code. Une constante partage le message de file vide entre trois exceptions. Les expressions régulières de carte, de mobile et de SKU utilisent `\d` avec `re.ASCII` pour limiter les chiffres à 0–9. Les quatre diagnostics initiaux ont disparu lors de cette réanalyse.

### Suivi de Pillow

Le 20 décembre 2026, [SonarQube Cloud](https://sonarcloud.io/dependency-risks/53a019f4-2909-4245-b726-0e009e0e2959?id=SohaibHabab_soukconnect&pullRequest=7) a signalé un risque faible, `CVE-2026-137940`, pour Pillow 13.0.0, installé indirectement par Matplotlib 3.11.2. Le [benchmark TP5](../../mesures/bench_tp5.py) utilise Matplotlib pour écrire une courbe PNG. Sonar n’a pas déterminé si le code affecté est accessible depuis le projet. L’alerte reste ouverte. À la disponibilité d’une version corrigée compatible, vérifier la version résolue, rejouer les tests et contrôler la nouvelle analyse.

## 10. État de validation

| Étape | Réussites | Échecs |
|---|---:|---:|
| TP2 livré | 156 | 0 |
| M03-B | 161 | 5 |
| M04 | 171 | 11 |
| M05 | 174 | 12 |
| M06 | 186 | 0 |
| TP3, M07 | 256 | 0 |
| TP4, M01 à M03 | 272 | 0 |
| TP4, M04 | 287 | 0 |
| TP4, M05 | 294 | 0 |
| TP5, M03 | 328 | 0 |
| TP5, M04 à M07 | 334 | 0 |
| TP5, M07-B | 340 | 0 |
| TP6, fixtures et panier | 340 | 0 |
| TP6, doublures | 346 | 0 |
| TP6, kata officiel | 360 | 0 |
| TP6, robustesse et CI de la PR #7 | 377 | 0 |

La répartition pédagogique fournie attribue 82 cas au support (52 TP2 et 30 TP3) et 104 aux compléments historiques. Git permet d’identifier 41 cas dans les trois fichiers ajoutés par `6334bcd` (19 produit, 10 panier, 12 commande). L’attribution des 11 autres cas TP2 ne peut pas être établie par ce seul commit.

Au TP3, Pytest confirme indépendamment 186 cas antérieurs et 70 nouveaux. Les 256 cas collectés réussissent sous Windows avec Python 3.13.15. Ruff confirme le format des 38 fichiers examinés, dont 29 fichiers Python. Aucun service externe n’est nécessaire.


Au TP4, la validation M04 du 18 décembre 2026 confirme les 272 cas antérieurs et les 15 nouveaux cas, soit 287 réussites sur 287. Ruff ne signale aucune erreur et 49 fichiers sont conformes au format. La démonstration conserve le total de 423,80 DH.


Au TP4, M05 ajoute sept cas aux 287 précédents. Les 294 tests réussissent, dont 16 cas officiels TP4 et 22 cas de robustesse TP4.

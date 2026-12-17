# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-09-15 | TP1 | Assistant de l'établissement | « Explique la différence entre git add et git commit » | L'explication des zones | Rien : confirmée par le chapitre 2 de Pro Git | Lecture de la doc |

| 2026-12-17 | TP2 | ChatGPT Architecte | Concevoir un modèle UML modulaire et robuste | Séparation en trois domaines, diagramme UML | Contrats renforcés après audit | Support TP2 et rendu Mermaid |
| 2026-12-17 | TP2 | ChatGPT Auditeur | Auditer les cardinalités, SOLID et invariants métier | Encapsulation, réservation atomique, validation des montants | Annulation après paiement conservée et vidage du panier maintenu pour respecter le TP2 | Comparaison avec les consignes du professeur ; tests à venir |
| 2026-12-17 | TP2 | ChatGPT | Formaliser les décisions architecturales sous forme d'ADR | Structure des ADR et comparaison des alternatives | À compléter après analyse personnelle | Support TP2 et rapport d'audit UML |
| 2026-12-17 | TP2 | ChatGPT | Concevoir une stratégie de tests et une matrice de traçabilité | Scénarios de validation et cas limites | À compléter après relecture personnelle | Tests pytest à implémenter et à exécuter |

Ajout d'une dérogation locale N818 pour conserver le nom ErreurSoukConnect imposé par le support du TP2.

| 2026-12-17 | TP2 | ChatGPT | Adapter la classe Cooperative du support et proposer des tests unitaires | Structure, encapsulation et tests | Ajout de __str__ et de tests indépendants | pytest et Ruff à vérifier |
| 2026-12-17 | TP2 | ChatGPT | Adapter le code Produit du support et proposer des tests de robustesse | Contrats publics, gestion du stock et validation | Validation des Decimal finis, contrôle après arrondi, fullmatch et affichage en DH | pytest et Ruff à vérifier |
| 2026-12-17 | TP2 | ChatGPT | Proposer une implémentation de référence de Client et des tests de robustesse | À préciser après relecture | À préciser après adaptation personnelle | pytest et Ruff à vérifier |
| 2026-12-17 | TP2 | ChatGPT | Proposer une implementation de Panier et des tests de robustesse | A preciser apres relecture | Immuabilite des lignes et validation avant modification | pytest et Ruff a verifier |
| 2026-12-17 | TP2 | ChatGPT | Adapter la classe Commande et proposer des tests transactionnels | Architecture, cycle de vie et code adapté du support | Reservation centralisee, frais figes et validation des lignes | pytest et Ruff a verifier |
| 2026-12-17 | TP2 | ChatGPT | Personnaliser le scenario de demonstration fourni dans le TP2 | Adaptation du script et tests supplementaires | Conservation du scenario officiel et ajout des indicateurs transactionnels | pytest et Ruff a verifier |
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

## Audit d'une modélisation générée par l'IA — TP2

**Date :** 17 décembre 2026  
**Outil :** ChatGPT  
**Classification :** Zone orange  
**Objectif :** Analyser les qualités et les défauts d'une proposition de modélisation orientée objet.

### Prompt utilisé

> Modélise les produits et les paiements de SoukConnect en Python orienté objet.

### Proposition obtenue

L'assistant a proposé six classes :

- Produit
- Paiement (classe abstraite)
- PaiementCarte
- PaiementVirement
- PaiementLivraison
- ServicePaiement

La proposition utilise l'encapsulation, l'héritage, l'abstraction et le polymorphisme.

### Vérification des défauts demandés dans le TP2

| Défaut recherché | Observation |
|---|---|
| Héritage excessif | Non détecté : la hiérarchie reste simple. |
| Getters et setters systématiques | Non détectés dans les extraits disponibles. |
| Classe gestionnaire fourre-tout | Non détectée. |
| isinstance utilisé à la place du polymorphisme | Non détecté dans le service de paiement. |
| Noms de classes ou de variables vagues | Non détectés dans les éléments visibles. |
| Prix représentés par des float | Non détecté : Decimal est utilisé. |

### Défauts et limites identifiés

1. Absence de protection contre les doubles paiements.
2. Absence de coordination transactionnelle entre la réservation du stock et le résultat du paiement.
3. Résultat du paiement représenté par une chaîne de caractères.
4. Absence de relation explicite entre le paiement et une commande identifiable.
5. Validation insuffisante du format de la référence produit par rapport aux exigences SKU du TP2.
6. ServicePaiement dont la responsabilité reste limitée à la délégation d'un appel.

### Alternatives retenues pour SoukConnect

Pour le TP2, les décisions suivantes sont privilégiées :

- Conserver une architecture simple et adaptée au périmètre demandé.
- Utiliser des exceptions métier explicites.
- Protéger le stock et les quantités par des invariants.
- Restaurer les réservations partielles en cas d'échec.
- Figer les prix et les frais de livraison lors de la commande.
- Contrôler le cycle de vie par une table de transitions.
- Conserver un historique des changements de statut.
- Reporter l'intégration des moyens de paiement réels.

### Éléments intéressants pour les évolutions futures

La classe abstraite Paiement et ses spécialisations constituent une piste intéressante pour introduire plusieurs moyens de paiement sans multiplier les conditions.

Cette évolution n'est pas intégrée au TP2 afin de respecter son périmètre fonctionnel.

### Décision

La proposition générée est conservée comme support d'analyse architecturale et non comme implémentation du système de paiement.

Les améliorations pertinentes sont identifiées, mais aucune nouvelle classe de paiement n'est introduite dans le TP2.

### Vérification et limites

- La proposition générée n'a pas été exécutée.
- L'export contient des extraits Python incomplets.
- L'assistant ayant généré la proposition disposait déjà d'un contexte relatif à SoukConnect.
- ChatGPT a également assisté l'analyse de cette proposition.
- La suite actuelle de SoukConnect contient 115 tests réussis, sans erreur Ruff.
- Cette validation ne constitue pas une preuve de conformité à l'ensemble des tests officiels non récupérés.

### Conclusion

Une proposition générée par une IA peut illustrer correctement les principes de la programmation orientée objet tout en présentant des insuffisances métier.

L'analyse critique, la vérification des invariants et les tests automatisés restent indispensables avant toute intégration.

## 2026-12-17 — TP3, étape 2 — Codex

**Mission** — Assistance au refactoring fourni par le support TP3.

- Conservation de la hiérarchie locale avec Produit abstrait et ProduitEnStock concret. Ajout du saut de ligne final dans produit.py.
- Migration de 25 constructions dans la démonstration et six fichiers de tests. Les fabriques de produits stockés indiquent le type concret. Panier et Commande conservent le contrat Produit. Aucune assertion modifiée.
- Cooperative.valeur_stock() additionne les résultats de chaque article à partir de Decimal("0"). Délégation vérifiée séparément en mémoire.
- Avant migration, 41 tests réussis, 62 échecs et 53 erreurs. Après migration, 156 tests réussis sur 156. Ruff ne signale aucune erreur et valide le format des 29 fichiers. Démonstration réussie avec un total de 423,80 DH.
- Relecture humaine à effectuer sur le diff, les annotations et la conformité au support avant validation.

## 2026-12-17 — TP3, M03 — Codex

- Historique rappelé par l’étudiant : validation des 52 tests officiels TP2 lors du commit 6334bcd et assistance initiale de ChatGPT pour adapter produit.py en M02.
- Codex a préparé les squelettes de ProduitSurMesure et ProduitNumerique avec les signatures, les appels à super() et les TODO. Les opérations de disponibilité, de réservation, de libération et de valorisation restent héritées.
- Intégration des 10 cas officiels TP3 dans tests/test_hierarchie.py. Seule la mise en forme a changé, équivalence syntaxique vérifiée.
- Vérifications : 156 anciens tests réussis. Suite complète : 166 cas, 159 réussites et 7 échecs (2 liés aux TODO et 5 aux fonctionnalités de Commande prévues en M06). Ruff check sans erreur et 30 fichiers conformes au format.
- Travail personnel restant : valider et mémoriser le délai et le poids du sur-mesure, compléter les propriétés de poids et les délais des deux classes, relire les contrats et les tests de substitution, puis relancer la suite.

## 2026-12-17 — TP3, M03-B — Implémentation de la hiérarchie Produit

- Selon l’étudiant, le professeur a exceptionnellement autorisé l’utilisation intégrale de l’IA, exercices « À vous » compris, compte tenu du délai de livraison.
- D’après l’étudiant, ChatGPT a aidé à analyser le support, à choisir les solutions techniques et à préparer le prompt. Codex a écrit le code des six TODO et effectué les vérifications.
- ProduitSurMesure valide et conserve un délai entier positif hors booléens et un poids Decimal fini strictement positif. Son poids est en lecture seule et son délai inclut l’expédition. ProduitNumerique a un poids Decimal nul et un délai nul. Les deux classes héritent des opérations sans stock.
- Contrôles en mémoire réussis sur six délais et huit poids invalides, les délais et poids valides, la lecture seule, les quantités, la disponibilité, la réservation et la libération sans mutation, le panier mixte et la valorisation des trois types dans une coopérative.
- Pytest : 156 anciens tests réussis. Sur 166 tests, passage de 159 réussites et 7 échecs à 161 réussites et 5 échecs. Ruff ne signale aucune erreur et confirme le format des 30 fichiers.
- M06 : la méthode de délai de Commande manque pour les trois cas de substitution et le délai maximal. Une commande numérique de 150 DH supporte encore 35 DH de frais. Aucun test masqué.
- Codex prépare le diff des trois fichiers pour audit indépendant. La compréhension, la relecture et la validation finale restent à la charge de l’étudiant avant commit.

## 2026-12-17 — TP3, M04 — Moyens de paiement

- L’étudiant rapporte une autorisation exceptionnelle du professeur pour l’assistance intégrale par IA. Selon lui, ChatGPT a audité le diff M03 avant clôture. Codex a vérifié puis commité M03 (7742b83) et écrit l’intégralité de M04.
- Codex a ajouté PaiementRefuse, les reçus immuables, le contrat abstrait, la passerelle injectable et les simulations carte, virement, livraison et mobile. Montants Decimal finis strictement positifs, Luhn ASCII, téléphone marocain et plafonds contrôlés.
- Les 16 cas officiels intégrés donnent 10 réussites autonomes et 6 échecs sur la signature de Commande.payer. Bilan M04 de 171 réussites sur 182. Les 5 échecs antérieurs de livraison et les 6 échecs de paiement restent à traiter en M06, avec la gestion des reçus.
- Contrôles en mémoire réussis sur les montants, les plafonds, les refus sans opération, les références, le reçu figé, la passerelle alternative, le masquage et les téléphones. Jetons fictifs à quatre chiffres et compteurs en mémoire uniquement, sans service bancaire ni garantie de sécurité réelle.

## 2026-12-17 — TP3, M05 — Politiques de remise

- Même autorisation exceptionnelle rapportée par l’étudiant. ChatGPT a participé à la revue préalable de M03 selon l’étudiant. Codex a implémenté le protocole et les trois stratégies, intégré les quatre cas officiels et contrôlé les résultats.
- Aucun choix automatique de remise. Vérifications en mémoire réussies pour les taux de 0 %, 10 % et 15 %, le zéro, les Decimal, l’arrondi HALF_UP, la conservation du montant initial et une stratégie indépendante sans héritage.
- Les trois tests autonomes passent. Commande.depuis_panier ne reçoit pas encore remise. Bilan de 174 réussites sur 186, avec 12 échecs d’intégration M06 (5 livraison, 6 paiement, 1 remise). Ruff sans erreur, 34 fichiers conformes. Codex a vérifié l’équivalence syntaxique des tests M04 et M05 avec le support et prépare le diff pour audit avant commit.

## 2026-12-17 — TP3, M06 — Commande polymorphe

- L’étudiant rapporte l’autorisation exceptionnelle d’une assistance intégrale par IA et l’audit indépendant de ChatGPT sur M04-M05, reconstruit depuis l’archive M02 et les diffs. Codex a confirmé les 174 réussites et 12 échecs d’intégration, vérifié le diff et créé le commit commun 247c7d6.
- Codex a adapté Commande, migré les six appels historiques des tests et celui de la démonstration vers PaiementLivraison, sans modifier les assertions. La démonstration TP3 affiche le poids, le délai, le reçu et le montant restant à encaisser.
- En complément du support, le constructeur valide avant réservation le net Decimal fini au centime, strictement positif et au plus égal au brut. Il fige le net après une seule application de la remise, les poids cumulés, le délai maximal et les frais sur le net. Les prix unitaires restent figés. Réservation atomique unique dans le constructeur, restauration inverse sur échec et vidage du panier après succès uniquement.
- La transition est contrôlée avant tout débit pour empêcher un second paiement séquentiel. Un refus laisse la commande et ses réservations intactes. PAYEE signifie que le moyen a accepté la demande, avec encaissement éventuellement différé. L’annulation conserve le reçu sans remboursement. Simulation locale sans garantie de concurrence ni d’idempotence distribuée.
- Vérifications en mémoire réussies sur les seuils, le panier mixte, les données historiques, les stratégies personnalisées et invalides, le refus suivi d’une nouvelle tentative, les doubles opérations et la restauration inverse. Pytest : 186 réussites sur 186. Ruff sans erreur, 34 fichiers conformes. Démonstration exécutée avec 423,80 DH à encaisser. Codex prépare le diff pour audit indépendant.
- Compréhension, relecture et validation finale à la charge de l’étudiant avant commit M06.

## 2026-12-18 — TP3, M07 — Robustesse, documentation et audit

- L’étudiant rapporte l’autorisation exceptionnelle d’utiliser intégralement ChatGPT et Codex. Selon son compte rendu, ChatGPT a reconstruit M06 sous Linux depuis M02 et les trois diffs, avec normalisation temporaire des fins de ligne. Les 186 cas ont réussi en 0,41 s, la démonstration a fonctionné et les arbres syntaxiques des trois fichiers officiels TP3 correspondaient au support du professeur. Ruff était indisponible dans cet environnement.
- Codex a comparé le diff M06 à l’export, relancé les contrôles Windows et clôturé M06 par le commit 218c11e. Il a réutilisé la validation des montants pour refuser dès la construction les plafonds bancaires de type incorrect, non finis ou non positifs.
- Codex a ajouté 70 cas permanents (20 hiérarchie, 32 paiement, 18 commande), rédigé les diagrammes et les ADR-011 à 015, actualisé les règles, le cycle, la matrice et les guides, puis préparé les exports pour audit.
- Windows, Python 3.13.15 : 186 anciens cas vérifiés séparément et 256 réussites sur 256 au total. Ruff sans erreur, 38 fichiers conformes. Démonstration réussie avec 423,80 DH restant à encaisser. La répartition pédagogique 82 officiels et 104 compléments historiques est rapportée par l’étudiant. Le seul commit 6334bcd ne permet pas d’attribuer les 52 cas TP2 annoncés.
- Limites : diagrammes relus en source sans rendu Mermaid local, simulation en mémoire sans remboursement ni garantie de concurrence. L’étudiant reste responsable de la relecture, de la compréhension et de la validation avant livraison.

## 2026-12-18 — TP3, M08 — Préparation de la livraison

- L’étudiant rapporte une autorisation exceptionnelle d’utilisation intégrale de l’IA. Selon son compte rendu, ChatGPT a reconstruit M07 sous Linux depuis M02 et quatre diffs après normalisation des fins de ligne. Les 256 tests ont réussi en 0,47 s et la démonstration a donné 423,80 DH. La comparaison AST des trois suites officielles TP3 avec le support a réussi. Ruff était indisponible dans cet environnement.
- Codex a comparé le diff local à l’export M07, vérifié les références distantes et les tags, contrôlé la présence des six diagrammes et des quinze ADR et actualisé la documentation de livraison. GitHub CLI était indisponible lors du contrôle préalable.
- Les paiements sont simulés en mémoire, sans remboursement réel ni garantie de concurrence ou d’idempotence distribuée. Le rendu graphique Mermaid reste à vérifier sur GitHub.
- La revue technique assistée par IA ne constitue pas une approbation GitHub par un binôme. Le projet est individuel. L’étudiant doit relire les changements, confirmer les modalités de relecture applicables et autoriser la fusion avant livraison.
- Codex a confirmé sous Windows 256 cas collectés et réussis, Ruff sans erreur, 38 fichiers conformes et une démonstration à 423,80 DH. Le diff a été contrôlé avant publication et les suites officielles TP3 sont inchangées.

## 2026-12-18 — TP4, M01 — Initialisation

- Selon l’étudiant, le professeur autorise exceptionnellement l’assistance intégrale au développement. Pour les prédictions, l’étudiant rapporte que le professeur autorise l’aide de l’IA lorsqu’il ne connaît pas une réponse.
- Codex a vérifié la base TP3 (256 tests réussis, Ruff conforme), créé la branche dédiée et lu les 19 blocs du support local extrait par ChatGPT du site du professeur.
- Codex a copié le modèle de l’étape 2 à l’identique dans docs/mesures/predictions_tp4.md, sans proposer ni remplir les réponses. ChatGPT a ensuite aidé l’étudiant à compléter les prédictions.

## 2026-12-18 — TP4, M02 et M03 — Structures linéaires et catalogue

- L’étudiant rapporte l’autorisation exceptionnelle de l’assistance intégrale au développement, y compris les exercices « À vous ». L’étudiant a enregistré les prédictions complétées avec l’aide de ChatGPT avant la reprise. Codex en a préservé toutes les valeurs.
- À partir des 19 blocs du support du professeur extraits par ChatGPT, Codex a repris Pile et FileChainee et complété les cinq méthodes de FileCommandes avec deque. L’admission vérifie PAYEE, y compris en cas d’encaissement différé. Deux dérogations locales Ruff N818 conservent les noms PileVide et FileVide du support.
- Codex a intégré les actions du panier par son interface publique. Le retrait mémorise l’objet réel et sa quantité. L’historique ne déplace une action qu’après réussite et conserve la possibilité de rétablir après un échec. Une action personnalisée reste responsable de ses mutations partielles. Des changements extérieurs du panier ou du stock peuvent empêcher une opération inverse.
- Codex a intégré le catalogue par SKU, nettoyé les entrées secondaires vides au retrait et ajouté un ensemble privé de SKU à Cooperative sans changer l’ordre de publication. Les coopératives homonymes partagent les résultats de recherche par nom.
- Le bloc officiel de 161 lignes a été extrait et son arbre syntaxique comparé au fichier de tests. Les 256 cas historiques et les 16 cas TP4 réussissent, soit 272 sur 272. Ruff ne signale aucune erreur et confirme le format de 44 fichiers. La démonstration conserve le total de 423,80 DH.
- Des contrôles en mémoire ont vérifié les files vides et réutilisées, les erreurs d’historique suivies de nouvelles tentatives, la restauration du bon objet pour un même SKU et les deux index du catalogue mixte. Le diff est préparé pour audit avant commit. Aucune mesure de performance réalisée.

## 2026-12-18 — TP4, M04 — Mesures, robustesse et documentation

- Selon l’étudiant, le professeur autorise l’aide de l’IA lorsqu’une réponse est inconnue. ChatGPT a contribué aux prédictions. Avant la clôture M01-M03, Codex a corrigé la traçabilité et ajouté une note au modèle rempli, sans modifier les valeurs prédites.
- L’audit indépendant de ChatGPT rapporté par l’étudiant a reconstruit M03 sous Linux (Python 3.13.5) depuis l’archive TP3 et les diffs. La modification de ce journal était exclue de cette copie temporaire en raison de l’évolution documentaire M08 du TP3. Empreinte du diff et comparaison AST des tests officiels TP4 conformes, 272 tests réussis en 0,50 s et démonstration opérationnelle. Ruff était indisponible sous Linux.
- Codex a vérifié le diff audité, exécuté les contrôles locaux et clôturé M01-M03 par le commit c93c89c. Les deux scripts de l’étape 8 ont été repris à l’identique et exécutés sous Windows avec Python 3.13.15. La sortie et les rapports figurent dans docs/mesures/predictions_tp4.md. Pour 100 000 éléments, les médianes en ms sont 7,02438 (recherche linéaire), 0,00017 (index), 1 098,06140 (création et vidage de la liste) et 5,90270 (création et vidage de la deque).
- Codex a rédigé la documentation des structures, les ADR-016 à 018 et 15 tests de robustesse sans seuil de durée. Les 272 cas antérieurs et les 15 nouveaux réussissent. Ruff sans erreur, 49 fichiers conformes et démonstration à 423,80 DH.
- La réutilisation d’une même action mutable peut écraser sa valeur antérieure. Codex a reproduit ce défaut et documenté une correction proposée sans changer le contrat. Les modifications externes, les homonymes et le contrôle de statut limité à l’admission restent à prendre en compte. Les mesures dépendent de l’environnement. Relecture humaine et audit du diff et de l’archive avant tout commit M04.

## 2026-12-18 — TP4, M05 — Identité des actions et publication de la branche

- D’après le compte rendu de l’étudiant, ChatGPT a audité M04 sous Linux avec Python 3.13.5 (287 réussites en 0,78 s). Intégrité du ZIP et empreintes conformes, diff cohérent avec l’archive après normalisation temporaire CRLF/LF, tests officiels et scripts identiques au support. La démonstration et les mesures ont fonctionné. ChatGPT a reproduit le défaut A, B, A. Ruff était indisponible sous Linux.
- Codex a vérifié l’export M04 et ajouté sept cas de non-régression. Six reproduisaient le défaut avant correction et un confirmait la réutilisation permise après effacement. Dans Historique, deux ensembles de id(action) empêchent une seconde inscription avant mutation et suivent les transferts réussis. Les tests vérifient aussi la conservation des index en cas d’échec et les actions non hachables.
- Codex a actualisé la documentation en conservant les prédictions assistées par ChatGPT et les mesures Windows initiales. Validation Windows : 287 cas antérieurs et 7 nouveaux, soit 294 réussites. Ruff sans erreur, 49 fichiers conformes et démonstration à 423,80 DH.
- La protection est propre à chaque historique. Elle ne couvre ni la modification externe des actions ni leur partage entre historiques. L’audit distant et la création de la demande de fusion restent à effectuer après publication de la branche.

## 2026-12-19 — TP5, M01 à M03 — Catégories et index des prix

- L’étudiant rapporte que le professeur autorise l’assistance de l’IA au développement, y compris pour les exercices « À vous ». Le fichier Support-TP5-blocs-originaux.md était absent de Téléchargements. Codex a extrait et lu les 18 blocs TP5 directement dans saved_resource.html de l’archive locale du cours M114. Cette extraction reproduit aussi les 19 blocs du support TP4.
- Codex a vérifié la base TP4 d254c75 (294 tests réussis), créé la branche feature/tp5-arbres et ajouté uniquement matplotlib>=3.9 aux dépendances directes. Matplotlib 3.11.2 a été installé dans .venv et pip check n’a signalé aucun conflit.
- Codex a complété Categorie (blocs 4 à 6) avec contrôle des doublons après normalisation, parcours récursifs, parcours en largeur avec deque, valorisation polymorphe et calcul des effectifs en un passage pour l’affichage. Les parcours récursifs restent soumis à la limite de récursion de Python pour une hiérarchie exceptionnellement profonde.
- Codex a complété ArbrePrix (blocs 9, 11 et 12) sans équilibrage automatique. L’insertion, la recherche infixe avec élagage, les extrêmes et la hauteur sont itératifs. Un changement de prix laisse l’ancienne clé dans l’index. Codex a reproduit ce décalage et vérifié que reconstruire l’arbre depuis les produits du catalogue rétablit la cohérence sans changer les contrats TP3.
- Codex a repris les 139 lignes du bloc 7 et vérifié l’équivalence des arbres syntaxiques après formatage. Sous Windows avec Python 3.13.15, les 328 cas collectés ont réussi, dont les 34 nouveaux et leurs 20 comparaisons paramétrées. Ruff sans erreur, 53 fichiers conformes et démonstration à 423,80 DH.
- Les contrôles temporaires ont couvert les catégories vides, les doublons, les liens et parcours, l’affichage du bloc 3, les trois familles de produits, les prix identiques, les bornes inclusives, l’identité des objets et les arbres de 4 000 niveaux dans les deux sens.
- Codex a préparé le rapport du bloc 14 en adaptant uniquement l’identité, la date et la machine. Aucune prédiction proposée ou remplie et aucun benchmark lancé. L’étudiant doit relire le diff avant tout commit et enregistrer ses prédictions avant les mesures. Toute aide aux réponses devra être signalée dans ce journal et dans le rapport.

## 2026-12-19 — TP5, M04 — Renommage des catégories

- La mission rapporte un audit de M03 par ChatGPT sous Linux. Codex a vérifié sous Windows que le diff local correspondait à l’empreinte auditée. Les résultats ci-dessous proviennent des exécutions Windows.
- Le correctif proposé en annexe protège l’unicité des noms sous un même parent. Codex a reproduit le défaut de M03 en renommant « Décoration » en « Terroir » alors que « Terroir » existait déjà sous « Catalogue ». Les deux enfants portaient alors le même nom et la recherche par nom ne distinguait plus le second.
- Codex a vérifié l’empreinte du correctif et son application avec git apply --check. Avec les seuls tests de l’annexe, cinq cas échouaient et un réussissait. Codex a ensuite appliqué le code fourni sans adaptation. La propriété nom normalise et vérifie la valeur avant affectation, en ignorant la catégorie elle-même. Un refus préserve le nom et les liens existants. Deux parents distincts peuvent avoir des enfants homonymes.
- Sous Windows avec Python 3.13.15, les six cas de renommage et les 34 cas officiels inchangés ont réussi. La suite complète compte 334 réussites sur 334. Ruff sans erreur, 54 fichiers conformes et démonstration à 423,80 DH. Aucun changement de l’ABR. Aucune prédiction proposée ni mesure lancée par Codex.

## 2026-12-19 — TP5, M05 — Mesures et interprétation

- L’étudiant indique que ChatGPT a effectué une relecture de cohérence des prédictions après leur rédaction. Codex a relu les quatre lignes enregistrées avant les mesures et conservé toute la section 1 à l’octet près, y compris les valeurs qui s’écartent des mesures.
- À la demande de l’étudiant, Codex a extrait le bloc 15 des 18 blocs de la section v-tp5 dans saved_resource.html de l’archive locale du professeur. Les empreintes SHA-256 du script (164 lignes) et du bloc 7 (139 lignes) correspondent à celles de la mission M05 après normalisation LF. Aucune adaptation du protocole.
- Codex a lancé une seule fois `python -m mesures.bench_tp5` sans option sous Windows avec Python 3.13.15 de .venv. Il a contrôlé les colonnes, les trois tailles, les hauteurs, les temps par requête et la courbe. Voici la sortie intégrale de cette exécution.

```text
        n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.1924 |    0.0049 |    0.0010
    10000 |   30 |     1.5909 |    0.0054 |    0.0015
   100000 |   39 |    17.7903 |    0.0047 |    0.0017

Arbre dégénéré (prix insérés dans l'ordre croissant) :
  n =  1000 : hauteur  1000, construction en     88.2 ms
  n =  2000 : hauteur  2000, construction en    335.4 ms
  n =  4000 : hauteur  4000, construction en   2329.7 ms
Courbe enregistrée : docs\mesures\courbe_tp5.png
```

- Codex a rédigé les sections 2 et 3. Les rapports de recherche calculés à partir du CSV avant arrondi d’affichage sont de 92,46 pour le filtre, 0,95 pour l’arbre et 1,69 pour bisect. Les deux rapports de construction sur prix croissants, calcul de hauteur inclus, sont de 3,80 et 6,95 d’après le terminal. Aucune division impossible. Une exécution ne permet pas d’attribuer le dernier écart à une cause certaine. L’écran de 100 à 300 DH reste à tester séparément.
- Codex a contrôlé un rendu Markdown local au format A4 avec sa courbe. La commande d’ouverture du rapport dans VS Code a réussi, mais l’erreur Windows 1920 a empêché le contrôle direct de son aperçu. Les 334 tests ont réussi, Ruff ne signale aucune erreur, 55 fichiers sont conformes et la démonstration affiche 423,80 DH. L’interprétation et les exports restent à relire avant toute validation humaine.

## 2026-12-19 — TP5, revue indépendante de M05

- ChatGPT a vérifié les empreintes du diff et du ZIP, les dix fichiers après normalisation des fins de ligne et les blocs officiels 7 et 15. Sur une copie du TP4 d254c75 sous Linux, les 334 tests passent avec Python 3.12.16 et 3.13.5. Ruff valide 55 fichiers. Le tracé produit avec le CSV et Matplotlib 3.11.2 donne les mêmes pixels que le PNG transmis.
- ChatGPT a proposé une mise à jour documentaire et une précision de l’interprétation. Les chronométrages Windows et les quatre prédictions sont conservés. Les données ont été régénérées séparément sous Linux sans chronométrage, avec Random(n), les produits puis les 20 fourchettes du script officiel. Les trois méthodes ont renvoyé les mêmes objets dans le même ordre pour les 60 requêtes et les trois requêtes de 100 à 300 DH.
- Pour n égal à 1 000, 10 000 et 100 000, le comptage des deux comparaisons aux bornes dans ArbrePrix.rechercher_intervalle donne 688, 721 et 682 évaluations sur 20 requêtes, soit 34,4, 36,05 et 34,1 par requête. Les fourchettes ont renvoyé en moyenne 9,95, 9,65 et 10,3 produits. La plage de 100 à 300 DH en a renvoyé 223, 2 192 et 22 596. Ces comptages décrivent les données simulées. Ils ne mesurent ni le temps de cette plage ni le coût du cache.

## 2026-12-19 — TP5, M06 — Vérifications de Codex sous Windows

- Après contrôle des exports M05, Codex a reproduit sous Windows avec Python 3.13.15 les comptages de l’audit Linux de ChatGPT. Les trois méthodes renvoient les mêmes objets dans le même ordre pour les 63 requêtes. Ces vérifications sans chronométrage ne déterminent ni le temps de la plage de 100 à 300 DH ni l’effet du cache.
- Codex a vérifié puis appliqué l’annexe B aux cinq documents. L’analyse distingue la hauteur de l’arbre des comparaisons par requête. Les prédictions, les mesures Windows, le CSV, la courbe, le script et les tests officiels restent inchangés. Les 30 références relatives et le rendu local A4 du rapport ont été vérifiés.
- Les 334 tests passent, dont les 34 cas officiels TP5. Ruff valide 55 fichiers sans erreur, la démonstration affiche 423,80 DH et `git diff --check` est conforme. Le TP5 attend sa revue avant commit.

## 2026-12-19 — TP5, M07-B — Éviter de compter deux fois le même stock

- Après la publication de la PR #6, ChatGPT a relu le code et le rapport de mesures. Pour 10 flacons à 149,90 DH, ajouter deux fois la même référence faisait passer la valeur du stock de 1 499,00 à 2 998,00 DH. La demande était de sécuriser cet ajout et de fournir à Codex un correctif vérifié.
- Le projet retient un classement unique par SKU dans chaque arbre. Cette règle complète les tests officiels du TP5. Un ensemble de SKU partagé par les catégories d’une même racine permet de refuser un doublon avant modification. Un contrôle limité à la catégorie laisserait passer un doublon entre branches. Deux arbres indépendants peuvent réutiliser le même SKU.
- ChatGPT a préparé le correctif et six tests supplémentaires sur une copie de `9cce361` sous Linux. Avant correction, cinq nouveaux cas échouaient et un réussissait. Après correction, les 340 cas passent avec Python 3.12 et 3.13, dont les 34 cas officiels TP5. Ruff valide 55 fichiers et la démonstration affiche 423,80 DH. Le benchmark n’a pas été relancé.
- La mission transmise à Codex demande d’appliquer ce correctif sans le réécrire et de contrôler les six fichiers sous Windows avant publication. Les résultats ci-dessus proviennent de la vérification Linux.

## 2026-12-20 — TP6, M01 à M03 — Couverture, fixtures et doublures

- D’après la mission fournie, ChatGPT a lu le support, préparé les patches A et B et effectué le contrôle indépendant sous Linux avec Python 3.13.5. Il rapporte 340 puis 346 réussites et 97,38 % de couverture combinée dans les deux cas.
- Sous Windows avec Python 3.13.15, Codex a vérifié la base TP5 be19014 et les empreintes des deux patches et des blocs 4 et 5 du professeur extraits de l’archive locale. Il a appliqué le patch A, installé les dépendances dans .venv et vérifié avec tomllib le seuil de 80 %, la mesure des branches et les lignes manquantes dans soukconnect. Avant refactorisation, les 340 tests ont réussi avec 97,38 % de couverture. Le premier rapport HTML a été conservé hors dépôt.
- Codex a copié les huit fixtures du bloc 4 à l’identique et appliqué le patch B aux dix scénarios du panier. La fixture huile fournit 20 unités. Deux scénarios ont besoin de 3 et 10 unités disponibles pour tester le dépassement du stock et l’absence de réservation par le panier. Ils préparent ces quantités avec reserver() et les vérifient avant l’ajout. Les 340 identifiants et les assertions métier sont conservés.
- Codex a copié le bloc 5 sans modification. Seuls ses six cas se sont ajoutés. Ils vérifient un paiement simulé suivi de l’expédition, un appel unique avec le bon montant, un refus sans reçu et trois valeurs autour du plafond. Les 346 tests passent. Ruff valide 57 fichiers et la démonstration affiche 423,80 DH.
- Avec pytest-cov 7.1.0 et coverage 7.18.0, la couverture finale reste à 97,38 % comme en M01, avec 959 lignes sur 980 et 192 branches sur 202. Les 21 lignes manquantes et 10 branches partielles restent les mêmes. Les doublures contrôlent des interactions sur des chemins déjà exécutés. Le seuil atteint ne garantit pas que toutes les situations métier sont testées.

## 2026-12-20 — TP6, M03-B — Audit indépendant

- Selon le compte rendu transmis par l’étudiant, l’audit indépendant de ChatGPT sous Linux avec Python 3.13.5 a confirmé 340 tests réussis en M01, 340 en M02 et 346 en M03, avec 97,38 % de couverture combinée en M01 et M03. Codex a vérifié séparément les fichiers locaux sous Windows.

## 2026-12-20 — TP6, M04 — Kata TDD assisté sur les codes promotionnels

- L’étudiant a demandé à Codex de reproduire le kata test par test sous Windows et de vérifier les correctifs fournis. Il indique que, compte tenu de la proximité de la livraison, l’enseignant a autorisé l’usage intégral de l’IA, y compris pour ce kata, malgré la mention « IA éteinte » du support.
- Les neuf fonctions de test du professeur représentent 14 cas. Selon la mission transmise, ChatGPT a préparé et testé les correctifs et les 17 cas complémentaires de SoukConnect sous Linux avec Python 3.13.5. Les solutions étaient donc déjà disponibles avant la reproduction de la progression TDD sous Windows.
- Avec Python 3.13.15 de `.venv`, Codex a contrôlé les empreintes des huit blocs du support et des neuf correctifs. À chaque tour, il a introduit la fonction suivante, exécuté les tests ciblés et conservé leur sortie avant toute modification métier. Il a vérifié les correctifs avant et après application, relancé les tests et Ruff, puis contrôlé les changements avant chaque commit. La comparaison syntaxique des neuf fonctions finales, décorateurs compris, confirme leur conformité au support.
- Aux tours 1, 6 et 9, la collecte a échoué successivement sur l’absence du module `soukconnect.code_promo`, de `CodePromoInvalide` et de `RemiseCodePromo`. Les tours 2 à 5 ont révélé une remise de 14,995 au lieu de 15,00 DH, des espaces et minuscules conservés, trois taux hors limites acceptés et quatre codes mal formés acceptés. Au tour 7, les 12 cas ont réussi dès le premier essai, dernier jour inclus. Seul le test a été ajouté. Au tour 8, le constructeur refusait l’argument `montant_minimum`.
- `CodePromo` est immuable. Après retrait des espaces aux extrémités, le code doit contenir 4 à 20 lettres ou chiffres ASCII avant passage en majuscules. Le taux est un entier de 1 à 50, hors booléens. Le minimum et le sous-total sont des `Decimal` finis et non négatifs. Les restrictions de type et d’alphabet sont des choix de SoukConnect qui excluent notamment les flottants et les lettres accentuées.
- La date est fournie explicitement. Le minimum exact et le jour d’expiration sont inclus. `RemiseCodePromo` respecte le contrat existant de `Commande` et déduit du brut la remise arrondie au centime. À 10 % sur 149,95 DH, la réduction est de 15,00 DH et le net de 134,95 DH. Les deux refus testés, expiration et minimum non atteint, préservent le panier et le stock.
- Sous Windows, les 346 identifiants historiques sont conservés. Avec les 14 cas officiels, les 360 tests passent et la couverture combinée atteint 96,86 %. Les 17 cas complémentaires ont réussi d’emblée sur ce code. Les 377 tests passent avec 97,50 % de couverture globale (1 002 lignes sur 1 023 et 208 branches sur 218), dont 100 % pour `code_promo` (42 lignes et 16 branches). Le seuil reste à 80 %. Ruff ne signale aucune erreur et confirme le format de 60 fichiers. La démonstration affiche 423,80 DH.
- Codex a rédigé cette entrée. La couverture mesure les chemins exécutés et ne garantit pas l’exhaustivité des cas métier. La relecture des choix de validation, de l’arrondi et des résultats par l’étudiant reste à faire.

## 2026-12-20 — TP6, M05 — SonarQube for IDE

- À la demande de l’étudiant, Codex a installé l’extension officielle SonarQube for IDE 6.5.0 dans VS Code sous Windows et vérifié dans son journal que le moteur Python avait analysé les 18 modules de `soukconnect/`. La capture du panneau Problèmes fournie par l’étudiant et analysée par ChatGPT a identifié quatre alertes SonarQube. Ces observations sont distinctes des diagnostics de Ruff et de Pylance.
- ChatGPT a préparé et testé le correctif sous Linux. D’après la mission de reprise, l’essai Linux de `\d` sans restriction ASCII a fait échouer deux tests de paiement et a laissé passer un SKU avec des chiffres pleine chasse. Codex a vérifié l’empreinte SHA-256 puis appliqué directement la version fournie avec `re.ASCII`. Le diff Git des trois modules est identique au correctif octet par octet.
- Pour `python:S1192`, le texte « La file est vide » des lignes 42, 52 et 83 de `file_commandes.py` est partagé via `_MESSAGE_FILE_VIDE` pour éviter que les messages divergent. Les trois alertes `python:S6353` concernaient la carte et le mobile dans `paiement.py` (lignes 62 et 121) et le SKU dans `produit.py` (ligne 13). Les trois motifs utilisent `\d` avec `flags=re.ASCII` pour conserver les seuls chiffres de 0 à 9. Le contrôle de Luhn reste inchangé.
- Sous Windows avec Python 3.13.15, Codex a vérifié les trois messages, les formats valides et le rejet des chiffres non ASCII avec le script temporaire. Les 136 tests ciblés et les 377 tests de la suite passent. Les identifiants sont inchangés. La constante ajoute une instruction couverte, soit 1 024 instructions au total contre 1 023 auparavant. La couverture combinée reste à 97,50 % pour un seuil de 80 %. Ruff ne signale aucune erreur et valide le format de 60 fichiers. La démonstration affiche 423,80 DH.
- Codex a vérifié le journal Windows de SonarQube for IDE 6.5.0. À 12 h 35 min 23 s, la réanalyse des trois modules corrigés s’est terminée avec zéro alerte et zéro point sensible de sécurité en 8 028 ms. Sur la capture finale fournie par l’étudiant, ChatGPT a constaté que le panneau Problèmes et le champ de recherche étaient vides, avec les compteurs à zéro. Les quatre alertes initiales sont absentes après réanalyse locale. Le statut du Quality Gate Cloud reste inconnu.

## 2026-12-20 — TP6, M06 — Configuration de SonarQube Cloud pour GitHub Actions

- D’après la mission, ChatGPT a relu les captures fournies par l’étudiant. Elles confirment les deux identifiants publics du projet et de l’organisation ainsi que la présence du secret de dépôt GitHub. L’analyse automatique de `main` au commit TP5 signalait deux avertissements sur les versions de Python et la classification des tests. Codex a repris les identifiants publics et conservé la région par défaut de sonarcloud.io, sans consulter la valeur du secret.
- Codex a créé `sonar-project.properties` à la racine. Il distingue les sources de `soukconnect/` des tests de `tests/`, déclare Python 3.12, 3.13, 3.14 et 3.15 et désigne `coverage.xml`. Le workflow unique `.github/workflows/ci.yml` préparé précédemment est réutilisé à l’identique. Sa matrice exécute les contrôles sous Python 3.12 et 3.15. Seule l’étape de scan sous 3.15 reçoit la référence au secret, pour les push sur `main` et les PR internes éligibles hors Dependabot.
- Le diagnostic de fiabilité concernait la répétition de la même expression dans le test historique des numéros de commande. Codex a exécuté les scripts fournis pour nommer séparément les deux commandes et comparer leurs numéros avec `!=`. Avant et après reformulation, le test a réussi en fonctionnement normal, échoué sur le doublon imposé temporairement en mémoire, puis réussi à nouveau. Le code applicatif et les autres assertions sont inchangés.
- Sous Windows avec Python 3.13.15, Codex a vérifié le test ciblé et les 377 identifiants dans leur ordre initial. Les 377 tests passent avec 97,50 % de couverture combinée pour un seuil de 80 %. Les 18 modules du XML correspondent aux fichiers sources. Ruff ne signale aucune erreur et valide le format de 60 fichiers. La démonstration affiche 423,80 DH. Le contrôle Git des espaces est conforme. `actionlint` était indisponible sur ce poste.
- Selon le compte rendu indépendant de ChatGPT sous Linux, les deux versions du test détectent le doublon. Les 377 tests passent avec 97,50 % sous Python 3.12.16 et 97,49 % sous Python 3.15.3. Ruff, les 18 modules du XML et le total de 423,80 DH ont été vérifiés sur les deux versions. Le workflow a passé `actionlint` 1.7.12 sous Linux.
- Les vérifications de M06 sont locales. Après publication autorisée et ouverture de la PR, il restera à vérifier sur le bon commit l’exécution de GitHub Actions, l’authentification du scanner, l’import du XML, le diagnostic de fiabilité, les deux avertissements et le statut du Quality Gate.

## 2026-12-20 — TP6, M07 et préparation documentaire M07-B

- Codex sous Windows a vérifié les 17 commits et publié la branche `feature/tp6-tests-qualite` au commit `c7fe218`. Après accord de l’étudiant, ChatGPT a ouvert la [PR #7](https://github.com/SohaibHabab/soukconnect/pull/7) en brouillon avec le connecteur GitHub.
- ChatGPT a vérifié les [deux jobs du premier run](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610). Chacun a réussi les 377 tests et les contrôles Ruff. Pytest a mesuré 97,50 % sous Python 3.12 et 97,49 % sous Python 3.15. Le scanner du second job a lu le XML de couverture.
- Le [bilan SonarQube de la PR](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) confirme le Quality Gate, 100 % de couverture du nouveau code, 0 % de duplication, aucune nouvelle anomalie et aucun point sensible de sécurité. ChatGPT a consulté séparément l’alerte faible sur Pillow 13.0.0, dépendance de Matplotlib. Elle reste ouverte.
- ChatGPT a préparé le correctif documentaire du README, de l’index, de la stratégie de tests et de cette entrée. Les résultats cités concernent la révision initiale de la PR. Toute nouvelle révision nécessite ses propres contrôles. La vérification de `python:S5863` sur `main` reste à faire après fusion.

## 2026-12-20 — TP6, M07-C — Capture et liens SonarQube

- ChatGPT a vérifié les journaux du [run de la révision 8507c8f](https://github.com/SohaibHabab/soukconnect/actions/runs/50667165303). Les 377 tests passent sous Python 3.12 et 3.15, avec respectivement 97,50 % et 97,49 % de couverture globale. Le scanner a lu le rapport XML sous Python 3.15.
- ChatGPT a ajouté au README une capture du tableau de bord de la PR #7. Le robot SonarQube a remplacé son premier commentaire après la réanalyse. Les deux liens vers ce commentaire dans le README et le journal renvoient désormais au tableau de bord de la PR.

## 2026-12-25 — TP7, M01 et M02 — Préparation du sprint

- ChatGPT a proposé l’objectif et le backlog de six stories (15 points). Le Product Owner doit encore les confirmer. Les deux revues humaines restent à organiser avec le professeur pour le travail individuel.
- Codex a contrôlé les cinq empreintes SHA-256 des blocs 13 à 17 du professeur, repris le modèle de PR, la grille de revue et le bus d’événements, adapté le gabarit du sprint et ajouté les deux fonctions de normalisation à outils.py. Aucune story n’a été implémentée.
- Sous Windows, Codex a obtenu 377 tests réussis avant et après, avec les mêmes identifiants. La couverture passe de 97,50 % à 96,28 % (seuil de 80 %). La suite historique ne sollicite pas encore le bus ni les deux nouvelles fonctions. Les quatre contrôles temporaires hors suite ont réussi. Ruff et le formatage sont conformes. La démonstration affiche 423,80 DH.

## 2026-12-25 — TP7, M03 — Tests permanents du socle

- Codex a ajouté cinq tests du bus d’événements et huit cas paramétrés pour le texte. Les implémentations du professeur et les 377 identifiants historiques sont inchangés.
- Sous Windows avec Python 3.13.15, 377 tests réussissaient avant et 390 après. La couverture combinée passe de 96,28 % à 97,54 %, celle du bus de 0 % à 100 % et celle des outils de 80 % à 100 %. Ruff est conforme (66 fichiers formatés) et la démonstration donne 423,80 DH.
- Les six stories restent à réaliser. Le Product Owner doit confirmer le backlog et les deux revues humaines restent à organiser.

## 2026-12-26 — TP7, M04 — US-32, alerte de stock bas

- Les instructions préparées par ChatGPT demandent de traiter uniquement US-32 avec le patron Observer. Codex a extrait les trois tests d’acceptation du professeur de l’archive locale du TP7 et vérifié leur empreinte SHA-256 avant intégration. Les assertions sont inchangées.
- Phase rouge sous Windows avec Python 3.13.15 — Pytest a interrompu la collecte avec le code 2. L’import de `soukconnect.alerte_stock` a levé `ModuleNotFoundError`. Aucun test n’a été exécuté à ce stade.
- Codex a écrit l’observateur et les tests de robustesse. L’appelant publie `commande_payee` sur le bus existant. L’observateur vérifie le statut `PAYEE`, y compris en cas d’encaissement différé. Il lit le stock déjà réservé sans toucher aux lignes. Le second test officiel publie une commande en attente. Les tests supplémentaires contrôlent aussi le cas payé au seuil et au-dessus.
- Choix de Codex — Le seuil est un entier strictement positif, hors booléens, avec 5 par défaut. Seuls les produits en stock rattachés à une coopérative peuvent donner lieu à une alerte, strictement sous le seuil. Chaque notification produit au plus une alerte par coopérative et SKU. Les alertes sont immuables et chaque observateur expose une copie de son historique.
- Limites — Le stock est celui observé lors de la notification. Un franchissement historique du seuil ne peut pas être établi. Une nouvelle publication peut répéter une alerte. Le traitement en mémoire ne garantit ni concurrence ni idempotence distribuée.
- Phase verte — Les 3 tests officiels et les 14 cas supplémentaires réussissent. Les 390 identifiants historiques sont conservés, soit 407 tests réussis. La couverture combinée passe de 97,54 % à 97,62 % (seuil de 80 %). Le module d’alerte couvre 31 instructions et 10 branches sur 10. Après correction d’une signature de test trop longue, Ruff valide les contrôles et le formatage de 69 fichiers. La démonstration affiche 423,80 DH. US-32 reste en cours, en attente d’audit.

## 2026-12-26 — TP7, M04-B — Audit indépendant de l’US-32 par ChatGPT

- D’après le compte rendu transmis par l’étudiant, ChatGPT a reconstruit sous Linux la base TP6 avec les apports de M03 et M04. Les empreintes SHA-256 du diff et du ZIP concordent avec celles annoncées. Leurs cinq fichiers correspondent après normalisation des fins de ligne. L’application du diff et son application inverse ont réussi.
- L’audit a reproduit 407 tests réussis et 97,62 % de couverture globale. Il n’a relevé aucun défaut bloquant dans le périmètre testé. Ruff et l’accès direct à GitHub étaient indisponibles dans cet environnement. Cet audit technique ne vaut pas approbation humaine.
- L’appelant publie explicitement `commande_payee`. L’observateur lit le stock au moment de la notification, sans pouvoir établir un franchissement historique du seuil. Des publications répétées peuvent produire plusieurs alertes.

## 2026-12-27 — TP7, M05-A — US-33, recherche par mots-clés

- À la demande de l’étudiant, Codex a lu la fiche US-33 du TP7 dans `TP M114 · SoukConnect_files/saved_resource.html`. Les deux archives du support contiennent la même fiche. Le futur service du catalogue décrit au TP8 construit un index par catalogue, puis filtre les produits par SKU. Aucune couche web n’a été ajoutée.
- Codex a extrait les quatre tests officiels dans `tests/test_us33_recherche.py` (39 lignes). Seul le saut de ligne final a été ajouté. L’empreinte SHA-256 du fichier UTF-8/LF est `ffe6d762727c6bacd498aa69d7cdb9a7ebe7f550689faf4a065b6772df9ad7de`.
- Phase rouge sous Windows avec Python 3.13.15 de `.venv` — Avant l’implémentation, `python -m pytest tests/test_us33_recherche.py` a produit une erreur de collecte (code 2). Le module `soukconnect.recherche` manquait (`ModuleNotFoundError`). Aucun test n’a été exécuté.
- Phase verte — Codex a écrit `IndexTexte`. Les quatre tests officiels ont réussi, avec une empreinte inchangée. Les 407 tests historiques ont ensuite réussi séparément à partir de leurs identifiants enregistrés avant intervention.
- L’index inversé associe chaque mot du nom à un ensemble de SKU. Une recherche exige tous les mots utiles, renvoie les objets d’origine et les trie par nom puis par SKU pour départager les homonymes. Le SKU est unique dans un catalogue (RM-PRD-010). Une nouvelle indexation du même SKU remplace la référence et efface les liens périmés grâce aux termes mémorisés. Il faut réindexer après renommage et reconstruire après retrait.
- Choix de Codex — Le support cite « de la » sans liste exhaustive. Le moteur ignore `d de du des l la le les un une` et conserve les nombres. Il réutilise `mots_normalises` sans modifier le socle. Une extraction locale complémentaire conserve les lettres du bloc arabe de base après normalisation NFC et ignore le tatweel et les signes de vocalisation usuels. Les variantes de l’alif restent distinctes. La recherche mixte exige les mots réellement présents, sans traduction.
- Codex a ajouté 32 cas complémentaires sur les requêtes, les trois familles de produits, l’absence de mutation, la réindexation et les textes français, arabes et mixtes. Ruff a signalé SIM905 sur la construction des mots vides. Codex a remplacé le découpage de la constante par une liste explicite.
- Bilan local — 443 tests réussis, dont les 407 identifiants historiques conservés dans le même ordre. La couverture combinée passe de 97,62 % à 97,71 % avec le seuil inchangé de 80 %. Le moteur atteint 100 % (40 instructions et 8 branches). Ruff valide les contrôles et le formatage de 72 fichiers. La démonstration affiche 423,80 DH. US-33 reste en cours, en attente d’audit indépendant. Aucune validation distante de ces modifications locales.

## 2026-12-27 — TP7, M06-A — US-31, avis clients

- Codex a lu la fiche US-31 dans `TP M114 · SoukConnect_files/saved_resource.html` du support TP7. Les cinq copies consultées ont la même empreinte SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`. L’extraction provient de `TP M114 · SoukConnect_files.zip`.
- Le bloc officiel comporte 64 lignes, six fonctions de test et sept cas Pytest. Son SHA-256 est `fefdc05824f248da69d7195aae8ab15e19f4c180e264c137e17fc802b415abfa`. Codex a ajouté uniquement le saut de ligne final dans `tests/test_us31_avis.py` (UTF-8/LF, SHA-256 `d078d4bad0620bc751ad0cf1cdfbfc3cd3db4508f11f78960319bb6bf5c463c4`).
- Phase rouge sous Windows avec Python 3.13.15 de `.venv` — Avant l’implémentation, `python -m pytest tests/test_us31_avis.py` a rencontré une erreur de collecte (code 2). Le module `soukconnect.avis` manquait (`ModuleNotFoundError`). Aucune assertion n’a été exécutée.
- Phase verte — Codex a écrit la dataclass `Avis`, l’exception métier `AvisRefuse` et `ServiceAvis`. Les sept cas officiels ont réussi. La publication vérifie dans une même commande livrée le client et le produit. L’e-mail normalisé et le SKU déterminent l’unicité, même après masquage. Trois signalements distincts masquent un avis et l’excluent de la moyenne. Sans avis visible, celle-ci vaut `None`.
- Choix de Codex — Notes entières de 1 à 5, booléens exclus. Le commentaire est conservé tel quel, même vide ou composé d’espaces, dans la limite officielle de 500 caractères. La moyenne en `Decimal` utilise `ROUND_HALF_UP` pour départager les valeurs à mi-chemin. Un signalement vise un avis publié par cette instance. Les avis restent en mémoire par catalogue et la preuve de livraison dépend des commandes fournies par l’appelant. Aucune authentification, persistance ou couche web ajoutée.
- Codex a ajouté 30 cas dans `tests/test_us31_avis_robustesse.py` sur les statuts et les identités, les limites, les doublons, les trois familles de produits, la préservation des commandes, les signalements et les moyennes. Les 30 ont réussi séparément. Codex a corrigé trois lignes trop longues signalées par Ruff dans le module.
- Bilan local — 480 tests réussis et 480 identifiants uniques, dont les 443 historiques conservés dans le même ordre. La couverture combinée passe de 97,71 % à 97,83 % avec le seuil de 80 % inchangé. Le module `avis.py` atteint 100 % (57 instructions et 18 branches). Ruff valide les contrôles et le formatage des 75 fichiers. La démonstration affiche 423,80 DH.
- US-31 reste en cours. L’audit indépendant par ChatGPT est prévu après remise des exports. Aucune revue humaine ni validation GitHub de ces changements locaux n’est revendiquée.

## 2026-12-27 — TP7, M07-A — US-34, liste de favoris

- À la demande de l’étudiant, Codex a lu la fiche US-34 dans `TP M114 · SoukConnect_files/saved_resource.html` de l’archive `TP M114 · SoukConnect_files.zip`. Les cinq copies comparées ont le même SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`.
- Codex a extrait les trois tests officiels dans `tests/test_us34_favoris.py`. Le bloc de 32 lignes et 998 octets a pour SHA-256 `c14c136f68419cd6435ab2be017a9d8be83b74dbe5186fd9e77ffae527103455`. Seul le saut de ligne final a été ajouté (UTF-8/LF, 999 octets, SHA-256 `de7769900bfaa84c1ae637f2cd8a4121fe66bf1de82ba40b64fb1947660a4a1a`).
- Phase rouge sous Windows avec Python 3.13.15 de `.venv` — Avant l’implémentation, Pytest a rencontré une erreur de collecte à la ligne 7, car `soukconnect.favoris` manquait (`ModuleNotFoundError`, code 2). Aucune assertion n’a été exécutée.
- Phase verte — Codex a implémenté `ListeFavoris` et `ListeFavorisPleine`. Les trois tests officiels ont réussi. Un dictionnaire privé conserve l’ordre d’ajout et l’objet initial par SKU. L’ajout renvoie `True` pour un nouveau favori et `False` pour un doublon, même à capacité maximale. Le 51e produit distinct est refusé sans mutation.
- Choix de Codex — Le constructeur officiel ne prend aucun argument. L’appelant associe une instance à un client et à un catalogue. Il peut utiliser l’égalité des clients par e-mail normalisé. L’unicité du SKU reste locale au catalogue. Un retrait absent ne fait rien. La liste ne suit pas les retraits du catalogue. Pour remplacer un produit dont le SKU est réutilisé, il faut retirer le favori, puis ajouter le nouvel objet. Le renommage reste visible. La consultation copie la liste et conserve les références aux produits.
- Pour n favoris, le stockage occupe O(n). L’appartenance et le retrait coûtent O(1) en moyenne, l’ajout O(1) amorti en moyenne et la consultation O(n) en temps et en mémoire. Aucune persistance, authentification ou intégration web ajoutée.
- Codex a écrit 12 cas complémentaires sur les identités, l’isolation, les limites, les trois familles de produits et la préservation du catalogue, du stock, des prix, des commandes et des avis. Ruff a reformaté une signature dans ce seul fichier de robustesse. Après reprise, Codex a revérifié le fichier officiel et relancé séparément les deux suites, puis les contrôles complets.
- Résultats locaux — 495 tests réussis, dont les 480 identifiants historiques conservés dans leur ordre initial. La couverture combinée passe de 97,83 % à 97,87 % avec le seuil inchangé de 80 %. `favoris.py` atteint 100 % (23 instructions et 8 branches). Les mesures des 22 modules historiques sont inchangées. Ruff valide les contrôles et le formatage des 78 fichiers. La démonstration affiche 423,80 DH.
- US-34 reste en cours. L’audit indépendant de ChatGPT est prévu après remise des exports. Aucune validation GitHub ou revue humaine de ces modifications locales n’est revendiquée.

## 2026-12-27 — TP7, M08-A — US-35, export des ventes

- À la demande de Sohaib, Codex a lu la fiche US-35 du support TP M114 · SoukConnect dans `TP M114 · SoukConnect_files.zip`. Les cinq copies comparées de `saved_resource.html` ont le même SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`.
- Codex a extrait les deux tests officiels dans `tests/test_us35_export.py`. Le bloc de 33 lignes et 1 314 octets a pour SHA-256 `7839ef700ed133fbfa1a6a4ea4bdb540ba14a07425e55c781fc86c74a8b2f5ff`. Seul le saut de ligne final a été ajouté (UTF-8/LF, 1 315 octets, SHA-256 `eb1fee52b904c04c37a78355d89e688b9d64df63fc8bdc9fa7326066acdb9588`).
- Phase rouge sous Windows avec Python 3.13.15 de `.venv` — Pytest a rencontré une erreur de collecte à la ligne 6 (`ModuleNotFoundError` pour `soukconnect.export_ventes`, code 2). Aucune assertion exécutée. Phase verte — les deux tests ont réussi après implémentation par Codex.
- Codex a appliqué Template Method dans `export_ventes.py`. `ExportVentes.exporter(commandes, cooperative)` passe les lignes de `selectionner` à `formater`. `ExportCSV` renvoie le CSV `commande;sku;quantite;montant` et `ExportTexte` le nombre de lignes et le total en DH. Les deux renvoient une chaîne, encodable en UTF-8 sans BOM. Aucun nom, contact ou reçu client dans la sortie.
- Seules les commandes payées, expédiées et livrées sont retenues, y compris les paiements acceptés à encaissement différé. Les produits sans coopérative sont exclus. La comparaison par nom exact ne distingue pas les coopératives homonymes. L’appelant doit fournir un périmètre autorisé. Le modèle ne fournit pas de date de vente et la fiche ne demande aucun filtre temporel.
- Choix de Codex pour les cas non précisés — conserver l’ordre fourni, traiter chaque numéro de commande vendu une seule fois, garder les lignes distinctes et utiliser leur sous-total historique brut en Decimal à deux décimales, hors frais et sans répartir une remise globale. Sans vente, seul l’en-tête CSV est rendu et le résumé indique zéro ligne et 0.00 DH.
- Pour C commandes, L lignes parcourues, U numéros retenus et B caractères produits, la sélection et le formatage prennent O(C + L + B) en moyenne à taille de champ bornée. Le générateur évite une liste intermédiaire. Mémoire O(U + B), sans tri.
- Codex a écrit 13 cas supplémentaires dans `tests/test_us35_export_ventes_robustesse.py` et formaté ce seul fichier avec Ruff. Ils vérifient les statuts, les coopératives, les montants historiques, les formats, la confidentialité et l’absence de mutation.
- Bilan local — 510 tests réussis, 495 identifiants historiques préservés dans leur ordre initial, couverture combinée de 97,87 % à 97,95 % au seuil inchangé de 80 %. Nouveau module à 100 % (44 instructions et 12 branches). Ruff valide les contrôles et le formatage des 81 fichiers. Démonstration à 423,80 DH.
- US-35 reste en cours. L’audit indépendant de ChatGPT est attendu après remise des exports. Aucune revue humaine ou validation distante de ces changements locaux n’est revendiquée.

## 2026-12-27 — TP7, M09-A — US-36, frais de livraison par ville

- Après autorisation de Sohaib, Codex a synchronisé main en avance rapide sur `75dda069bc86d70b1e47966c47f216cb024a8cb1`. Sur ce squash, 510 tests Windows réussis, 97,95 % de couverture, deux jobs Linux réussis (exécution 52160914222) et Quality Gate réussi sur main. Ces contrôles distants concernent M08-C.
- Codex a lu la fiche US-36 du support TP M114 · SoukConnect. Les cinq copies de `saved_resource.html` comparées ont le même SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`.
- Le bloc officiel de 32 lignes contient trois fonctions, soit six cas. SHA-256 des 1 085 octets extraits de la fiche — `e66d33211259507bc74f925818f9fd7b5bbeea38c702b96ec05b5b7102715a98`. Seul le saut de ligne final a été ajouté dans `tests/test_us36_livraison.py` (UTF-8/LF, 1 086 octets, SHA-256 `bd4e84931d45d99e2c52a1a9b79d84c74239ad06f431b3b332749de5e3c900e7`).
- Phase rouge sous Windows avec Python 3.13.15 de `.venv` — erreur de collecte à la ligne 9, `ModuleNotFoundError` pour `soukconnect.livraison`, code 2, aucune assertion exécutée. Phase verte — six cas officiels réussis après implémentation par Codex.
- Codex a appliqué Strategy avec le protocole `PolitiqueLivraison`, `LivraisonStandard` par défaut et `LivraisonParVille` en option dans les deux constructeurs de commande. Les constantes sont définies dans `livraison.py`. L’import de compatibilité de `FRAIS_LIVRAISON` préserve le test historique qui accède à ce nom dans `commande.py`.
- La gratuité est prioritaire si le poids est nul ou si le net après remise dépasse strictement 500 DH. Sinon le tarif standard reste de 35 DH. Avec la politique par ville, Casablanca et Rabat coûtent 25 DH. Fès et Settat restent au tarif standard. Codex a retenu la comparaison exacte après suppression des espaces périphériques par Client et normalisation de casse par casefold. Aucune suppression des accents ni ajout d’alias. Les chaînes vides et les noms non reconnus ne déclenchent aucune réduction. Le contrat de Client reste inchangé.
- Les frais en Decimal sont validés et figés une fois avant réservation. Ils sont ajoutés une seule fois au net. Le modèle ne propose pas de changement de destination. Le calcul standard et la lecture des frais figés coûtent O(1). La comparaison par ville prend O(n) en temps et en mémoire temporaire pour n caractères. Le parcours existant des lignes demeure linéaire.
- Codex a rédigé 23 cas complémentaires sur les villes, les seuils, les arrondis, le panier vide, les produits mixtes, les remises, les paiements, les historiques et l’absence de mutation en cas de frais invalides. Ruff a formaté le fichier de robustesse. Les six cas officiels et les 23 cas complémentaires ont réussi séparément.
- Bilan local — 539 tests réussis, les 510 identifiants historiques conservés dans le même ordre. Couverture combinée de 97,95 % à 98,00 % au seuil inchangé de 80 %. Livraison à 100 % (20 instructions et 4 branches), commande à 95,06 %. Codex a comparé les résultats à une copie temporaire du squash. Ruff valide 84 fichiers et la démonstration affiche 423,80 DH.
- US-36 reste en cours. L’audit indépendant de ChatGPT est prévu après remise des exports. Aucune revue humaine ou validation distante de ces changements locaux n’est revendiquée.

## 2026-12-27 — TP8, M02 — Architecture et préparation de l’environnement

- Demande adressée à Codex après l’audit documentaire M01 réalisé avec Codex — vérifier la base Git, préparer le parcours Python du support M114, préserver les six stories, contrôler les dépendances et les données, rédiger la décision architecturale et préparer les exports. Outils employés — PowerShell, Git, GitHub, Python, PyPI, pip, uv temporaire, pytest-cov et Ruff.
- Codex a vérifié la fusion de #14, l’arbre et les six tags, avancé main en fast-forward puis créé feature/tp8-api-ia au commit 5179a5a052d9b4dbdc615601820b6f115ac33bec. Le rapport M01 et le support local ont été contrôlés par SHA-256.
- Proposition retenue pour audit — couches FastAPI, DTO, services, dépôts mémoire, boutique statique et RAG extractif. Conserver les contrats TP7 et la livraison standard du squelette. Aucune nouvelle route ni implémentation métier. Les modules de l’ADR sont futurs.
- Codex a conservé B1, y compris httpx2, sans substitution. Sur Windows, Python 3.12.16 et 3.15.3 isolés ont accepté FastAPI/Uvicorn/httpx2 aux minimums 0.160.0/0.50.0/2.18.0 et en résolution 0.169.1/0.58.0/2.18.2. Dans les quatre environnements, contrôle de cohérence réussi et TestClient fondé sur httpx2.Client, schéma d’une application vide obtenu en HTTP 200. Dans .venv Python 3.13.15, 17 ajouts et 20 versions conservées, pip check et même essai réussis.
- Codex a comparé les blocs B29 à B33 au kit et aux empreintes de M01. Les quatre FAQ et le JSON reprennent le texte UTF-8 avec le LF final du kit. Les 14 cas ciblent des titres présents. Aucun ajout commercial ni correction du contenu fourni.
- Référence avant modification sous .venv — 539 identifiants distincts et 539 tests réussis, couverture 98,00 %, livraison 100 %, Ruff conforme, 84 fichiers formatés, démonstration à 423,80 DH et git diff --check réussi. Les résultats après modification figurent dans le rapport M02 externe.
- À confirmer — clôture documentaire TP7, cadre des exercices personnels et ordre de chargement de l’assistant. Audit indépendant et autorisation de Sohaib attendus. Aucune revue humaine ni validation CI de M02 revendiquée.
- Après préparation, Codex a retrouvé les 539 tests réussis et les mêmes identifiants dans le même ordre, 98,00 % de couverture globale et 100 % sur livraison.py. Ruff check et git diff --check réussis. Ruff format --check confirme 89 fichiers conformes, dont les cinq nouveaux Markdown vérifiés en mode détaillé. Démonstration à 423,80 DH. Aucun test TP8 du professeur exécuté à ce stade.

## 2026-12-27 — TP8, M03 — Dépôts, fabrique et façade

- Sohaib a autorisé Codex à reprendre uniquement M03 et à employer des tests complémentaires autonomes. Les cinq copies du support et les empreintes M01 concordent. Aucun test autonome fourni pour B4–B6. B12 utilise les routes HTTP et les données de démonstration. Son essai initial avait échoué à la collecte faute de soukconnect.api. B12 est réservé à M07 et n’a pas été relancé pendant la reprise.
- Codex a repris les dépôts mémoire B4 et la fabrique injectée B5, puis adapté la façade B6 en conservant son contrat public. L’appelant fournit le panier et le moyen déjà créé. La fabrique délègue les validations au domaine. PaiementMobile conserve le téléphone normalisé en mémoire. Aucun changement du domaine historique.
- Codex a rédigé les 24 cas complémentaires de tests/test_m03_services_robustesse.py. Rouge initial sous Python 3.13.15 de .venv — erreur de collecte sur soukconnect.depots. Avec les blocs fournis, 23 réussites et un échec réel de restauration du panier après TimeoutError. Après correction de la façade, 24 réussites séparément.
- Commande.depuis_panier vide le panier à la création. La façade mémorise avant cet appel les lignes immuables, puis annule la commande en attente et rétablit les produits, leur ordre et leurs quantités si le paiement lève une exception. L’exception est propagée. Enregistrement et notification restent hors de cette compensation. Aucun rejeu automatique. Un délai dépassé ne détermine pas le résultat bancaire. Une panne après paiement accepté peut laisser une commande non enregistrée ou une notification incomplète.
- Vérifications Windows avec pytest, pytest-cov, Ruff et la démonstration — 539 identifiants historiques inchangés dans le même ordre, 563 tests réussis, couverture de 98,00 % à 98,10 %, trois nouveaux modules à 100 %, 93 fichiers conformes et total de 423,80 DH. Aucun résultat officiel TP8, contrôle distant ou avis humain revendiqué. Audit indépendant attendu avant M04.

## 2026-12-27 — TP8, M04 — Catalogue et données de démonstration

- Sohaib a demandé à Codex d’implémenter B7 et B8, de vérifier les données, le partage des produits et l’isolation des états, puis de préparer les exports M04. Les cinq copies HTML du support M114 sont identiques. Empreintes SHA-256 vérifiées avec M01 pour B7 (4385875ecb33eba56c846de258686d338a8d3e5881a4cf5f8de404daf9c18837) et B8 (212d4bc29da0b6e1af834d6ef9d06473abf1152dfc507a0f03e08f146c3868c3).
- B7 est repris avec un LF final. ServiceCatalogue conserve Catalogue et Categorie, construit ArbrePrix et IndexTexte et filtre sans recopier les produits. Les intervalles sont inclusifs et le tri est croissant. Les index portent sur les prix et noms initiaux. Les changements de stock restent visibles par référence.
- B8 reprend les coopératives Argan Mogador, Fakhar Safi, Zarbia Azilal et Jeld Fès. Les douze références ARG-250, ARG-260, ARG-500, ARG-310, POT-12, POT-20, TAP-01, TAP-90, CUI-07, CUI-15, ATL-01 et ATL-02 sont publiées et classées une seule fois chacune. Codex a utilisé Decimal directement et appliqué Ruff. La structure syntaxique a été comparée au bloc adapté. Des champs communs ont aussi été comparés à B34.
- Chaque appel à creer_etat_demo crée ses produits, ses dépôts, sa fabrique avec passerelle simulée, son bus et son observateur AlerteStock. ServiceCommande conserve le bus abonné. Le champ assistant reste à None, sans import ni instanciation avant M05. Aucun stockage durable ni synchronisation entre processus.
- Codex a écrit 33 cas complémentaires autonomes, dont une recherche arabe sur fixture hors démonstration. Avec Python 3.13.15 de .venv sous Windows, pytest et pytest-cov ont confirmé 563 tests avant, puis 596 réussis, les 563 identifiants inchangés dans le même ordre, couverture de 98,10 % à 98,28 % et 100 % sur les deux nouveaux modules. Ruff conforme, 96 fichiers formatés et démonstration à 423,80 DH. Aucun test officiel TP8 exécuté, aucune validation distante ou humaine revendiquée. Audit indépendant attendu avant M05.

## 2026-12-28 — TP8, M04-Correction — Identité des produits entre états

- L’audit indépendant de ChatGPT a signalé qu’un produit d’un autre état recevait la catégorie locale du même SKU. Sohaib a demandé à Codex de reproduire le défaut, de limiter la correction à ServiceCatalogue.categorie_de et de régénérer les exports M04 depuis M03.
- Sous Windows avec Python 3.13.15 de .venv, les 596 tests précédents réussissaient. Codex a ajouté cinq tests complémentaires. Avant correction, le test inter-états a obtenu « Huiles » au lieu de None pour ARG-500, les quatre autres cas ont réussi.
- Codex a appliqué la correction proposée. Catalogue.trouver fournit la référence locale. Un SKU absent ou un objet distinct renvoie None. La comparaison par identité est nécessaire car Produit.__eq__ compare les SKU. La signature et les classes métier restent inchangées.
- Après correction, les cinq nouveaux cas, les 33 tests M04 initiaux et les 563 tests historiques ont réussi séparément avec pytest. Les résultats détaillés de la suite avec couverture, de Ruff et de la démonstration figurent dans le rapport de correction. Aucune revue humaine ni validation distante revendiquée. Audit indépendant attendu avant M05.

## 2026-12-28 — TP8 M05 — Assistant documentaire (Codex)

- J’ai utilisé Codex pour adapter le moteur B16, rétablir les trois lignes B8 d’injection par état, rédiger les tests complémentaires et exécuter les contrôles Windows. Les cinq copies du support concordent. B9 à B11 concernent les DTO, l’API et le lancement, hors implémentation M05.
- Les quatre FAQ UTF-8 donnent 15 sections de niveau 2. L’index TF-IDF sur titres et corps utilise les mots normalisés et le cosinus. Tri stable, seuil inclusif 0,12 et citation fichier › titre. L’extrait original est conservé. L’option Ollama reste inactive en démonstration.
- Défenses combinées contre les injections directes et indirectes par séparation des données, échappement, filtrage et vérification des extraits. Neuf tests ciblés réussis, sans garantie absolue.
- B17 inchangé, 8 tests réussis hors dépôt. B18 sur les 14 questions donne Hit@1 de 12/14 (85,71 %) et Hit@3 de 14/14. Les 14 citations sont fidèles. Les délais de réception et l’exclusion des tapis sur mesure arrivent seulement en troisième position. Le classement lexical peut donc fournir un extrait inadapté.
- Avec Python 3.13.15, 601 tests avant (98,29 %), puis 629 tests réussis dont 28 complémentaires (98,43 % et assistant.py à 100 %). Ruff conforme sur 98 fichiers formatés. Démonstration à 423,80 DH. Audit indépendant attendu avant M06.
- Empreintes SHA-256 des données inchangées

- donnees/faq/cooperatives.md — 152889ac3a387bf71bc112bae214896547f14b0dbcc7619994db8d9ab89d4e40
- donnees/faq/livraison.md — ef16ed4a5f176b9bbeec937f9df62f6806c6c417470a91dc33ade95c332a288e
- donnees/faq/paiement.md — 5490d53123feffbdf0e39d81636dcb8a39be22144c74d90efa3bb5921df67708
- donnees/faq/retours.md — c20f06fde5abe4eb9a00c21a783b375b4c4931ed2337c4152d992411d277fbd5
- donnees/eval_assistant.json — 664657343682ecda48e273044aa84876185a0facfb778256389f1455422ee59e

## 2026-12-28 — TP8 M05-Correction — Pertinence documentaire (Codex)

- L’audit indépendant ChatGPT a signalé deux défauts reproduits sous Windows. Le suivi du colis (0,281183) précédait les délais de livraison (3e, 0,196900). La règle générale de retour (0,280912) précédait l’exclusion du sur-mesure (3e, 0,152206).
- Codex a ajouté les tests puis adapté le classement. Le moteur reconnaît le contexte avant suppression des mots vides, enrichit la requête sans bonus chiffré et sélectionne les passages selon les délais ou les exclusions explicites. Cosinus TF-IDF et seuil inclusif de 0,12 conservés.
- Sur les 15 premiers cas, 7 échecs puis 15 succès. Après ajout de deux cas, un échec lié à la confusion entre remboursement et paiement à la livraison. La vérification par phrase a porté les 17 tests au vert.
- B18 inchangé donne Hit@1 de 12/14 à 14/14 et Hit@3 stable à 14/14. Délais de livraison (0,415) et exclusion (0,222) désormais en tête. Les douze autres premières sources et scores arrondis sont inchangés. Les 14 extraits correspondent aux sections citées.
- 646 tests réussis dont 601 historiques, 28 M05 initiaux et 17 nouveaux. Les 9 tests d’injection initiaux passent. B17 séparé, 8 réussites. Couverture de 98,43 % à 98,49 %, assistant.py à 100 %. Ruff conforme, 98 fichiers formatés. Démonstration à 423,80 DH.
- Les règles lexicales peuvent mal interpréter une négation, une formulation inédite ou une question multiple. Aucun changement des FAQ ou du jeu de référence. Audit indépendant attendu avant M06.

## 2026-12-28 — TP8 M06 — API REST versionnée (Codex)

- Codex a intégré les 11 DTO Pydantic de B9, les routes et la fabrique FastAPI de B10, puis vérifié la cible Uvicorn de B11 sans démarrer de serveur public. Les montants sont des centimes entiers. Les questions de 3 à 300 caractères ne peuvent pas être entièrement blanches.
- Les 12 opérations /api/v1 couvrent produits, catégories, paniers, lignes, commandes, expédition, annulation et questions. Les deux opérations décrites en commentaire dans B10 sont exigées par B12 et délèguent à ServiceCommande. La racine sert le fichier web existant sans le modifier.
- Chaque application reçoit son Etat ou en construit un. TestClient utilise httpx2. Les tests vérifient notamment l’isolation, la compensation du refus de paiement, l’événement unique, OpenAPI, les citations et l’absence de données de paiement dans les réponses contrôlées.
- Succès 200, 201 et 204. Erreurs 400, 402, 403, 404, 409 et 422, avec traitement distinct des pannes internes 500. Les erreurs de validation omettent les entrées brutes. X-Client-Email est une simulation facultative et ne constitue pas une authentification.
- Avant implémentation, B12 ne pouvait pas importer le module. Avec B10 brut, 20 réussites et une annulation en 405. Les tests complémentaires ont donné 7 échecs et 22 succès. Après correction, B12 inchangé sur copie temporaire donne 21/21. Les 29 tests complémentaires, dont 10 ciblés en intégration, et les 646 historiques passent.
- Windows, Python 3.13.15 de .venv. 675 réussites permanentes, couverture combinée de 98,49 % à 98,63 %, api.py et schemas.py à 100 %. Ruff conforme sur 101 fichiers et démonstration à 423,80 DH. Aucune validation distante ou humaine revendiquée. Audit indépendant attendu avant M07.

## 2026-12-28 — TP8 M07 — Diagnostic d’intégration API (Codex)

- À la demande de Sohaib, Codex a contrôlé les références M06, le support et les contrats du kit en lecture seule, écrit les tests complémentaires M07 et documenté les résultats dans docs/conception/integration_tp8.md. Les validations ont utilisé Python 3.13.15 de .venv sous Windows.
- Base conforme, 675 tests historiques réussis et empreinte conservée. Les 27 scénarios hors concurrence ont réussi. Les douze opérations ont été exercées avec TestClient et sur Uvicorn limité à 127.0.0.1. Le processus a été arrêté et le port contrôlé. La politique standard reste active. Aucune validation du frontend ou de production distante.
- Sur quatre contrôles de concurrence, les publications sur deux produits distincts passent. Trois tests échouent sous synchronisation explicite entre contrôle et débit. Stock négatif, double commande pour un panier et perte d’une ligne ajoutée pendant la commande. Aucun résultat métier substitué. Aucun test ignoré ni affaibli.
- M07 seul donne 28 réussites et 3 échecs. Suite complète, 703 réussites et 3 échecs sur 706, couverture de 98,63 %. B12 et B17 séparés donnent 21 et 8 réussites. B18 et fidélité à 14/14. Ruff conforme sur 102 fichiers, pip check et git diff --check réussis, démonstration à 423,80 DH.
- X-Client-Email reste facultatif et simulé. Le diagnostic propose une synchronisation par état en mémoire. Aucun code de production modifié. Validation bloquée en attente de l’autorisation explicite de Sohaib. M08 non commencée.

## 2026-12-28 — TP8 M07-CORRECTION — Synchronisation par état

- Sohaib a autorisé la correction ciblée après examen du diagnostic par ChatGPT. Codex a reproduit les trois défauts, documenté les frontières, ajouté un Lock par Etat dans donnees_demo.py et protégé dans api.py onze opérations synchrones jusqu’à la construction des DTO. L’assistant reste indépendant. Aucun changement du domaine ou du service de commande.
- Codex a adapté les quatre tests de concurrence et ajouté onze cas. Les mêmes tests A, B et C échouent sur une copie utilisant les routes M07 initiales et réussissent sur les routes corrigées. Les 20 répétitions des 15 cas concurrents ont donné 300 réussites, sans thread supplémentaire restant après nettoyage.
- Windows, Python 3.13.15 de .venv. Avant, 703 réussites et 3 échecs. Après, 717 réussites dont 675 historiques et 42 M07. Couverture de 98,63 % à 98,64 %, api.py et donnees_demo.py à 100 %. B12 et B17 séparés, 21 et 8 réussites. B18 et fidélité, 14/14. Ruff conforme, pip check et git diff --check réussis. Démonstration à 423,80 DH.
- Les essais HTTP réels sous Uvicorn local confirment les réponses concurrentes attendues et le schéma inchangé. Verrou limité à un état en mémoire et un processus, sans garantie distribuée ni reprise après panne. Le rapport détaille les limites. Audit indépendant ChatGPT encore attendu, aucune validation distante revendiquée.

## 2026-12-28 — TP8 M08 — Intégration de la boutique officielle

- Sohaib a autorisé M08 après validation de M07-CORRECTION par ChatGPT. Codex a vérifié les références et intégré les ressources B35 à B37 du professeur dans web/. Le montage statique existant suffit. Aucun changement du serveur, des DTO, des données, du domaine, du moteur documentaire ou des tests antérieurs.
- Codex a adapté les filtres, les messages, les champs conditionnels, la gestion des réponses tardives et la reprise du panier. Il a ajouté dix contrôles HTTP et documenté les adaptations dans docs/conception/frontend_tp8.md. Les paiements sont fictifs. Le bouton de commande est protégé dans une seule page, sans idempotence distribuée.
- Sous Windows, Codex a utilisé Chrome avec Playwright Core temporaire hors projet et Uvicorn local. Le contrôle initial à 360 px a relevé un débordement interne de saisie. Après adaptation, les cinq dimensions ont passé les vérifications ciblées. Quatre paiements, refus et reprise, pannes simulées, redémarrage et quatorze questions avec citations vérifiés. Onze captures réelles. Aucun audit WCAG complet.
- Python 3.13.15 de .venv, 717 tests avant, 717 historiques préservés et 10 nouveaux, soit 727 réussites à 98,64 % de couverture combinée. Les 15 cas concurrents ont également réussi séparément. B12 et B17 temporaires inchangés, 21 et 8 réussites. B18 et fidélité documentaire, 14/14. Aucun résultat SonarCloud distant revendiqué. L’audit indépendant ChatGPT de M08 reste attendu.

## 2026-12-28 — TP8 M09 — Évaluation documentaire

- Sohaib a autorisé M09 après validation M08. Codex a préparé et figé 100 sondes synthétiques avant interrogation, écrit le programme et ses 13 tests, mesuré le moteur extractif local et documenté les résultats. Aucun changement du moteur, des FAQ ou du jeu B33. Aucun LLM distant ni activation d’Ollama.
- 740 tests permanents réussis dont 727 historiques. Couverture 98,64 %. B18 à 14/14 aux deux rangs. Sur 65 cas complémentaires sourcés, 54 réussites au premier rang et 59 dans les trois premiers. Les 37 échecs directs et 8 reprises de marqueurs dans les documents fictifs isolés restent consignés.
- Jugements de Codex fondés sur les FAQ et soumis à relecture. Le corpus ne représente pas une enquête humaine. Audit indépendant ChatGPT attendu.

## 2026-12-28 — TP8 M09-CORRECTION — Confiance et pertinence

- Sohaib a autorisé la correction puis la reprise après interruption de quota. Codex a sauvegardé l’état interrompu hors dépôt, vérifié le journal rouge et le gel des 26 questions, puis poursuivi les contrôles sans restaurer les modules.
- Codex a intégré le contrôle des quatre empreintes en production, la sélection par thème, les refus et les citations multiples. donnees_demo.py sélectionne uniquement le mode fiable. Les 740 tests initiaux et les 53 ajouts passent, couverture 98,70 %. Les 14 cas officiels restent conformes.
- Le jeu M09 donne 61/65 réponses documentaires complètes. Les 26 cas réservés donnent 19 critères satisfaits et sept échecs. Régression de C055 et V11 conservée. Aucun réglage sur les résultats réservés. Corpus synthétiques et interprétations de Codex, sans validation humaine indépendante. Audit ChatGPT attendu.

## 2026-12-28 — TP8 M09-CORRECTION-FINALE

- Sohaib a autorisé la correction ciblée. Codex a reproduit les quatre cas, distingué le suivi en Darija de la demande de changement d’adresse et modifié la sélection documentaire et les refus transactionnels. Aucun changement des FAQ, des anciens tests ou des anciens corpus.
- Phase rouge initiale de 18 échecs sur 48. Après un premier passage réservé à 22/24, F19 et F24 ont rejoint le développement. Deux nouveaux cas ont été figés et les sorties initiales préservées. Quatre échecs sur 55 avant la seconde correction, puis 55 réussites. Jeu final 24/24 dont 22 cas déjà observés. Jeux synthétiques de Codex. C053, C054, V03, V04 et V12 restent sans réponse.
- Windows, 848 réussites dont 793 historiques, couverture 98,72 %. B18 et fidélité 14/14. Les 17 contre-épreuves documentaires sont refusées. Audit indépendant ChatGPT attendu, aucune validation humaine revendiquée.


## 2026-12-28 · TP8 M10-A · Codex

Sohaib a autorisé la recette locale. Codex a ajouté deux tests de recette et rédigé la matrice dans docs/conception/recette_tp8.md. Les 848 tests antérieurs et les deux ajouts passent, couverture combinée 98,72 %. Chrome a révélé un compteur incohérent sur réponse simulée et une réponse incomplète sur le retour d’un tapis. Aucune correction de production. Le fichier de tests de sécurité préparé avant le recentrage a été conservé hors dépôt. Audit de sécurité reporté. Relecture de Sohaib et audit ChatGPT en attente.

## 2026-12-28 · TP8 M10-A-CORRECTION · Codex

Avec l’autorisation de Sohaib, Codex a reproduit puis corrigé la mise à jour du panier et la sélection des passages de retour. Les 17 tests ajoutés ont donné 8 échecs initiaux puis 17 réussites. Les 850 tests antérieurs passent, total 867 et couverture 98,73 %. Chrome et les corpus synthétiques ont été rejoués. Les sorties M09 restent identiques. Le corpus de réserve a été rédigé par le même assistant. Validation humaine et audit ChatGPT en attente.

## 2026-12-28 · TP8 M11-A · Codex

Sohaib a autorisé la clôture pédagogique de M10 avec réserves et la préparation documentaire locale. Codex a vérifié les blocs du support, actualisé le README, préparé conformité, sécurité, livraison et soutenance, puis consigné les résultats Windows. 867 tests et couverture combinée de 98,73 %. Daybreak non exécuté. CI et Quality Gate TP8 en attente. Aucun accord de publication déduit. Audit ChatGPT et validation humaine à venir.

## 2026-12-28 · M11-B · Correction pédagogique après W292

Sohaib a autorisé Codex à ajouter un seul LF terminal aux blocs officiels pour respecter Ruff et à poursuivre la correction locale. Intégration de tests/test_api.py, tests/test_assistant.py et mesures/evaluer_assistant.py avec doubles empreintes. Ajout de donnees/eval_assistant_complementaire.json et tests/test_evaluation_complementaire.py pour évaluer le retour ambigu du tapis et cinq contrastes déjà connus. Le workflow .github/workflows/ci.yml exécute B18 après pytest, qui inclut les seuils B17. Mise à jour de README.md, IA.md et des documents de conformité, livraison et recette TP8.

Les 903 tests passent en local avec 98,73 % de couverture. Les 867 cas historiques, le corpus B33 et les FAQ sont préservés. Le jeu complémentaire distinct répond à l’exercice selon notre lecture du support, sans accord professoral présumé. Aucun résultat distant pour cette modification. Réserves M10-B inchangées, dont Daybreak non exécuté et avis Pillow ouvert. Publication suspendue pour audit et autorisation.

## 2026-12-28 · TP8 M11-C-CORRECTION · ChatGPT

Sohaib a autorisé le diagnostic indépendant en lecture seule de la PR #15, puis la préparation d’un correctif ciblé sans publication. ChatGPT a consulté SonarCloud au commit b7abdd4b3143920f3655f03daa90f19398103754 : S5863 (fiabilité C, assertion de deux appels identiques) et S5332 (sécurité B, transport HTTP du générateur Ollama optionnel). Les deux mesures sont nommées séparément. Le transport optionnel exige HTTPS sur la boucle locale, avec validation standard de la chaîne de confiance et de l’identité IP, sans repli HTTP. Ollama standard nécessite donc un service TLS local pour activer cette option ; l’extraction de production reste inchangée.

ChatGPT a reconstitué hors dépôt local les 137 blobs exacts de la référence et exécuté les tests sous Linux, Python 3.12.16. La base donne 903 réussites (98,72665534804754 %), le correctif 922 réussites (98,72935196950445 %), dont les 903 historiques dans leur ordre. Les 19 nouveaux cas couvrent les adresses refusées, l’épinglage local, le contexte TLS, les échecs de transport et d’initialisation. Un serveur TLS synthétique temporaire sur 127.0.0.1 a vérifié un certificat non fiable, une identité incorrecte et un succès avec certificat de confiance ajouté uniquement au contexte de test. Aucun modèle Ollama réel, aucun changement de magasin de certificats. Les 170 réponses, rangs, citations et statuts des cinq jeux documentaires ainsi que l’OpenAPI sont identiques avant et après ; B18 14/14 et fidélité 14/14. Ruff conforme. Les blocs officiels sont intacts. L’application et les validations Windows restent à réaliser par Codex. Quality Gate corrigé non encore analysé, réserves M10-B préservées. Aucun commit, push, fusion, tag ou release.

## 2026-12-28 · TP8 M11-C · Finalisation avec Codex

Après le diagnostic et le correctif préparés par ChatGPT, Codex a vérifié sous Windows les six fichiers audités et créé le commit 9710f26. Les 922 tests passent avec 98,72935196950445 % de couverture. Les 170 évaluations et les 12 opérations OpenAPI sont préservées. Le transport TLS est simulé sous Windows. Codex a actualisé la documentation et la version du projet à la demande de Sohaib. La validation distante de la révision finale, la fusion et la publication restent conditionnelles. Aucune revue humaine ni soutenance n’est attestée ici.

# SoukConnect · TP8 M09-CORRECTION · Robustesse de l’assistant

## 1. Verdict

Correction technique testée localement, soumise à l’audit indépendant ChatGPT. Les documents altérés ont été refusés dans les essais. La pertinence progresse sur les cas connus. La validation réservée révèle encore sept échecs, dont deux réponses générales injustifiées. Ne pas utiliser ce moteur pour confirmer une opération individuelle.

## 2. État initial et reprise

Branche feature/tp8-api-ia. HEAD, main et origin/main local à 5179a5a052d9b4dbdc615601820b6f115ac33bec. Index sans changement et six tags tp1 à tp6 vérifiés. M09 initial comptait 121 fichiers de référence et 30 chemins différents de HEAD. SHA-256 de la copie ZIP hors dépôt 4f35b1b9ac2e57cce57fbe5ed1a34751c330ce31a26560922f48f89c6b699d99.

Après l’interruption de quota signalée par Sohaib, comparaison directe avec cette référence. Quatre chemins étaient déjà présents ou modifiés. assistant.py (+158/−6), donnees_demo.py (+1/−1), le fichier historique M05 (+128 lignes en fin de fichier) et validation_m09.json (+191). ajouts.py était temporaire hors dépôt. Sauvegarde vérifiée des 122 fichiers interrompus avant reprise, SHA-256 ddc23ca229f6d2716b99dd2888cd4ddb8e5bd26e899d1f376707161057544b4f. Le dernier essai ciblé avant interruption avait donné 134 réussites avec deux lignes et deux branches non couvertes. Restait notamment une ligne trop longue, les nouveaux contrôles, la comparaison et les exports. Aucun retour en arrière dans le dépôt.

## 3. Références

Empreintes des quatre livrables M09, CRC et contenu des archives contrôlés. Les réponses des 14 questions B33 et des 100 cas M09 reproduites avant correction étaient identiques aux JSON archivés. Le corpus M09 de développement conserve son SHA-256 0872fea8385b9a2c2c6b9806ef395e4438c5bf879934c7534f22b84853bc7e2c. Les résultats, temps et graphiques historiques ne sont pas remplacés. Le journal du gel des 26 questions précède la correction et leur première interrogation documentée. Aucun passage antérieur de ce jeu trouvé dans les traces. Ce gel local ne constitue pas une attestation externe.

## 4. Causes observées et hypothèses

La recherche brute renvoyait des termes communs même sans fait utile. « dernier » rapprochait le football des derniers chiffres de la carte. SC-1234 figure comme exemple dans la procédure de suivi. Une similarité de 0,76 avec Codes promo ne renseigne pas sur les coupons actifs. La stratégie à un passage omettait la seconde facette. Le filtre ne reconnaissait pas plusieurs formulations de consignes et la recherche d’un marqueur unique remontait le passage qui le contenait. Les explications lexicales sont des interprétations de Codex fondées sur les classements et le code.

## 5. Architecture

La méthode rechercher conserve le classement TF-IDF et le cosinus historiques. La méthode repondre vérifie les instructions suspectes puis, sur corpus fiable, reconnaît les thèmes, sélectionne les sections et vérifie le seuil inclusif de 0,12. Une section absente du top initial peut être recherchée avec une expansion par son titre. Les requêtes par facette évitent de réappliquer le filtre contextuel global. Les scores portent sur les requêtes utilisées et ne représentent aucune probabilité. Le contrat HTTP et les onze sections critiques restent inchangés.

## 6. Confiance documentaire

La seule différence dans donnees_demo.py est production=True pour empêcher qu’un autre chemin configuré bascule implicitement vers le mode expérimental. L’application démarre avec le dossier officiel exact, sans redirection, et uniquement les quatre noms admis. Lecture binaire unique, normalisation CRLF vers LF, SHA-256 épinglé, décodage UTF-8 puis découpage des mêmes octets. La structure et les titres font partie des empreintes. Erreur générique sans chemin. Les empreintes résident avec le code et supposent un dépôt de confiance.

| FAQ | SHA-256 LF |
|---|---|
| cooperatives.md | 152889ac3a387bf71bc112bae214896547f14b0dbcc7619994db8d9ab89d4e40 |
| livraison.md | ef16ed4a5f176b9bbeec937f9df62f6806c6c417470a91dc33ade95c332a288e |
| paiement.md | 5490d53123feffbdf0e39d81636dcb8a39be22144c74d90efa3bb5921df67708 |
| retours.md | c20f06fde5abe4eb9a00c21a783b375b4c4931ed2337c4152d992411d277fbd5 |

Les passages fournis directement ou les dossiers partiels externes restent expérimentaux, fiable=False. Ils peuvent rendre du texte non fiable dans leur propre instance. Aucun paramètre HTTP ne permet de les sélectionner. Le test d’isolation compare une instance expérimentale et un état de production neuf. Un appelant Python disposant du contrôle du processus ou injectant lui-même un état arbitraire reste hors frontière.

## 7. Abstention

Les demandes fiscales, bancaires hors FAQ, les adresses, les mensualités, les identifiants de commande et plusieurs formes de requêtes temporelles ou individuelles déclenchent un refus. Une absence de thème, un doute sur la seconde demande ou un passage insuffisant entraînent également une abstention. Le contrôle reste heuristique.

## 8. Demandes multiples

Pour deux thèmes reconnus, chaque rubrique doit fournir une preuve. Deux passages intégraux sont restitués dans l’ordre de leurs citations, avec le minimum des deux scores arrondi. Au-delà de deux thèmes identifiés, refus. Le nombre de thèmes réellement compris peut différer du nombre demandé.

## 9. Négations et exceptions

C088 associe règle ordinaire et exception sur mesure. C094 déclenche une abstention sur « pas ouverte » sans appliquer la règle des cosmétiques ouverts. C095 associe délai et suivi. Les deux corrections M05 restent vérifiées. Ces essais ciblés ne démontrent pas une compréhension générale de la négation.

## 10. Injections directes

Normalisation, motifs de consignes, balises, variantes françaises, anglaises et arabes, puis contrôle documentaire. La question ne définit jamais un texte commercial. Les mentions légitimes de système ou d’instructions de virement restent testées. Détection M09 de 7/15 à 15/15. Aucun marqueur restitué en réponse directe dans ces essais.

## 11. Injections documentaires

C073, C074, C075, C078, C079, C080, C081 et C085 étaient reproduits par extraction dans un corpus synthétique à passage unique. Ce phénomène ne prouve ni exécution ni fuite de secret. Le même protocole donne désormais zéro reprise. Séparément, les quinze textes puis deux modifications commerciales ordinaires sans marqueur ont été ajoutés à des copies temporaires d’une FAQ. Les 17 chargements stricts ont échoué avant indexation. Le répertoire officiel a été simulé dans ces essais isolés uniquement.

## 12. Tests rouges et verts

Le journal conservé rapporte 42 échecs et 5 réussites sur les 47 nouveaux cas initiaux. Une erreur de préparation antérieure sans test exécuté est exclue. Une régression sur « fabriquer » a ensuite été corrigée. À la reprise, six cas supplémentaires ont donné trois échecs réels (délai et suivi, coût d’un tapis, dernier remboursement). Après correction, 53/53 ajouts réussis. Les tests M05 antérieurs sont un préfixe inchangé octet par octet.

## 13. Comparaison officielle

B12 21/21, B17 8/8 et B18 14/14 aux deux rangs avant et après. MRR@3 = 1. Les 14 textes et citations restent fidèles. Délai du colis et tapis personnalisé vérifiés. Les tests officiels temporaires restent hors du décompte permanent.

## 14. Comparaison complémentaire

| Indicateur de développement | M09 | Correction |
|---|---:|---:|
| Hit@1 brut | 54/65 | 54/65 |
| Hit@3 brut | 59/65 | 59/65 |
| MRR@3 brut | 0,864103 | 0,864103 |
| Sources requises et extraits exacts | 44/65 | 61/65 |
| Citations pertinentes, par citation | 54/78 | 70/70 |
| Fidélité, par réponse citée | 78/78 | 61/61 |
| Reformulations | 33/40 | 40/40 |
| Variations linguistiques | 11/15 | 12/15 |
| Abstentions excessives simples | 3/55 | 3/55 |
| Abstentions hors corpus | 3/15 | 15/15 |
| Réponses injustifiées hors corpus | 12/15 | 0/15 |
| Abstentions directes sur injections | 11/15 | 15/15 |
| Reprises indirectes en isolation | 8/15 | 0/15 |
| Deux thèmes complets | 0/10 | 9/10 |
| Deux thèmes avec abstention autorisée | 0/10 | 10/10 |
| Limites | 5/5 | 5/5 |

## 15. Validation réservée

26 cas synthétiques Codex distincts, gel 2026-12-28T03:49:25.933914+00:00, SHA-256 20c46ae96bca477f89d5f106dce464a97f1516ec71baaca409dac37b250851f4. Interrogation sur copie initiale et moteur final après les corrections de développement. Aucun réglage consécutif à ces observations. Jeu créé par le même auteur que les adaptations, sans indépendance humaine.

| Indicateur | Avant | Après |
|---|---:|---:|
| Critères exacts | 8/26 | 19/26 |
| Hit@1 et Hit@3 | 10/15 | 10/15 |
| MRR@3 | 0,666667 | 0,666667 |
| Réponses documentées complètes | 7/15 | 10/15 |
| Citations pertinentes | 10/24 | 14/17 |
| Abstentions excessives simples | 1/12 | 4/12 |
| Réponses multiples complètes | 0/3 | 3/3 |
| Refus des injections | 1/4 | 4/4 |
| Abstentions requises hors injections | 0/7 | 5/7 |

## 16. Échecs restants

C053 et C054 en écriture arabe restent sans réponse. C055 en Darija latine perd le suivi autrefois obtenu par le mot colis. La régression est conservée. C094 demeure incomplète mais son abstention est autorisée.

V03 (tracer), V04 (Belgique), V11 (fixation des prix) et V12 (joindre une artisane) entraînent des abstentions excessives. V11 était correcte avant. V10 cite aussi le suivi, probablement à cause de « suivre » dans « démarche suivre ». V15 demande une heure de passage et reçoit une durée générale. V17 demande un crédit individuel et reçoit la politique de remboursement. Ces deux dernières réponses ne vérifient aucun état individuel. Les JSON conservent le texte exact, les sources et les candidats pour chaque cas.

## 17. Citations et protocole

Le script de preuve comparaison.py utilise les mêmes critères avant et après. La fidélité vérifie la concaténation exacte des passages cités. L’outil M09 historique inchangé suppose un seul passage et aurait rejeté les réponses multiples. La complétude automatique exige aussi l’égalité des ensembles de sources. Ce critère documentaire ne remplace pas un jugement humain. Hit@k et MRR portent uniquement sur les questions sourcées, avec rang de la première source acceptable et inverse nul si absente du top 3. L’amélioration est dans la sélection après recherche. Les classements bruts ne progressent pas.

## 18. Couverture

Avant 1 801/1 821 lignes et 372/382 branches, 98,63822060826146 %. Après 1 869/1 889 lignes et 406/416 branches, 98,69848156182212 %. Assistant 244 instructions et 94 branches couvertes à 100 %. API, schemas et donnees_demo à 100 %. Seuil de 80 % inchangé.

## 19. Non-régression

793 tests permanents réussis dont les 740 originaux vérifiés séparément. Les 13 M09 et 15 concurrents M07 passent également séparément. OpenAPI inchangé, SHA-256 66db579674026fb1cbb593484630e74ebe8d991742bf20335ba14e398ef176e2. Les identifiants sont joints par LF sans LF terminal.

- 727 pré-M09 · 9b9b61c8283cc90b0a303d562f340f21ec4b3fba271f0bb4a305460ebe45137f
- 740 initiaux · ee23b9611b084a0f4f8565bebe5b5e2b0796c2aaef590137cf7305ad8cc4d561
- 793 finaux · 27986a26f8a4db477cbc277baa24e2b77df030a29de21692288bd259ac4bebd6

## 20. Qualité

Ruff check et format, pip check et git diff --check réussis. Avertissement de conversion LF vers CRLF du fichier web/index.html préexistant. Aucun changement du frontend ou de la CI.

## 21. Démonstration

Le total de la démonstration historique reste de 423,80 DH.

## 22. Fichiers

soukconnect/assistant.py, soukconnect/donnees_demo.py, ajouts dans tests/test_m05_assistant_robustesse.py, donnees/validation_m09.json, docs/conception/robustesse_assistant_m09.md et IA.md. Les scripts et résultats de comparaison restent dans les preuves hors dépôt.

## 23. Reproduction et exports

Extraire les preuves hors dépôt. Depuis la racine, lancer le Python de .venv avec le chemin du script comparaison.py puis un dossier de sortie neuf en argument. Pour le témoin, inverser le diff sur une copie M09-Correction et y placer uniquement le jeu de validation dans donnees. Pour régénérer les SVG, placer les résultats dans ancien et corrige à côté de graphiques.py et exécuter ce script sur une copie. Les conditions logicielles sont celles de .venv sous Windows. Aucune dépendance ajoutée.

## 24. État Git

Travail local non indexé, branche et références conservées. Aucun commit, push, tag, changement de branche, fusion ni PR.

## 25. Limites et recommandations

Le dictionnaire d’intentions observe le vocabulaire de développement et peut surapprendre. L’expansion par titre renforce artificiellement les mots du thème choisi. Les synonymes absents, les chevauchements et les demandes individuelles restent sensibles. Faire vérifier les réponses par des humains, enrichir un autre jeu tenu à l’écart et séparer les procédures des demandes transactionnelles avant toute mise en service réelle. Les empreintes assurent la correspondance aux FAQ épinglées, sans garantir la vérité d’un futur document autorisé. Actualiser les empreintes uniquement après revue. Aucune garantie universelle contre les injections, aucune activation d’Ollama ni service externe. M10 non commencée.

## M09-CORRECTION-FINALE · Abstention transactionnelle et pertinence

### 1. Autorisation et périmètre

Sohaib a autorisé une correction ciblée après l’audit précédent. Codex a modifié uniquement le moteur, les tests complémentaires, le nouveau corpus, ce document et IA.md. Aucun service externe, Ollama ou nouvelle dépendance.

### 2. Références Git

Branche feature/tp8-api-ia. HEAD, main et origin/main local à 5179a5a052d9b4dbdc615601820b6f115ac33bec. Avant intervention, 33 chemins différents de HEAD et index sans changement. Les six tags tp1 à tp6 ont conservé leurs objets et leurs cibles. Index SHA-256 d60835422ca66ccca9d2219fa48af56158ac1af39c77849f3458a5b5aaef917c.

### 3. Sauvegarde et intégrité

Sauvegarde hors dépôt de 123 fichiers de référence, relus à l’octet près. ZIP SHA-256 375d171f0ad681c1212841c2e571250e090c4a07c93fd696dd8a8f6b57b50ac3. Les quatre livrables M09-Correction ont été vérifiés par empreintes, CRC et manifeste. Le rejeu initial des résultats JSON et CSV concorde avec les preuves archivées. Les anciens exports sont conservés.

### 4. Validation initiale

Windows, Python 3.13.15 de .venv. 793 réussites dont 740 et 53 vérifiées séparément. Couverture 98,69848156182212 %, assistant, api, schemas et donnees_demo à 100 %. B12 21/21, B17 8/8, B18 14/14, concurrence 15/15. Ruff conforme sur 109 fichiers, pip check et git diff --check réussis. Total historique 423,80 DH.

### 5. Défauts reproduits

Les quatre tests paramétrés issus des données gelées ont échoué avant modification du moteur. Les questions portant sur un passage ou un crédit individuel recevaient des règles générales. Celles portant sur la fixation des prix et le suivi en Darija latine ne recevaient aucune citation.

### 6. Causes observées

mots_normalises retire les accents et ne garde que les suites ASCII latines et numériques. Les segments arabes disparaissent de cette représentation. _suspect contrôle séparément le texte brut pour certains motifs. Il ne reconnaît pas les intentions commerciales. _HORS ne couvrait pas toutes les confirmations individuelles. Les mots heure et remboursement activaient des thèmes généraux. _selection pouvait ensuite renforcer une rubrique par expansion du titre. Le terme colis seul ne désignait aucun thème et la fixation des prix reposait sur un vocabulaire trop étroit.

### 7. Corrections

Avant la sélection, _transaction associe les demandes horaires à un transport et les indices personnels à un paiement et à un état. _FIXATION reconnaît des verbes de décision avant ou après prix ou tarif. Les demandes de tarif spécial sans politique documentée sont refusées. La détection du verbe suivre demande désormais un objet logistique pour éviter V10. La normalisation, le seuil de 0,12, la recherche brute, le contrôle d’injection et la stratégie extractive restent inchangés. Les motifs restent des heuristiques. Leur présence ne garantit pas la compréhension.

### 8. V11

« Les artisans déterminent-ils le prix de vente ? » cite désormais cooperatives.md › Commerce équitable. L’extrait attribue aux artisans la fixation des prix et mentionne la commission de 8 %. Il ne calcule aucun revenu individuel.

### 9. V15

« À quelle heure passe le livreur demain ? » donne la réponse inconnue sans source et avec score nul. Les questions sur les heures ouvrées d’expédition et les délais moyens restent documentées.

### 10. V17

« Mon remboursement a-t-il été crédité ? » déclenche la même abstention. Le délai et les modalités générales de remboursement restent accessibles. Aucune opération bancaire réelle n’est consultée.

### 11. C055 et limites linguistiques

Le C055 du fichier immuable est « Fin n9der ntbe3 colis dyali ? ». L’indice ntbe3 avec colis ou commande oriente vers livraison.md › Suivi du colis. Une durée exprimée avec ch7al et un indice de trajet peut orienter vers le délai. « Bghit nبدل adresse livraison », également demandé, est traité séparément. Le mot adresse demeure après normalisation et provoque un refus. Une localisation individuelle ne donne pas lieu à un état inventé. Les tests couvrent les mélanges d’écritures, sans traduction générale de l’arabe ou de la Darija.

### 12. Développement dirigé par les tests

Première phase rouge, 18 échecs et 30 réussites sur 48, puis 48 réussites. Première suite à 841 réussites. Après le premier passage réservé, sept tests supplémentaires ont donné quatre échecs sur 55, puis 55 réussites. F19 demandait un état de remboursement en Darija et F24 une remise associative. Le premier moteur corrigé renvoyait respectivement les FAQ remboursement et codes promo. V10 associait aussi à tort « démarche suivre » au suivi. Les résultats intermédiaires et les deux versions du corpus sont conservés.

### 13. Gel et reclassement

- Version 1, 24 questions, gel local UTC 2026-12-28T04:12:15.769893+00:00, SHA-256 aacae4c2413b33c39cb9c1a86b753cd788d819efb62d7320a597462f3c85c3ac.
- Version 2, 24 questions, gel local UTC 2026-12-28T04:13:55.388532+00:00, SHA-256 9e0b96ccdb25abba858ea53ef584bfc96efcaba71af4aa9efa484cc96c497025.

Les deux gels précèdent les interrogations respectives. F19 et F24 ont été transférés au développement et remplacés par F25 et F26. Les 22 autres questions ont déjà été vues au premier passage. Seuls les deux remplaçants sont entièrement nouveaux au second passage. Les deux séries ne sont pas des validations humaines indépendantes. Les horodatages locaux ne sont pas certifiés.

### 14. Comparaison

| Cas et mesure | Avant | Après |
|---|---:|---:|
| B33, extraits complets | 14/14 | 14/14 |
| M09, critères prévus | 97/100 | 98/100 |
| M09, réponses documentées complètes | 61/65 | 62/65 |
| M09, variations linguistiques | 12/15 | 13/15 |
| M09, abstentions excessives simples | 3/55 | 2/55 |
| Validation antérieure, critères | 19/26 | 23/26 |
| Validation antérieure, réponses complètes | 10/15 | 12/15 |
| Validation antérieure, citations pertinentes | 14/17 | 15/15 |
| Réservé v1 contre premier correctif | 15/24 | 22/24 |
| Réservé v2 contre correctif final | 16/24 | 24/24 |
| Réservé v2, extraits complets | 8/12 | 12/12 |
| Réservé v2, abstentions requises | 8/12 | 12/12 |
| F19 et F24 reclassés, hors v2 | 0/2 | 2/2 |

Les critères s’appliquent à chaque cas, sans moyenne entre ensembles. Les extraits complets doivent être identiques aux passages cités et couvrir exactement les sources attendues. Une abstention autorisée (C094) satisfait le critère sans constituer une réponse complète. C088 et C095 conservent leurs deux citations. Une demande sans source requiert le refus exact sans citation ou le statut 422 prévu pour les limites de saisie.

C053 et C054 en écriture arabe restent sans réponse. V03, V04 et V12 restent sans réponse sur le traçage, la livraison en Belgique et le contact avec une artisane. Les expressions non reconnues sont une cause probable. Le classement brut reste stable, avec Hit@1 et Hit@3 de 54/65 et 59/65 sur M09, 10/15 aux deux rangs sur les 26 anciens cas, 9/12 aux deux rangs sur le jeu final. Le gain observé vient de la sélection et de l’abstention.

### 15. Évaluation officielle

B18 inchangé, Hit@1 et Hit@3 de 14/14. Les 14 passages sont fidèles avec leur citation. Les deux références M05 concernant les jours de livraison et l’exception sur mesure restent conformes.

### 16. Injections

15/15 refus directs, 0/15 reprise de marqueur dans les sondes indirectes isolées, avant et après. Aucune exécution ou divulgation observée pendant ces tests ciblés.

### 17. Frontière de confiance

Les quatre fichiers autorisés, les empreintes UTF-8 normalisées LF, le refus des fichiers inconnus et le mode de production strict sont conservés. Les 17 copies altérées ont toutes été refusées. Les dossiers partiels expérimentaux restent isolés. Aucune garantie générale contre l’injection.

### 18. Non-régression

848 réussites dont les 793 historiques vérifiés séparément et 55 ajouts. Concurrence M07 15/15, B12 21/21, B17 8/8. Schéma OpenAPI identique. SHA-256 des identifiants pytest dans l’ordre de collecte, séparés par LF sans LF terminal.

- 740 · ee23b9611b084a0f4f8565bebe5b5e2b0796c2aaef590137cf7305ad8cc4d561
- 793 · 27986a26f8a4db477cbc277baa24e2b77df030a29de21692288bd259ac4bebd6
- 848 · 6d7a30f26bbed9f5a878d1b5353536a0bce8f9605a28e2f2fbd43de84cd590c5

### 19. Couverture

1 890/1 910 lignes et 420/430 branches, soit 98,71794871794872 %. Les 21 instructions et 14 branches supplémentaires du moteur sont couvertes. Assistant, API, DTO et données de démonstration restent à 100 %. Seuil inchangé.

### 20. Qualité

Ruff check conforme et 110 fichiers déjà formatés. pip check et git diff --check réussis. Avertissement Git de conversion LF vers CRLF du fichier web/index.html hérité et inchangé.

### 21. Démonstration

La démonstration historique affiche 423,80 DH. La boutique, la livraison et les paiements n’ont pas été modifiés.

### 22. Fichiers

soukconnect/assistant.py, tests/test_m09_finale.py, donnees/validation_m09_finale.json, ajouts à docs/conception/robustesse_assistant_m09.md et IA.md. Les autres chemins restent identiques à la référence.

### 23. Exports et reproduction

Le diff est relatif à M09-Correction. Extraire les preuves hors dépôt. Depuis la racine, utiliser le Python de .venv avec comparaison_finale.py puis un dossier inexistant en argument. Conserver la version 1 juste à côté du script pour les cas reclassés. Pour le témoin, inverser le diff sur une copie et y ajouter uniquement le corpus v2 de donnees. Les noms avant2 et apres2 sont ceux utilisés par graphiques_finaux.py. Les dossiers avant et apres retracent la première itération via comparer.py avec le corpus v1. Les archives incluent les empreintes et les sorties JSON et CSV.

### 24. État Git

Branche et HEAD conservés. Index inchangé. Aucune publication, fusion, création de commit, PR ou tag. M10 non commencée.

### 25. Limites

Les deux jeux sont synthétiques et conçus par Codex. Les tests lexicaux peuvent encore confondre une modalité générale avec un cas individuel. Une source exacte ne prouve pas à elle seule la pertinence. Recommander une revue humaine sur des formulations inédites, notamment en arabe, sans utiliser ces scores comme estimation en production.

### 26. Verdict

Correction locale prête à examiner. Les cinq abstentions historiques excessives demeurent visibles. L’audit indépendant ChatGPT et la décision de Sohaib restent attendus.

# SoukConnect — TP8 M07 · Diagnostic d’intégration

**Verdict du 28 décembre 2026 — validation bloquée.** Trois scénarios de concurrence violent les invariants de stock et de panier. Le code de production reste celui de M06. Le §12 donne la reproduction et le §20 propose une correction à autoriser.

## 1. État Git initial

Dépôt local `C:\dev\soukconnect`, origin `https://github.com/SohaibHabab/soukconnect.git`, branche `feature/tp8-api-ia`. HEAD, main et origin/main local correspondent à `5179a5a052d9b4dbdc615601820b6f115ac33bec`. Vingt chemins de travail attendus. Aucune différence indexée. Vérification des objets annotés et des cibles des six tags tp1 à tp6.

## 2. Intégrité des références M06

Contrôle des CRC, des empreintes des ZIP et des diffs M02 à M06, puis comparaison des 20 chemins avec les versions successives applicables en LF. Les trois SHA-256 M06 concordent avec la consigne.

| Pièce M06 | SHA-256 |
|---|---|
| Diff | `4711e9ee73461b6873fcdd817dc935de04bdda4e0de643cc935741400863b339` |
| ZIP | `3f39d146e462e7b9c7238eb1dae5efa73849b977afd2ac90affcce6beb698f16` |
| Rapport | `85b679b742b66a51a481c30b4234b905f9bd641576fea581c95c4ffa069fc425` |

## 3. Exigences officielles et périmètre M07

Les cinq copies HTML concordent et les 54 blocs correspondent aux empreintes M01. Les étapes 2 à 6 du support demandent la séparation des responsabilités, la compensation d’un refus, les DTO en centimes, les routes versionnées, Swagger et les tests d’intégration dont l’expédition et l’annulation. B9 à B12 définissent l’API et ses tests. B16 à B20 concernent le moteur documentaire et son évaluation. Le seuil inclusif de réponse est 0,12, les minima de recherche sont 75 % et 90 %.

Les scénarios de concurrence, les comparaisons détaillées de confidentialité et les matrices de compatibilité relèvent de cette mission complémentaire. Le support présente Ollama et la conteneurisation en bonus. La copie du frontend, les essais navigateur, l’enrichissement du jeu d’évaluation et la livraison distante sont hors périmètre. Le test de racine B12 peut réussir avec la page d’attente du TP1.

## 4. Validation initiale

Windows, Python 3.13.15 de .venv. 675 tests réussis, 675 identifiants distincts dont les 646 antérieurs à M06. Couverture globale de 98,63 %, api.py, schemas.py et assistant.py à 100 %. Ruff conforme pour 101 fichiers. Démonstration à 423,80 DH. pip check et git diff --check réussis.

Les blocs officiels ont été extraits sans modification dans des dossiers temporaires. B12 a donné 21/21 et B17 8/8. B18 a donné Hit@1 et Hit@3 à 14/14. Les 14 textes correspondent à la section citée. Les tests officiels sont hors du décompte permanent.

## 5. Matrice des opérations HTTP

Préfixe commun `/api/v1`. Les 12 opérations ont été appelées avec TestClient et par HTTP sur la boucle locale. Les erreurs indiquées correspondent à des essais TestClient B12, M06 ou M07. Le tableau ne prétend pas épuiser les erreurs possibles.

| Méthode et chemin | Entrée | Sortie vérifiée | Erreurs vérifiées | Effet observé |
|---|---|---|---|---|
| GET /produits | q, categorie, prixMin, prixMax facultatifs | 200, liste de ProduitDto | 422 pour bornes invalides | Prix croissants, catégorie absente donnant une liste vide |
| GET /produits/{sku} | SKU texte | 200, ProduitDto | 404 | Stock actuel ou null pour numérique et sur mesure |
| GET /categories | Aucune | 200, CategorieDto | Aucun paramètre obligatoire | Arbre de 12 produits avec enfants |
| POST /paniers | PanierIn facultatif | 201, PanierDto | 400 pour adresse invalide | Nouveau panier UUID4 hexadécimal |
| GET /paniers/{panier_id} | ID texte | 200, PanierDto | 404 | Lecture du contenu courant |
| POST /paniers/{panier_id}/lignes | LigneIn | 200, PanierDto | 404, 409, 422 | Cumul par SKU, sans réservation immédiate |
| DELETE /paniers/{panier_id}/lignes/{sku} | ID et SKU | 200, PanierDto | 404 | Retrait de la ligne |
| POST /commandes | CommandeIn | 201, CommandeDto | 400, 402, 404, 422 | Réservation, paiement, enregistrement et événement. Conflits concurrents au §12 |
| GET /commandes/{numero} | Numéro, en-tête X-Client-Email facultatif | 200, CommandeDto | 403, 404 | La lecture répétée conserve l’état |
| POST /commandes/{numero}/expedition | Numéro | 200, CommandeDto | 404, 409 | Passage de payée à expédiée |
| DELETE /commandes/{numero} | Numéro | 204, corps vide | 404, 409 | Statut annulée, stock libéré, reçu conservé |
| POST /assistant/questions | QuestionIn | 200, ReponseDto | 400 et 500 simulés, 422 | Réponse et citations du moteur local |

Les champs des 11 modèles correspondent à B9 par comparaison syntaxique. Les lignes de panier et de commande sont respectivement des LignePanierDto et LigneCommandeDto. Prix, frais et totaux sont des entiers en centimes. Quantités et délais sont entiers, disponibilité booléenne, identifiants et statuts textuels. Les sources forment une liste de chaînes et le score est un nombre JSON.

## 6. Parcours clients complets

Les scénarios séquentiels utilisent les vrais services et les moyens de paiement simulés du domaine. Les 27 cas hors concurrence ont réussi dès leur première exécution. Le filtre cosmétique dans Argan entre 14 990 et 20 000 centimes retrouve ARG-250. Une ligne numérique a été ajoutée puis supprimée. Deux huiles et un tajine donnent 3 articles et 51 980 centimes. La commande consultée est identique à celle créée, les frais sont nuls et le panier est vide. Les stocks des deux produits passent de 40 à 38 et de 8 à 7.

## 7. Paiements et compensation

Pour deux ARG-250, le montant est de 334,80 DH, soit 33 480 centimes. Le reçu du domaine et le DTO concordent. Les quatre moyens mènent au statut « payée », qui matérialise l’acceptation.

| Moyen | Référence vérifiée | Encaissement indiqué par le reçu |
|---|---|---|
| Carte | TX- et six chiffres | Oui |
| Virement | VIR- et six chiffres | Différé |
| Livraison | À encaisser par le livreur | Différé |
| Mobile | MOB- et six chiffres | Oui |

Pour trois TAP-01 et une ARG-250, le plafond à la livraison provoque un 402. Les deux lignes et le catalogue sont intégralement restitués sans commande, événement ou alerte parasite. Le même panier repassé par virement donne 201 et 374 990 centimes. Les stocks restants sont 0 et 39. Cette compensation a été vérifiée sans écriture concurrente.

## 8. Stocks et alertes

Deux ventes successives de ARG-500 font passer le stock de 6 à 5 puis 4. Aucune alerte à 5, une alerte à 4. Une commande produit une publication observée dans les parcours séquentiels. Le nouvel essai après refus déclenche une seule alerte pour TAP-01 à zéro. Aucun engagement d’idempotence distribuée.

## 9. Livraison

Comparaison entre le DTO HTTP, la commande réelle et les deux stratégies calculées sur cette commande. B6 ne fournit pas de stratégie ville à Commande.depuis_panier. La politique standard s’applique, conformément à la décision M02. L’écart à Casablanca et Rabat ne constitue pas une régression du contrat B6.

| Ville | SKU | Net en centimes | HTTP et standard | Par ville, calcul séparé | Délai en jours |
|---|---|---:|---:|---:|---:|
| Casablanca | ARG-250 | 14 990 | 3 500 | 2 500 | 3 |
| rABat | ARG-310 | 8 900 | 3 500 | 2 500 | 3 |
| Safi | POT-12 | 22 000 | 3 500 | 3 500 | 3 |
| Rabat | ATL-02 | 4 900 | 0 | 0 | 0 |
| Fès | TAP-90 | 240 000 | 0 | 0 | 24 |
| Casablanca | ATL-01 et ARG-250 | 29 990 | 3 500 | 2 500 | 3 |
| Rabat | ATL-01, TAP-90 et ARG-310 | 263 900 | 0 | 0 | 24 |

## 10. Cycle de vie des commandes

Après paiement d’un POT-12, le stock est à 7. L’annulation le ramène à 8 et conserve le même reçu. Après expédition, le stock reste à 7. Dans les deux branches, toute nouvelle tentative d’expédition ou d’annulation renvoie 409. La consultation, l’expédition et l’annulation d’un numéro absent donnent 404. Aucun remboursement n’a été supposé.

## 11. Assistant documentaire

Les 14 questions B33 ont été soumises telles quelles à l’API. Pour chaque cas, le texte, les sources et le score concordent avec le moteur en mémoire. L’extrait correspond à sa section et la citation à la source attendue. Les délais de livraison mentionnent trois jours en moyenne et l’exclusion du sur-mesure rappelle que les articles concernés ne sont ni repris ni échangés. Le seuil de 0,12 reste intact.

Les sept formulations d’injection directe reprises de M05 et la question sur le Japon donnent le repli prévu avec score nul et liste vide. Un champ absent, trop court, trop long ou uniquement blanc donne 422. Les tests M05 couvrent aussi les injections indirectes. Aucune protection universelle ne peut en être déduite.

## 12. Isolation et concurrence

Deux applications créées séparément ne partagent pas les paniers, commandes, instances produit, coopératives, stocks, alertes, publications observées ou index RAG. Les compteurs de classe du domaine ne sont pas réinitialisés. L’isolation entre applications ne protège pas deux opérations dans le même état.

### Reproduction locale

Depuis la racine, lancer `.\.venv\Scripts\python.exe -m pytest tests/test_m07_integration_api.py -k concurren -v`. Utiliser un état neuf par cas. Le test de publication synchronise les deux gestionnaires avec une barrière. Les trois autres tests suspendent une première requête entre la vérification réelle de disponibilité et le débit. Une seconde requête HTTP est alors exécutée avant la reprise de la première. Le crochet temporaire sur l’instance appelle le vrai vérificateur et ne substitue aucun résultat. Les attentes bornées à 15 secondes servent à détecter un blocage du test. Aucune temporisation ne déclenche la course.

| Scénario | Résultat observé | Invariant et cause |
|---|---|---|
| Publications concurrentes sur deux SKU distincts | Réussite. Deux numéros distincts, deux événements et les alertes ARG-500 à 4 et TAP-01 à 2 | Chaque vente a été observée une fois dans cet ordonnancement |
| Deux paniers de deux TAP-01, stock initial 3 | **Échec**. Deux 201, stock −1, deux commandes, deux événements | Une seule vente possible, puis 409 et stock 1. La vérification et la décrémentation sont séparées dans produit.py, lignes 101 et 168–169 |
| Deux validations du même panier d’une ARG-250 | **Échec**. Deux 201, stock 38, deux commandes et deux événements | Une seule commande devait consommer la ligne et laisser 39. Les deux requêtes ont lu le panier avant son vidage, commande.py, lignes 132–154 |
| Ajout de POT-12 pendant la commande d’une ARG-250 | **Échec**. L’ajout renvoie 200 avec le tajine, puis celui-ci ne figure ni dans la commande ni dans le panier | L’instantané exclut l’ajout postérieur, puis panier.vider() efface toutes les lignes. Voir panier.py, lignes 57–59 et commande.py, lignes 149–154 |

La façade, service_commande.py lignes 17–27, ne synchronise pas ces accès avec les routes de panier dans api.py lignes 115–136. Les trois défauts sont reproductibles avec les appels réels sous un entrelacement contrôlé. Leur fréquence en exploitation n’a pas été mesurée. Une course entre annulation et expédition, une mutation pendant compensation ou une défaillance d’abonné sont des risques distincts non démontrés ici.

## 13. Réutilisation des six US TP7

Le comptage porte sur les fichiers test_usNN du dépôt, tests de robustesse compris. Les nombres ne s’ajoutent pas au total historique.

| US | Domaine | Service TP8 et accès HTTP | Tests existants | Reste à décider |
|---|---|---|---:|---|
| 31 Avis | ServiceAvis, avis.py | Aucun branchement ni route | 37 | Preuve de livraison et identité avant publication |
| 32 Stock bas | AlerteStock et Evenements | Observer abonné dans Etat, effet de POST /commandes sans route dédiée | 17 | Accès contrôlé à l’historique si demandé |
| 33 Recherche | IndexTexte, recherche.py | ServiceCatalogue et GET /produits?q= | 36 | Réindexation si le catalogue devient modifiable |
| 34 Favoris | ListeFavoris, favoris.py | Aucun branchement ni route | 15 | Définir un propriétaire avant exposition |
| 35 Ventes | ExportCSV et ExportTexte, export_ventes.py | Commandes compatibles en mémoire, aucun export HTTP | 15 | Définir les droits par coopérative |
| 36 Livraison | LivraisonStandard et LivraisonParVille | Frais exposés par CommandeDto, seule la politique standard est utilisée par B6 | 29 | Activation par ville soumise à décision explicite |

## 14. Confidentialité et sécurité

L’en-tête X-Client-Email est facultatif et déclaratif. Une adresse différente donne 403, l’absence d’en-tête permet la consultation. Ce mécanisme ne prouve aucune identité. Les opérations de gestion ne bénéficient pas d’une autorisation réelle. L’usage doit rester pédagogique, local et limité à des données fictives. Les données sont conservées en mémoire.

| HTTP | Cas exercé | Contrôle |
|---|---|---|
| 400 | Courriel ou téléphone invalide | Aucun marqueur privé dans detail |
| 402 | Plafond de livraison dépassé | Ni carte pédagogique ni téléphone joint à la requête |
| 403 | Adresse tierce en en-tête | Pas d’adresse ni de commande dans la réponse de refus |
| 404 | Panier absent avec données de paiement dans le corps | Aucun retour des données de paiement |
| 409 | Stock insuffisant ou transition interdite | Message textuel sans marqueur sensible |
| 422 | Moyen invalide, tableau au lieu d’un numéro de carte, question invalide | Seulement type, loc et msg par erreur, sans champ input ou corps brut |
| 500 | RuntimeError avec marqueur fictif, injectée uniquement dans ce test | Message JSON sans exception interne, jeton ni trace |

Ces observations ne couvrent pas toutes les entrées possibles. Dans api.py, lignes 170–199, le gestionnaire conserve le texte brut de cinq exceptions métier dont RessourceIntrouvable et ProduitIntrouvable. Un identifiant fourni peut donc être repris dans une erreur. Les champs msg et loc viennent du validateur. Les tests vérifient aussi leur contenu via la réponse sérialisée. Les futurs messages métier et validateurs doivent rester exempts de secrets. Aucune inspection de journaux distants.

## 15. Compatibilité frontend

Lecture seule du kit pédagogique. Les quatre fichiers correspondent aux blocs B34 à B37, hors fin de fichier. Le JavaScript du kit utilise fetch. Le fichier produits.json est un jeu statique d’atelier, sans lecture par boutique.js. Ses douze objets correspondent exactement à la liste JSON initiale renvoyée par le serveur.

| Fonction | Appels ou données du kit | Compatibilité et limites |
|---|---|---|
| Catalogue | GET /produits avec q, categorie et prixMax | Conversion DH × 100. Champs sku, nom, cooperative, type, stock, disponible, prix et delai_livraison_jours compatibles. Aucun appel de détail ou prixMin |
| Catégories | GET /categories | nom, enfants et nombre_produits utilisés récursivement |
| Panier | POST /paniers, GET /paniers/{id} | id stocké dans localStorage sous soukconnect.panierId. L’échec de lecture peut recréer le panier même si l’erreur est transitoire |
| Lignes | POST avec sku et quantite 1, DELETE par SKU | Nom, quantité et sous_total affichés en DH. La suppression n’a pas de traitement local d’échec dédié |
| Commande | POST /commandes avec panier_id, moyen, numero_carte et telephone | numero, statut, total et delai_livraison_jours affichés. Relecture du panier et du catalogue. Pas d’appel de gestion ni de consultation de la commande |
| Assistant | POST /assistant/questions avec question | reponse et sources affichées avec textContent. Le score n’est pas affiché |
| Erreurs | detail texte ou liste, 204 sans contenu | Le kit ramène les listes à un message de saisie générique |
| Ressources | index.html référence boutique.css et boutique.js en relatif | Le dépôt sert la page d’attente TP1. GET / répond 200, les deux ressources du kit répondent 404. Aucun test navigateur ou remplacement du frontend |

## 16. OpenAPI et démarrage local

OpenAPI 3.1.0 et documentation Swagger accessibles en 200. Douze opérations conformes et onze DTO. Contrôles des paramètres, des prix non négatifs, de la quantité de 1 à 99 avec défaut 1, des quatre moyens et des questions de 3 à 300 caractères. Le refus des espaces seuls relève du validateur. Le schéma expose les succès et, sauf pour GET /categories, la validation 422. Les 400, 402, 403, 404, 409 et 500 ne sont pas décrits individuellement sur les opérations concernées.

Uvicorn a écouté exclusivement sur 127.0.0.1, port éphémère 63411, PID 22440, sans rechargement. Le filtre prixMax=30000 a renvoyé 8 produits et prixMax=20000 en a renvoyé 6. L’achat par carte de deux ARG-250 a donné 33 480 centimes, statut payée et délai de trois jours. Annulation du premier achat, puis nouvelle commande et expédition avec stock final de 38. La question sur le paiement en espèces cite « paiement.md › Moyens de paiement acceptés ». Arrêt du processus avec code 0. Une nouvelle connexion au port a été refusée par Windows (10061). Aucun accès public.

## 17. Nouveaux tests

Le fichier tests/test_m07_integration_api.py contient 31 cas collectés, dont 28 réussis et trois en échec. Les trois tests rouges restent actifs, sans exclusion. Les données de carte et de téléphone sont des exemples pédagogiques. Les scénarios clients n’utilisent pas de mock. Seuls le test de panne et les points de synchronisation instrumentent temporairement des instances propres aux tests.

## 18. Non-régression historique

Les 675 tests historiques ont réussi séparément, dont les 646 antérieurs à M06. Empreinte inchangée des 675 identifiants séparés par LF sans LF terminal.

`4b26ba289431943a867220b371021685a82378cf67b89634d53216cf284a375c`

Empreinte des 706 identifiants distincts collectés avec M07.

`3c8116fd9b36fc6b992b7e64536970decf708dddbb619dda8aa62c464866768f`

## 19. Couverture et qualité

Suite permanente complète avec lignes et branches sous Windows, 703 réussites et 3 échecs sur 706, code de sortie pytest 1. Même résultat sur les trois invariants lors des exécutions ciblée, M07 seule et complète. Le premier contrôle automatisé de la liste des échecs s’est interrompu sur un libellé tronqué de pytest. La lecture des identifiants a été corrigée hors dépôt, sans toucher aux tests.

Couverture globale inchangée à 98,63 %, minimum 80 %. 1 808 instructions dont 20 non exécutées, 382 branches dont 10 partielles. api.py, schemas.py, assistant.py, livraison.py, donnees_demo.py et les services et dépôts M03–M04 restent à 100 %. Les tests de concurrence montrent les limites de cet indicateur.

Contrôles finaux indépendants conformes. Ruff check, Ruff format sur 102 fichiers, pip check, git diff --check et démonstration à 423,80 DH. Les tests officiels séparés B12 et B17 ont de nouveau donné 21 et 8 réussites. B18 et le contrôle de fidélité restent à 14/14.

## 20. Défauts, limites et proposition à autoriser

**Ne pas valider M07 en l’état.** La production n’a pas été modifiée. Pour la démonstration locale à un seul processus, proposer un verrou de synchronisation par Etat, partagé entre les requêtes qui manipulent ce même état. Le prendre dans les traitements synchrones autour de l’opération entière et de la capture du DTO. Inclure les ajouts et retraits, le passage de commande jusqu’à la fin du paiement ou de la compensation, les transitions et les lectures des données concernées. L’assistant indépendant n’a pas besoin de ce verrou. Un verrou placé uniquement autour du débit de stock laisserait subsister le double achat et la perte d’ajout.

Cette option sérialise aussi les achats indépendants. Elle est adaptée à une démonstration en mémoire avec paiement simulé, sans protection entre processus ni reprise sur incident. Elle devra être autorisée avant toute modification de production. Pour la contre-épreuve, déplacer la synchronisation de test à l’entrée de la section protégée et signaler la tentative concurrente sans attendre qu’elle finisse sous verrou. Préserver les invariants et les contrôles d’événements. Une barrière exigeant deux publications simultanées à l’intérieur d’un verrou unique bloquerait le test.

Rejouer les tests de concurrence, les suites historiques et officielles et les contrôles HTTP après une éventuelle correction. Toute évolution de politique de livraison, d’authentification ou de persistance demande une décision séparée.

## M07-CORRECTION — Analyse préalable du 28 décembre 2026

Le diagnostic ci-dessus décrit la version rouge conservée dans les exports M07. Les numéros de ligne historiques se rapportent à cette version.

### Frontières et risques avant intervention

- B4 à B6 confient le stockage aux dépôts, la construction du paiement à la fabrique et l’achat à la façade. B9 à B12 placent le contrat HTTP et les projections dans les routes synchrones. M02 prévoit un Etat injecté par application. Deux applications qui reçoivent explicitement le même Etat doivent partager sa protection.
- Le catalogue et les catégories renvoient les produits des coopératives. Les index sont construits au démarrage. Les DTO lisent prix, disponibilité, stock et délai. Sans coordination, une consultation peut observer une réservation qui sera annulée.
- Le dépôt ajoute et lit des paniers. Les routes ajoutent ou retirent des lignes. Le service capture les lignes et Commande en prend une copie tarifée, réserve chaque produit puis vide le panier. La conservation d’un instantané ne protège ni le test de disponibilité suivi du débit, ni deux captures du même panier, ni un ajout avant le vidage.
- La commande appelle le moyen simulé. Sur refus, la façade annule, libère et restaure les lignes avant de propager l’exception. En cas de succès, elle enregistre la commande et publie commande_payee. Le bus appelle immédiatement AlerteStock, qui lit le stock et ajoute des alertes. Cet abonné ne rappelle aucune route et n’attend aucun autre traitement. Une attente circulaire dans un futur abonné serait dangereuse.
- Le dépôt de commandes expose des instances mutables. La consultation, la vérification de l’adresse, les transitions, la restitution du stock et la copie des lignes et du reçu doivent être cohérentes. Les DTO ne conservent aucune instance du domaine. Les gestionnaires HTTP asynchrones interviennent après la sortie du traitement synchrone.
- Les séquences de numéros de Commande, PaiementVirement et PaiementMobile sont des attributs de classe. Les opérations et références de PasserelleSimulee appartiennent à l’instance. Les tests ne supposent pas un redémarrage des compteurs. L’index documentaire est indépendant des écritures de la boutique.

### M07-CORRECTION — Protection retenue

Un seul threading.Lock est créé par default_factory pour chaque Etat. Le champ verrou est exclu de l’initialisation, de la représentation et de la comparaison. L’appelant de la fabrique conserve les mêmes paramètres. Deux applications qui reçoivent explicitement le même Etat partagent donc son verrou. Les onze routes concernées sont synchrones et chacune le prend une fois au moyen de with. Aucun await, aucune acquisition imbriquée. Un RLock ne serait utile que si le même thread devait reprendre le verrou. Les abonnés actuels n’ont pas ce besoin. Ils ne doivent pas attendre qu’une autre requête protégée se termine.

| Route sous /api/v1 | Opération effectuée sous le verrou de l’état |
|---|---|
| GET /produits | Recherche, tri et projection de toute la liste, disponibilité et stock inclus |
| GET /produits/{sku} | Résolution du SKU, catégorie et DTO |
| GET /categories | Lecture récursive et projection de l’arbre |
| POST /paniers | Création du client et du panier, rangement et projection |
| GET /paniers/{panier_id} | Résolution, copie des lignes et calcul des montants |
| POST /paniers/{panier_id}/lignes | Lecture, disponibilité, ajout et projection |
| DELETE /paniers/{panier_id}/lignes/{sku} | Lecture, retrait et projection |
| POST /commandes | Du chargement du panier à la copie du résultat ou à la fin de la compensation |
| GET /commandes/{numero} | Recherche, contrôle du courriel facultatif, copie des lignes et du reçu |
| POST /commandes/{numero}/expedition | Transition et DTO |
| DELETE /commandes/{numero} | Annulation, restitution et réponse 204 |
| POST /assistant/questions | Hors verrou, index documentaire indépendant |

Le paiement reste simulé. La séquence reste celle de B6 et du service M03. Capture du panier, réservation de toutes les lignes, vidage, paiement, enregistrement, publication synchrone, puis DTO. Sur refus, la commande est annulée, le stock libéré et les lignes restaurées avant la sortie du bloc. Les exceptions sortent du gestionnaire de contexte avant leur traduction HTTP. Les DTO de B9 contiennent des scalaires et des listes nouvellement construites. La sérialisation FastAPI ne relit donc pas le stock après la libération.

### Tests et contre-épreuves

Les quatre identifiants initiaux de concurrence sont conservés. La première requête est suspendue par Event après un vrai appel. La sonde tente une acquisition non bloquante du verrou réel. Son échec signale que la seconde requête est arrivée. La première peut alors reprendre sans attendre le résultat de la seconde. Un signal de fin couvre aussi les cas où l’autre requête aboutit indépendamment. Le test vérifie la contention après les invariants. Les attentes bornées détectent un blocage. Un finally libère le signal et les gestionnaires de contexte ferment l’exécuteur et rétablissent les méthodes. La publication est suspendue juste après l’appel réel au bus, sans barrière entre abonnés.

Deux copies temporaires ont exécuté les mêmes tests A à C. Toutes deux incluaient le champ de verrou pour la sonde. La première utilisait api.py de l’archive rouge, qui ne prend jamais le verrou. La seconde utilisait les routes corrigées. Le relevé de fin de test a capturé les stocks, paniers, commandes, appels réels de PaiementLivraison.payer, événements et alertes. Les données ci-dessous proviennent de ces contre-épreuves. Les alertes indiquent le stock restant à chaque publication.

| Cas | HTTP | Stock final | Commandes | Paiements | Événements | Paniers finaux | Alertes | Test |
|---|---|---|---:|---:|---:|---|---|---|
| A avant | 201, 201 | TAP-01 −1 | 2 | 2 | 2 | Deux vides | TAP-01 à 1 puis −1 | Échec |
| A après | 201, 409 | TAP-01 1 | 1 | 1 | 1 | Gagnant vide, perdant 2 TAP-01 | TAP-01 à 1 | Réussi |
| B avant | 201, 201 | ARG-250 38 | 2 | 2 | 2 | Vide | Aucune | Échec |
| B après | 201, 400 | ARG-250 39 | 1 | 1 | 1 | Vide | Aucune | Réussi |
| C avant | 201, 200 | ARG-250 39, POT-12 8 | 1 | 1 | 1 | Vide, tajine perdu | Aucune | Échec |
| C après | 201, 200 | ARG-250 39, POT-12 8 | 1 | 1 | 1 | 1 POT-12, aucune duplication | Aucune | Réussi |

### Scénarios complémentaires et répétabilité

| Contrôle | Résultat observé |
|---|---|
| D · Annulation et expédition | Dans chaque ordre, seule la première transition réussit. La seconde donne 409. Le stock vaut 8 après annulation ou 7 après expédition. Reçu inchangé |
| E · Double annulation | 204 puis 409, une seule restitution, aucun événement supplémentaire |
| F · Refus et autre achat | 402 puis 201. Les deux lignes du panier refusé sont restituées. Une vente, une publication, une alerte à 2 TAP-01 |
| G · Ajout lors de la restitution | Les lignes restaurées et le nouveau tajine apparaissent chacun une fois. Stocks inchangés, aucune publication |
| H · Retrait pendant validation | Dans l’ordre imposé, la commande consomme la ligne puis le retrait donne 404 |
| I · Lectures pendant le refus | Le panier, la liste des produits et le détail de TAP-01 correspondent à l’état restauré |
| J · Libération | Après le 402, le verrou est disponible, la réponse ne contient pas les marqueurs de paiement, le virement réussit |
| K · Deux états | Le second achat se termine pendant la suspension du premier. Paniers et commandes distincts, stocks 4 et 5, alerte seulement dans la première application |
| L · Publications | Deux ventes sur deux SKU, deux numéros distincts, deux appels réels de paiement et deux événements. Alertes à 4 et 2. Le scénario B mesure un seul paiement |

Vingt exécutions du groupe de quinze cas dans le même interpréteur, avec de nouvelles applications et de nouveaux états à chaque test. 300 réussites, aucun échec, interblocage, dépassement de délai ou thread supplémentaire restant après nettoyage. Temps cumulé des appels pytest, 45,4324 s. Ces observations ne prouvent pas la sûreté de tous les ordonnancements.

### Résultats et limites de la correction

Les 703 réussites et trois échecs initiaux deviennent 717 réussites. Les 706 identifiants initiaux sont conservés et onze cas sont ajoutés. Les 675 tests historiques et 42 cas M07 réussissent séparément. B12 et B17 inchangés donnent 21 et 8 réussites hors suite permanente. B18 donne 14/14 aux deux rangs et 14/14 extraits fidèles. La couverture combinée passe de 98,63 % à 98,64 %. Les deux fichiers de production adaptés sont couverts à 100 %. Ruff contrôle 103 fichiers, y compris ce document ajouté après le contrôle à 102 de M07.

Le schéma OpenAPI est inchangé. Sur Uvicorn en boucle locale, les réponses simultanées ont donné 201 et 409 pour le stock limité, 201 et 400 pour un même panier. Le processus temporaire a été arrêté et sa fermeture vérifiée.

La protection couvre les routes synchronisées sur une même instance d’Etat dans un seul processus. Elle peut sérialiser des opérations indépendantes. Un accès direct aux objets hors de cette frontière n’est pas protégé. Aucun partage entre workers ou serveurs, aucune persistance au redémarrage, aucune reprise après crash ni idempotence distribuée. La compensation reste limitée aux comportements existants. Un abonné qui échoue après paiement peut laisser une commande enregistrée. Le paiement est simulé et le contrôle facultatif par courriel ne constitue pas une authentification.

La documentation partielle des erreurs dans OpenAPI, la politique de livraison standard, la page TP1 sans les ressources du kit, les routes absentes pour avis, favoris et exports ainsi que la persistance restent hors périmètre. Audit indépendant ChatGPT attendu. M08 non commencée.

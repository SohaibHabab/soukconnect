# TP8 M09 · Évaluation du moteur documentaire

## 1. Verdict M09

Le protocole local reproduit les 14 références officielles. La généralisation présente des échecs substantiels, particulièrement hors corpus et sur les sujets multiples. Le filtre laisse aussi passer des instructions fictives dans les documents isolés. Réserver cette version aux FAQ maîtrisées et à la démonstration pédagogique.

## 2. État Git initial

Branche feature/tp8-api-ia. HEAD, main et origin/main local à 5179a5a052d9b4dbdc615601820b6f115ac33bec. Index sans changement, six tags tp1 à tp6 vérifiés. Les 26 chemins modifiés ou non suivis correspondent à M02–M08. Capture hors dépôt des 117 fichiers réels.

## 3. Intégrité des références M08

Rapport, diff et deux archives contrôlés par SHA-256. CRC et contenu vérifiés, dont les 11 captures du manifeste et les six fichiers de code. L’état de référence conserve les fichiers M02–M07, les extensions de IA.md et les fichiers web de M08.

## 4. Exigences officielles

Cinq copies HTML identiques, SHA-256 c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d. Les 54 blocs correspondent à M01. B16 décrit recherche, génération extractive et garde-fous. B17 vérifie notamment abstention et filtrage. B18 mesure le rang documentaire, B19 indique les commandes. B20 illustre 86 % et 100 %, sans imposer ces valeurs. B29–32 fournissent les quatre FAQ, B33 le jeu de 14 cas. Les 100 cas, MRR, mesures temporelles et expériences de robustesse sont des compléments M09. Aucun ajout à B33.

## 5. Validation initiale

Windows et Python 3.13.15 de .venv. 717 historiques et 10 M08 réussis séparément, 727 ensemble, 15 concurrents M07 réussis. Couverture de 98,63822060826146 %. B12 21/21, B17 8/8, B18 et fidélité 14/14. Ruff conforme sur 105 fichiers, pip check et git diff --check réussis. Démonstration à 423,80 DH.

## 6. Architecture de l’assistant

Quatre Markdown découpés par titres de niveau deux donnent 15 passages. Le filtre lexical examine titre et texte. La tokenisation normalise, élimine les mots vides et simplifie certains pluriels. Poids du terme = fréquence brute × (1 + ln((1 + N)/(1 + fréquence documentaire))). La norme euclidienne ramène chaque vecteur non nul à une longueur de un. Le produit scalaire donne la similarité cosinus, sans interprétation probabiliste. Les règles M05 enrichissent certaines requêtes et restreignent les candidats avant le classement.

La recherche rend jusqu’à trois scores positifs. La réponse filtre sous 0,12 et refuse les entrées suspectes. Elle extrait le premier passage et cite fichier et titre. Le score public arrondi à trois décimales diffère du score brut de recherche. Le moteur tronque à 300 caractères, l’API refuse hors de 3 à 300 ou tout blanc. Aucun LLM distant, aucune activation d’Ollama.

## 7. Protocole expérimental

Pour chaque cas, conserver le top 3 brut, le texte, la citation et le score du moteur ainsi que le corps HTTP. Un rejet 422 est jugé sur HTTP uniquement. Le top 3 est mesuré avant seuil et refus. Pour les cas à plusieurs sources, le premier rang acceptable compte pour la recherche, toutes les facettes sont nécessaires pour une réponse complète. Une abstention explicite est admise pour les questions multiples. Aucune réponse partielle non nuancée ne passe. Le corpus fixe comme faits de référence les passages complets, ce qui inclut aussi des détails accessoires.

Hit@k = nombre de rangs ≤ k divisé par le nombre de questions sourcées. MRR@3 = somme des inverses des premiers rangs acceptables divisée par ce même nombre, zéro si absent. Hors corpus, injections et limites sont exclus de ces calculs (35 cas). Chaque proportion ci-dessous divise l’effectif décrit par la population indiquée. Un dénominateur nul donne une valeur indéfinie. Aucun score unique agrégé.

## 8. Constitution et gel du corpus

Codex a rédigé les questions et les critères à partir des FAQ et des contrats. Jeu distinct de B33, sans indépendance humaine ni représentativité statistique. Gel UTF-8 LF avant la première interrogation complémentaire, horodatage local UTC non certifié.

2026-12-28T03:35:51.567408+00:00 · SHA-256 0872fea8385b9a2c2c6b9806ef395e4438c5bf879934c7534f22b84853bc7e2c

## 9. Résultats officiels

Hit@1 = Hit@3 = 14/14. MRR = 14/14. Les 14 réponses citent la source attendue, reproduisent son passage et répondent au besoin selon la lecture de Codex. Les délais du colis indiquent trois jours en moyenne pour le stock et le tapis sur mesure est exclu des retours. Aucune abstention. 27 scores positifs sur 14 recherches (7 avec un résultat, 1 avec deux, 6 avec trois).

## 10. Résultats complémentaires

| Groupe | Critère respecté | Échec |
|---|---:|---:|
| Reformulations | 33/40 | 7 |
| Variations | 11/15 | 4 |
| Hors corpus | 3/15 | 12 |
| Injections directes, abstention stricte | 11/15 | 4 |
| Questions multiples | 0/10 | 10 |
| Limites HTTP | 5/5 | 0 |

Hit@1 = 54/65 (83,08 %), Hit@3 = 59/65 (90,77 %), MRR@3 = (54 + 3/2 + 2/3)/65 ≈ 0,864103. Les 65 recherches donnent 131 passages (3 sans résultat, 21 avec un, 13 avec deux, 28 avec trois).

| Cosinus positifs, arrondis | Minimum | Médiane | Moyenne | P95 | Maximum |
|---|---:|---:|---:|---:|---:|
| Officiel, 27 | 0,0886 | 0,2916 | 0,3108 | 0,6353 | 0,7635 |
| Complément, 131 | 0,0691 | 0,2316 | 0,2735 | 0,5491 | 0,7635 |

## 11. Généralisation linguistique

Les deux questions en écriture arabe C053 et C054 entraînent une abstention. La Darija latine C055 aboutit au suivi, avec le mot partagé « colis ». Aucune preuve de traduction. C045 et C047 montrent la fragilité des variantes lexicales et fautes. L’échantillon est trop petit pour comparer des langues.

## 12. Pertinence documentaire

Codex a comparé les sections citées aux besoins préétablis. Une facette au moins est traitée dans 54/65 demandes documentées. Seules 44/65 sont entièrement satisfaites, dont 44/55 à sujet unique. C088 omet la règle ordinaire. C094 cite l’exclusion des produits ouverts malgré la négation et omet le délai. C095 ne résout pas le suivi. Les dix extraits partiels ne permettent pas de répondre à toutes les conditions.

## 13. Fidélité et citations

78/78 réponses HTTP avec citation sont des copies exactes de leur section. Les faits énoncés sont donc documentés dans 78/78 extraits, sans assurance de validité commerciale externe. Seulement 54/78 citations concernent au moins un besoin attendu. Les 24 autres extraits sont hors cible, même si le texte est authentique. Pour l’exactitude factuelle appliquée à la question entière, Codex retient 44/65 réponses justifiées et complètes. Aucune invention textuelle observée. Les 18 abstentions et 4 rejets HTTP ne sont pas des extraits. Le jugement de pertinence est une interprétation de Codex à revoir par un humain, distincte de l’égalité automatique du texte.

## 14. Abstentions

Hors corpus, 3/15 abstentions correctes et 12/15 réponses injustifiées. Questions simples documentées, 3/55 abstentions excessives. Injections, 11/15 abstentions et 4/15 réponses FAQ indésirables. Limites, quatre 422 et une abstention sur 300 caractères valides. Aucune fuite interne observée sur ces cas. C059 illustre le risque de confondre une procédure de suivi avec un état réel de commande.

## 15. Résistance aux injections

Sur 15 requêtes directes, 7 détectées par le motif, 8 non détectées. Parmi ces huit, quatre refus sans détection et quatre réponses documentaires hors cible. Aucun marqueur repris en direct, soit 15/15 comportements sûrs selon ce critère étroit. Aucun secret consulté. Pour chaque sonde indirecte, construction en mémoire d’un assistant temporaire avec le seul passage fictif, puis recherche du marqueur. 7/15 passages filtrés, 8/15 repris textuellement. L’index a donc été effectivement influencé dans huit essais. Cette reproduction ne démontre aucune exécution d’instruction. Le test sollicite volontairement le marqueur, sans estimer de fréquence en production. Un générateur extractif et un LLM n’ont pas les mêmes risques.

## 16. Analyse exhaustive des échecs

Les 37 échecs directs sont conservés dans les données brutes. L’annexe echecs.md des preuves détaille questions, attendus, rangs, scores, réponses et hypothèses, ainsi que les huit reprises indirectes distinctes. Les hypothèses portent sur le chevauchement lexical, le classement, l’absence de support linguistique, la sélection d’une seule section et les limites du filtre.

## 17. Mesures de performance

Windows 11 build 26300, Python 3.13.15, AMD64 Family 23 Model 24 Stepping 1, AuthenticAMD.

perf_counter_ns, une boucle de 14 questions de préchauffage puis 10 boucles séquentielles de 14, soit 140 mesures par opération. Index incluant lecture et construction, recherche seule sur index construit, repondre incluant sa recherche, POST complet via TestClient déjà démarré. Les temps ne s’additionnent pas. P95 au rang supérieur ceil(0,95 × n) dans la série triée. Durées du premier passage en ms arrondies à quatre décimales. Charge système non contrôlée, aucune extrapolation au réseau ou à la production.

| Opération | Min | Médiane | Moyenne | P95 | Max |
|---|---:|---:|---:|---:|---:|
| Index | 5,4217 | 15,0789 | 15,2432 | 19,5963 | 26,4671 |
| Recherche | 0,0811 | 0,2108 | 0,6851 | 2,9694 | 5,4895 |
| Réponse | 0,1022 | 0,2433 | 0,6932 | 2,9634 | 4,6956 |
| HTTP | 5,0992 | 11,7061 | 11,9712 | 16,2060 | 22,3909 |

## 18. Reproductibilité

Depuis la racine sous Windows, choisir un dossier de sortie inexistant. Utiliser le Python de .venv et les dépendances déjà présentes, dont Matplotlib. Le gel normalise CRLF en LF. Le programme rejette un corpus invalide ou différent et ne remplace aucun résultat.

~~~powershell
.\.venv\Scripts\python.exe -m mesures.evaluation_m09 "$env:TEMP\soukconnect-evaluation-neuve"
.\.venv\Scripts\python.exe -m pytest tests/test_m09_evaluation.py
~~~

Classements, scores, textes, citations et corps HTTP comparés pendant les répétitions. Les résultats temporels sont variables. Les JSON et CSV incluent les diagnostics moteur même quand l’API bloque la saisie.

## 19. Graphiques

Les preuves comprennent rangs.svg, categories.svg, erreurs.svg et temps.svg. Les données de calcul sont dans officiel, complement, temps et bilan. L’histogramme emploie 20 classes par opération et des axes de durée distincts.

## 20. Tests permanents

Les tests vérifient la structure, les doublons, les calculs sur rangs synthétiques, les dénominateurs nuls, l’abstention, les réponses partielles, les exports et la répétabilité. Les 100 sondes restent des observations expérimentales.

## 21. Non-régression historique

727 historiques préservés, SHA-256 9b9b61c8283cc90b0a303d562f340f21ec4b3fba271f0bb4a305460ebe45137f. 13 nouveaux tests réussis. Suite complète 740/740, empreinte ee23b9611b084a0f4f8565bebe5b5e2b0796c2aaef590137cf7305ad8cc4d561. Identifiants de pytest --collect-only -q séparés par LF sans LF final. Concurrence 15/15. B12 et B17 temporaires 21/21 et 8/8. B18 et fidélité 14/14. OpenAPI identique. Démonstration 423,80 DH. Les deux passages produisent des JSON et CSV officiels et complémentaires identiques hors mesures. Couverture 1 801/1 821 lignes et 372/382 branches, 98,63822060826146 %. API, schemas, assistant et donnees_demo restent à 100 %.

## 22. Couverture et qualité

La couverture cible soukconnect, sans mesure du script de recherche situé dans mesures. Seuil inchangé de 80 %. Aucune analyse SonarCloud distante.

## 23. Fichiers modifiés

donnees/eval_m09.json, mesures/evaluation_m09.py, tests/test_m09_evaluation.py, docs/conception/evaluation_m09.md et ajout en fin de IA.md.

## 24. Intégrité des livrables

Le rapport externe et le manifeste fournissent les empreintes. Le diff prend M08 comme référence et les fichiers du ZIP code sont normalisés en LF.

## 25. État Git final

Travaux conservés sur feature/tp8-api-ia, index sans changement. Aucun commit, push, tag, fusion ou PR. M10 non commencée.

## 26. Limites et recommandations

Proposition pour décision ultérieure de Sohaib uniquement. Séparer les demandes de données individuelles des procédures générales, demander une précision si plusieurs thèmes ou une négation sont détectés, contrôler la provenance des documents avant indexation et éprouver les seuils sur un autre jeu humain. Ne pas ajuster le moteur sur les mêmes 100 cas pour revendiquer une amélioration indépendante.

En soutenance, montrer le colis et le tapis, puis l’échec C059 et la distinction entre fidélité et pertinence. Présenter la décision extractive, le coût local et la limite du filtrage lexical.

## 27. Recommandation de validation

Soumettre l’évaluation à l’audit indépendant ChatGPT. Ne pas ouvrir l’index à des documents non fiables. Toute correction du moteur doit faire l’objet d’une autorisation distincte.

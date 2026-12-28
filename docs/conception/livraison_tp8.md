# Livraison cible v1.0.0

Sohaib a autorisé la livraison sous conditions. La [PR #15](https://github.com/SohaibHabab/soukconnect/pull/15) porte le TP8. Vérifier chaque résultat sur le SHA concerné avant la fusion, puis sur main avant le tag et la release.

## M11-A · Préparer localement

Relire le [README](../../README.md), la [matrice](conformite_tp8.md), les [réserves](securite_tp8.md) et la [recette](recette_tp8.md). Comparer les manifestes et le diff documentaire. Vérifier les blocs désormais permanents et le jeu complémentaire. Attendre l’audit indépendant ChatGPT puis la décision explicite de Sohaib.

## M11-B · Commit, publication et PR sous autorisation

1. Synchroniser les références distantes sans déplacer de tag. Comparer main, origin/main, la base auditée et toute branche distante feature/tp8-api-ia. Arrêter en cas de divergence imprévue ou de conflit.
2. Examiner la totalité du travail TP8 depuis la base, y compris les fichiers non suivis. Le ZIP M11-A ne contient que la documentation de cette étape. Vérifier les cinq données officielles, les jeux complémentaires, les modules, tests, interface, mesures et documents. Exclure environnements, caches, journaux, archives, captures privées et secrets.
3. Préserver tp1 à tp6. Indexer par chemins explicites, relire le diff indexé et vérifier les espaces. Rejouer la validation sur le contenu à livrer. Uniquement après autorisation, créer les commits convenus, publier la branche sans force, contrôler le SHA distant puis ouvrir une PR vers main avec le modèle du dépôt. Ne pas dupliquer une PR existante.

## M11-C · Contrôler le SHA proposé

Vérifier les deux jobs Ubuntu 3.12 et 3.15, Ruff, tests et production de coverage.xml. Vérifier séparément l’analyse du projet SohaibHabab_soukconnect dans sohaibhabab, l’import des lignes et branches et le Quality Gate effectif. Conserver les liens et le SHA. Un contrôle absent ou en attente suspend le passage. Toute nouvelle révision impose une nouvelle vérification. Exiger revue humaine, conflits résolus et autorisation avant fusion.

## M11-D · Fusion et publication officielles

Après accord, fusionner selon la méthode validée et vérifier le commit réellement obtenu. Mettre main à jour exclusivement en avance rapide sur un arbre propre. Comparer le contenu fusionné à la révision approuvée. Rejouer les contrôles locaux, la boutique, les tests officiels et les contrôles distants post-fusion, y compris SonarCloud. Vérifier les six tags historiques et distinguer absence du tag v1.0.0 et erreur réseau. Ne déplacer aucun tag.

Avec accord de publication, créer le tag annoté v1.0.0 sur le SHA validé avec le message du bloc B22 « SoukConnect 1.0 : livraison du module M114 ». Publier ce seul tag et comparer objet et commit résolu localement et à distance. Créer la release GitHub associée, avec fonctionnalités, prérequis, lancement, limites et résultats vérifiés. Vérifier son URL effective, la cible et l’état Git final.

## M11-E · Soutenance et dossier

Rassembler SHA, liens PR, jobs, Quality Gate, release, résultats post-fusion et preuves autorisées. Vérifier le dossier sur une copie propre de la version livrée. Répéter le [parcours de dix minutes](soutenance_tp8.md) avec des données fictives. Conserver les réserves non levées.

## Historique de reprise M11-B avant le premier commit TP8

Base locale 5179a5a052d9b4dbdc615601820b6f115ac33bec sur feature/tp8-api-ia. Les 137 fichiers inventoriés comprennent 49 chemins différents de HEAD. La liste cumulative des preuves remplace celle des 43 chemins pour une future demande d’autorisation. Le ZIP de correction contient seulement les 11 fichiers de cette étape. Les cinq ajouts et le changement du workflow doivent être explicitement pris en compte dans la prochaine autorisation.

Les 903 tests comprennent 867 historiques, 29 officiels et 7 complémentaires. Empreinte des identifiants ordonnés joints par LF sans LF terminal : f32e864d4376eab479faeca684ec6a91ac245c6b550b681e4593e18e7aee2da9. Vérifier de nouveau les résultats, les deux versions Python distantes, l’étape B18 et le Quality Gate sur le futur SHA. La publication était alors suspendue.

## Contrôle M11-C

Le correctif 9710f26 conserve les 903 identifiants historiques et ajoute 19 tests. La suite Windows atteint 922 réussites et 98,73 % de couverture. Les preuves distantes de b7abdd4 ne valident pas cette révision.

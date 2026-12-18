# Prédictions · TP4

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Dictionnaire (table de hachage) | Recherche par clé | O(1) en moyenne |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Suppression et décalage des éléments | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.

> **Transparence sur les prédictions.** ChatGPT a aidé l’étudiant à compléter les réponses. Selon l’étudiant, le professeur autorise le recours à l’IA lorsqu’une réponse est inconnue. Codex a fourni le modèle vierge et a conservé les valeurs enregistrées.

## Mesures du 18 décembre 2026

### Conditions et protocole

Exécution locale sous Windows 11 x64 (10.0.26300), Python 3.13.15 dans `.venv`, processeur AMD Ryzen 5 3500U et 5,92 Gio de mémoire physique visible par Windows. Depuis la racine du projet, exécuter `python -m mesures.mesure_tp4` dans l’environnement activé.

Le script de l’étape 8 utilise `timeit.repeat`. Pour chaque taille et chaque opération, il prend la médiane de cinq séries, divise par le nombre d’appels de la série et convertit les secondes en **millisecondes par appel**. Les chiffres affichés ont cinq décimales.

- **Recherche** — Chaque série comporte 20 appels sur le même catalogue déjà construit. La référence visée est la dernière insérée. Le parcours linéaire visite donc tous les produits. La construction du catalogue et la génération du SKU recherché sont hors chronométrage.
- **Vidage** — Chaque série comporte un appel qui crée une liste ou une deque à partir de `range(n)`, puis retire les n éléments en tête. Les deux dernières colonnes incluent la création et le vidage complet. Elles ne mesurent pas une suppression isolée.

### Sortie brute du script

```text
            n | linéaire (ms) |    index (ms) |   pop(0) (ms) |  popleft (ms)
         1000 |       0.07545 |       0.00014 |       0.13370 |       0.04900
        10000 |       0.60242 |       0.00014 |      10.51630 |       0.50500
       100000 |       7.02438 |       0.00017 |    1098.06140 |       5.90270
```

### Facteurs observés

Chaque facteur vaut le temps à la taille supérieure divisé par le temps à la taille inférieure, à partir des valeurs affichées. Aucun dénominateur affiché n’est nul.

| Taille initiale → finale | Recherche linéaire | Index SKU | Liste complète | Deque complète |
|---|---:|---:|---:|---:|
| 1 000 → 10 000 | ×7,98 | ×1,00 | ×78,66 | ×10,31 |
| 10 000 → 100 000 | ×11,66 | ×1,21 | ×104,42 | ×11,69 |
| 1 000 → 100 000 | ×93,10 | ×1,21 | ×8 212,88 | ×120,46 |

### Comparaison avec les prédictions

La prédiction de 100 unités pour la recherche linéaire donne ici environ **93,10 unités**, en prenant le temps pour 1 000 produits comme unité. La taille est multipliée par 100. Le parcours du dernier SKU effectue cent fois plus de comparaisons, ce qui correspond au pire cas O(n). Le temps par comparaison peut varier.

La recherche par dictionnaire reste entre 0,00014 et 0,00017 ms par appel, soit environ 140 à 170 ns. Cette évolution est compatible avec un accès O(1) en moyenne. À cette échelle, la résolution d’affichage de 10 ns et le faible nombre d’appels limitent la précision des rapports.

La prédiction O(n) pour `list.pop(0)` concerne une suppression. Vider une liste de taille n décale successivement n − 1, n − 2, …, 0 références, soit n(n − 1)/2 au total. Le vidage est donc O(n²). Entre 10 000 et 100 000 éléments, le temps a été multiplié par 104,42 pour une taille multipliée par dix. Pour la deque, `popleft()` coûte O(1) par suppression et le vidage O(n). La construction initiale est linéaire dans les deux cas.

La prédiction FIFO s’applique au retrait en tête de `FileCommandes`. La prédiction LIFO couvre le dépilement en O(1) amorti. Le temps d’une annulation inclut aussi le travail métier de l’action inverse. Le script ne chronomètre directement ni cette annulation ni la file chaînée.

Les facteurs théoriques décrivent la croissance asymptotique. Les coûts fixes de Python, les caches du processeur, les allocations et les autres tâches de Windows peuvent déplacer les rapports observés. La médiane limite l’effet d’une série atypique sans neutraliser toutes ces variations. Ces valeurs décrivent cette exécution et ne fixent aucun seuil de réussite pour les tests.

Voir aussi les [structures linéaires et leurs coûts](../conception/structures_lineaires.md).

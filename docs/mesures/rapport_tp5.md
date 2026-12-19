# Rapport de mesures · TP5

Projet individuel de Sohaib HABAB · Préparé le 19 décembre 2026 · Windows 11, AMD Ryzen 5 3500U, 5,92 Gio de mémoire visible, Python 3.13.15

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log(n)) | 1.67 unités |
| Liste triée + bisect | O(log(n)) | 1.67 unités |
| Construction de l'arbre avec des prix déjà triés | O(n^2) | doubler n multiplie le temps par 4 |

## 2. Mesures

Temps par requête en ms, hors construction. Médiane de 5 séries de 20 fourchettes visant environ 10 produits chacune.

| n | Hauteur | Filtre linéaire | Arbre | Liste triée + bisect |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0,1924 | 0,0049 | 0,0010 |
| 10 000 | 30 | 1,5909 | 0,0054 | 0,0015 |
| 100 000 | 39 | 17,7903 | 0,0047 | 0,0017 |

[<img src="courbe_tp5.png" width="430" alt="Temps par requête selon la taille du catalogue, en échelles logarithmiques">](courbe_tp5.png)

**Prix croissants.** L’arbre dégénère en une branche de hauteur n. Pour 1 000, 2 000 et 4 000 produits, la construction avec calcul de hauteur prend 88,2 ms, 335,4 ms et 2 329,7 ms. Le premier doublement (×3,80) approche les ×4 prévus, le second (×6,95) les dépasse.

## 3. Interprétation

**Prédictions.** De 1 000 à 100 000 produits, les temps du [CSV](resultats_tp5.csv) donnent ×92,46 pour le filtre (prévu ×100), ×0,95 pour l’arbre et ×1,69 pour bisect (prévu ×1,67 chacun).

**Écarts.** La hauteur passe de 23 à 39. Un comptage séparé montre que le nombre moyen de comparaisons aux bornes varie peu (34,4 puis 34,1 par requête), ce qui aide à expliquer la stabilité du temps de recherche. Le coût des comparaisons de `Decimal` et les effets du cache restent à isoler. Une seule mesure par taille ne suffit pas à expliquer le ×6,95.

**Écran de 100 à 300 DH.** Pour un catalogue peu modifié, je privilégierais la liste triée avec bisect, la plus rapide sur les fourchettes étroites. À 100 000 produits, la plage de 100 à 300 DH renvoie 22 596 articles contre 10,3 en moyenne pour ces fourchettes. Il faut donc mesurer aussi le coût de copie sur cette plage. Si les insertions sont fréquentes, un arbre équilibré garantit une hauteur logarithmique.

*ChatGPT a relu les prédictions après rédaction et complété l’analyse par des comptages. Codex a exécuté les mesures et rédigé les sections 2 et 3 initiales.*

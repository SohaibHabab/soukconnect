# Structures linéaires et indexation (TP4)

Trois besoins déterminent l’ordre d’accès. On annule la modification la plus récente, on prépare la commande acceptée la plus ancienne et on retrouve un article par sa référence. Le module utilise donc deux piles pour l’historique, une file pour la préparation et un dictionnaire pour le catalogue.

## Pile et files

`Pile[T]` place le sommet à la fin d’une liste. Après deux empilements A puis B, `sommet()` indique B sans modifier la pile. Deux appels à `depiler()` rendent B puis A (LIFO). Sur une pile vide, consulter ou dépiler lève `PileVide`.

`FileChainee[T]` conserve une référence au premier et au dernier nœud. Chaque nœud contient une valeur et une référence au suivant. Après deux enfilements A puis B, la tête expose A et le premier défilement retire A (FIFO).

```mermaid
flowchart LR
    T[Tête] --> A["A"]
    A -->|suivant| B["B"]
    B -->|suivant| C["C"]
    Q[Queue] --> C
    C -->|suivant| N[None]
```

| État | Invariant |
|---|---|
| Vide | Taille nulle, tête et queue à `None`. La consultation et le retrait lèvent `FileVide`. |
| Un nœud | Tête et queue désignent le même nœud. Son suivant vaut `None`. |
| Plusieurs nœuds | Le nombre de nœuds atteignables depuis la tête égale la taille. La queue termine la chaîne. |

Enfiler relie le dernier nœud au nouveau et déplace la queue. Défiler avance la tête. Au retrait du dernier élément, la queue doit elle aussi revenir à `None` pour que la prochaine insertion réinitialise correctement la file.

### Préparation des commandes

`FileCommandes` utilise `collections.deque`. L’ajout en fin et le retrait en tête par `popleft()` respectent l’ordre d’arrivée. Le statut `PAYEE` est contrôlé à l’admission. Le TP3 accepte notamment le paiement à la livraison, même quand le reçu indique `encaisse=False`. Une annulation ultérieure ne retire pas automatiquement la commande déjà admise.

- `consulter()` donne la première commande sans retrait ou `None`.
- `prochaine()` retire la première commande ou lève `FileVide`.
- `position(numero)` renvoie le premier rang correspondant à partir de 1 ou lève `KeyError`.

## Command et historique du panier

Le protocole `Action` expose une description, `executer()` et `annuler()`. Chaque opération passe par l’API publique du panier. L’ajout se défait par retrait de la quantité ajoutée. Le changement conserve l’ancienne quantité. Le retrait mémorise la quantité et l’objet de la ligne réelle, même si l’appelant fournit un autre objet portant le même SKU.

```mermaid
flowchart LR
    E["Nouvelle action"] --> V{"Instance déjà enregistrée ?"}
    V -->|Oui| X["ValueError avant exécution"]
    V -->|Non| T["Exécuter"]
    T -->|succès| A["Pile et index des actions annulables"]
    A -->|inverse réussi| R["Pile et index des actions rétablissables"]
    R -->|réexécution réussie| A
    T -.->|vider après succès| R
```

Lors d’une annulation ou d’un rétablissement, l’historique consulte d’abord le sommet. Il ne transfère l’action qu’après le succès de l’opération. Si la quantité à restaurer dépasse le stock, l’action reste disponible pour une nouvelle tentative. Une nouvelle action réussie efface toutes les possibilités de rétablissement. Une action refusée les conserve.

### Une entrée par instance dans un historique

Avec une quantité initiale de 1, l’action A fixe 3, puis B fixe 5. Auparavant, enregistrer A une deuxième fois écrasait la valeur 1 mémorisée pour l’annulation. Désormais, `Historique.executer(A)` lève `ValueError` avant de toucher au panier. La quantité reste à 5. Annuler B puis A ramène successivement à 3 et à 1.

Chaque pile possède un ensemble privé des `id(action)` qu’elle contient. Les deux ensembles sont disjoints. Les piles conservent les objets en vie pendant leur inscription. Deux instances distinctes peuvent être égales et les actions n’ont pas besoin d’être hachables. Le contrôle d’identité prend O(1) en moyenne sans parcourir les piles. Les index occupent O(h) d’espace supplémentaire pour h actions enregistrées.

- Créer une instance distincte pour chaque nouvelle modification. Une action annulée reste enregistrée dans les rétablissables.
- Appeler `retablir()` pour rejouer directement l’action au sommet. Cette opération transfère son identité avec elle et conserve les autres rétablissements possibles.
- Une nouvelle action réussie vide la pile de rétablissement et son index en O(r) pour r entrées. Les instances ainsi retirées peuvent de nouveau être enregistrées.
- Si l’opération métier échoue, les deux piles et les deux index restent intacts.

Le contrôle est local à un seul `Historique`. Il ne détecte ni la modification externe d’un objet action ni son partage entre plusieurs historiques.

Une modification extérieure du panier ou du stock peut empêcher l’opération inverse ou en changer le résultat. Une action personnalisée qui échoue après mutation doit gérer elle-même la restauration du panier. L’historique protège l’ordre de ses piles.

## Catalogue et publication

```mermaid
flowchart TD
    C[Catalogue] --> S["Index principal par SKU"]
    C --> N["Index secondaire par nom"]
    S -->|POT-12| P[Pot]
    S -->|ATL-01| A[Cours]
    N -->|Atelier| L["Liste de références"]
    L --> P
    L --> A
    K[Cooperative] --> O["Liste de publication ordonnée"]
    K --> U["Ensemble privé des SKU"]
```

Le dictionnaire principal associe un SKU à un seul produit dans un catalogue. Le refus d’un doublon précède toute insertion. `trouver` lève `ProduitIntrouvable` pour une référence absente. La méthode de comparaison `rechercher_lineaire` retourne alors `None`.

Les produits rattachés à une coopérative apparaissent aussi dans une liste par nom. Les homonymes partagent la liste. La méthode `par_cooperative` copie la liste, mais les objets qu’elle référence restent partagés. Un retrait enlève le produit des deux index et supprime la clé secondaire devenue vide.

La publication d’une coopérative reste une opération distincte de l’ajout au catalogue. La coopérative vérifie l’appartenance du produit par identité et consulte son ensemble privé `_skus` pour refuser un doublon. Sa liste garde l’ordre de publication. La propriété `produits` renvoie un tuple et la valorisation délègue à chaque produit.

## Temps et mémoire

Dans chaque ligne, n désigne la taille de la structure concernée, k le nombre de produits associés au nom recherché, p le nombre de lignes du panier et r le nombre d’actions rétablissables. Les coûts des tables de hachage sont moyens pour des clés de taille bornée. Les coûts indiqués excluent le travail arbitraire de code utilisateur.

| Opération | Temps | Mémoire ou travail supplémentaire |
|---|---|---|
| Pile, empiler ou dépiler en fin | O(1) amorti | Liste de O(n) références, redimensionnement occasionnel |
| Pile, sommet, taille ou test de vacuité | O(1) | O(1) |
| Pile, vider | O(n) | Libération des n références |
| File chaînée, enfiler, défiler, tête, taille | O(1) | Un nœud par élément, O(n) au total |
| File chaînée, parcours complet | O(n) | O(1) pour l’itérateur |
| FileCommandes, ajouter, consulter, prochaine, taille | O(1) | Deque de O(n) références |
| FileCommandes, position | O(n) au pire | O(1) |
| Historique, vérifier l’identité | O(1) en moyenne | O(h) supplémentaires pour les deux ensembles |
| Historique, annuler ou rétablir | O(1) amorti en moyenne pour les piles et index, plus le coût de l’action | Deux piles de O(h) références au total |
| Historique, nouvelle action réussie | Coût métier + O(1 + r) amorti | Retire les r actions rétablissables et leurs identifiants |
| AjouterArticle et ChangerQuantite | O(1) en moyenne | Accès au panier par SKU |
| RetirerArticle, exécuter | O(p) | O(p) pour le tuple public des lignes, puis parcours |
| RetirerArticle, annuler | O(1) en moyenne | Réinsertion via le panier |
| Catalogue, ajouter, trouver ou tester un SKU | O(1) en moyenne, insertion amortie | Deux index de O(n) références au total |
| Catalogue, rechercher linéairement | O(n) au pire | O(1) |
| Catalogue, par_cooperative | O(k) pour copier les résultats | O(k) pour la copie |
| Catalogue, retirer | O(k) au pire dans la liste secondaire, O(1) moyen sans coopérative | Suppression et décalage des références |
| Coopérative, publier | O(1) amorti en moyenne | Liste et ensemble de O(n) références |
| Coopérative, exposer les produits ou valoriser le stock | O(n) | O(n) pour le tuple ou O(1) pour la somme itérative |

Voir le [rapport expérimental](../mesures/predictions_tp4.md) pour les mesures et la [stratégie de tests](strategie_tests.md) pour les scénarios de robustesse.

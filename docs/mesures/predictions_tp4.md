# Prédictions · TP4

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Dictionnaire (table de hachage) | Recherche par clé | O(1) en moyenne |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Suppression et décalage des éléments | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.

> **Transparence sur les prédictions.** ChatGPT a aidé l’étudiant à compléter les réponses. Selon l’étudiant, le professeur autorise le recours à l’IA lorsqu’une réponse est inconnue. Codex a fourni le modèle vierge et a conservé les valeurs enregistrées.

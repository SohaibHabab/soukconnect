# Soutenance · Dix minutes avec Youssef

Objectif du TP8, étape 9 : montrer le parcours de Youssef, interroger l’assistant, défendre une décision et assumer une limite. Ce conducteur prépare la démonstration. Il ne constitue pas un compte rendu de passage.

Avant la séance, suivre le [lancement local](../../README.md), démarrer sur un état neuf et ouvrir la boutique et Swagger dans deux onglets. Utiliser uniquement les données fictives du support. Vérifier le panier vide et préparer les résultats locaux. Ne montrer les résultats distants qu’après vérification du SHA.

| Temps | Démonstration et commentaire |
|---|---|
| 0:00–0:45 | Youssef veut acheter auprès de coopératives marocaines, connaître le total et comprendre les retours. |
| 0:45–2:00 | Montrer le diagramme, les DTO et les centimes. Suivre une commande depuis la route jusqu’à la façade, la fabrique et les dépôts. |
| 2:00–3:15 | Rechercher « argan », appliquer le plafond de 200 DH et identifier ARG-250 à 149,90 DH. Montrer les catégories. |
| 3:15–4:15 | Ajouter deux unités. Vérifier le compteur et le sous-total à 299,80 DH. |
| 4:15–5:30 | Choisir la carte fictive du support. Vérifier la confirmation payée, les 35 DH de livraison, le total de 334,80 DH, le délai de trois jours, le stock et le panier vidé. Expliquer Observer. |
| 5:30–7:30 | Demander « Puis-je payer en espèces ? », puis « Puis-je retourner un tapis ? ». Montrer le délai général et l’exception sur mesure, les deux titres dans retours.md, puis comparer avec « Puis-je retourner un tapis sur mesure ? ». |
| 7:30–8:30 | Montrer les 922 tests locaux, la couverture de 98,73 %, les 14 questions officielles et la différence entre classement et fidélité. |
| 8:30–9:15 | Défendre la réutilisation du domaine Python et la séparation entre contrat HTTP et règles métier. |
| 9:15–10:00 | Assumer la volatilité et l’identité déclarative. Proposer une persistance transactionnelle et une autorisation par ressource avant tout usage public. |

Si la confirmation se perd, relire le panier avant de décider de toute nouvelle action. Un panier vide ne suffit pas à prouver un débit. En cas de panne de démonstration, identifier explicitement les captures de recette comme preuves antérieures.

## Questions techniques

- **Pourquoi FastAPI ?** Il expose le domaine Python avec validation et documentation OpenAPI intégrées.
- **Pourquoi des DTO ?** Ils délimitent les champs transmis et convertissent les Decimal en centimes pour le navigateur.
- **Pourquoi Repository ?** Les services peuvent conserver leurs opérations de lecture et d’écriture si la persistance change.
- **Pourquoi la mémoire ?** Elle rend la démonstration reproductible au démarrage, au prix de la perte d’état à l’arrêt.
- **Pourquoi TF-IDF ?** Sur quatre FAQ locales, les termes discriminants aident à classer les passages sans service distant. Les paraphrases restent une limite.
- **Pourquoi extraire le texte ?** Le client peut comparer les phrases avec le document. Un extrait fidèle peut toutefois être incomplet.
- **Pourquoi citer ?** Le fichier et le titre rendent le passage vérifiable, notamment pour les exceptions.
- **Pourquoi un verrou par Etat ?** Les opérations qui partagent les stocks sont sérialisées sans bloquer les instances indépendantes. Plusieurs processus exigent une coordination différente.
- **Pourquoi simuler les paiements ?** On peut répéter refus et compensation avec des valeurs fictives, sans débit.
- **Pourquoi rester en local ?** L’identité et les droits réels manquent, la mémoire est volatile et les contrôles de sécurité comportent des réserves.

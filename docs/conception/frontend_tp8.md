# TP8 M08 · Boutique officielle

## Du support à la page

L’étape 7 demande de remplacer la page TP1 par les trois fichiers du kit. Les cinq copies du support ont le même SHA-256 `c7182e3342d581da262d1d42ee3a7db53e77bab01f8a48b2d05b1eae3dbe286d`. Chaque fichier source du kit correspond à son bloc HTML décodé suivi d’un LF. Le rapport d’audit donne les empreintes avant et après adaptation.

| Référence | Comportement attendu | Intégration et preuve |
|---|---|---|
| B9, B10 | DTO, routes versionnées et montants en centimes | Formulaires comparés à OpenAPI, affichage fr-FR à deux décimales |
| B11, B12 | Serveur, interface et documentation | Même application FastAPI, tests officiels temporaires et tests HTTP M08 |
| E7, B35 | Boutique française, commande et citation | index.html, parcours des deux huiles et captures 01 à 05 |
| B36 | Identité visuelle et adaptation | boutique.css, sable et vert, grille 2/1 dès 900 px, cinq largeurs testées |
| B37 | fetch, DOM sûr et panier local | boutique.js, jeu de scénarios Chrome, refus et reprise |
| B16 à B20, B29 à B33 | Réponses extractives et évaluation | Aucune génération dans le navigateur, comparaison de 14 réponses avec les FAQ et citations |
| B34 | Exemple JSON des ateliers A4/A6 | Aucun chargement par la boutique, stocks et prix obtenus du catalogue en mémoire |

FastAPI enregistre les routes avant le montage de `web/` à la racine avec StaticFiles et html=True. Seuls les trois fichiers publics y figurent. Les chemins relatifs résolvent CSS et module JS sur la même origine. Le dossier entier est public, il doit rester exempt de fichiers privés. Les onze sections critiques M07 et les douze opérations OpenAPI restent inchangées.

## Appels du navigateur

Les chemins métier du tableau ont le préfixe `/api/v1`. Le navigateur n’envoie ni en-tête d’identité ni valeur de paiement hors du POST de commande.

| Méthode | Chemin | Corps ou paramètres | Réponse utilisée |
|---|---|---|---|
| GET | /produits | q, categorie, prixMin, prixMax facultatifs | 200, cartes triées avec prix, disponibilité, type, délai, stock et coopérative |
| GET | /categories | — | 200, arbre et effectifs |
| POST | /paniers | invité par défaut | 201, identifiant et panier |
| GET | /paniers/{id} | — | 200, lignes, nombre d’articles et sous-total |
| POST | /paniers/{id}/lignes | sku, quantite égale à 1 | 200, panier actualisé |
| DELETE | /paniers/{id}/lignes/{sku} | — | 200, panier sans la ligne |
| POST | /commandes | panier_id, moyen et champ actif éventuel | 201, numéro, statut, total et délai |
| POST | /assistant/questions | question | 200, reponse et sources |

Le lien /docs mène à Swagger. Le détail produit et les opérations de consultation, expédition et annulation de commande restent accessibles par API. Le 204 concerne l’annulation. Le retrait d’une ligne renvoie bien un panier. X-Client-Email est une vérification facultative de démonstration, sans authentification.

## Adaptations du kit

- **HTML B35.** Conservation de l’en-tête, des sections, formulaires, régions polies et pied de page. Ajout de liens de navigation, compteur, prix minimum, pas de 0,01 DH, remise à zéro, erreurs de catégories et relecture du panier. Avant lecture, le montant reste indéterminé et la commande désactivée. Avertissement sur la simulation, champs fictifs requis seulement si visibles, autocomplétion découragée. Question multiligne avec aide et contrôle explicite des longueurs au lieu de tronquer les collages.
- **CSS B36.** Même palette, police, arrondis, cartes et seuil de 900 px. Répartition des filtres sur plusieurs lignes, alignement des actions des cartes, renvoi à la ligne, largeurs minimales, saisie mobile, contraste des bordures, textes et focus, liens et messages vides. Le premier contrôle à 360 px révélait un défilement interne de saisie. Le champ de question peut maintenant se développer verticalement.
- **JavaScript B37.** Conservation des fonctions de formatage, de construction DOM, de parcours de l’arbre et de la clé de stockage. Ajout de délais pour tous les types, indisponibilité explicite, filtres en centimes arrondis et séquences pour les réponses catalogue et assistant. Un résultat tardif ne remplace pas le dernier. Pour les prix usuels du kit, 149,90 DH donne 14990. La recherche arabe est transmise sans traduction. Les noms officiels français ne contiennent pas « طاجين ».
- **Panier.** Un exemplaire local du dernier DTO et uniquement son identifiant dans localStorage sous `soukconnect.panierId`. Sans stockage utilisable, l’identifiant reste en mémoire pendant la page. Création au premier accès ou après un GET du panier en 404. Une panne ou un 404 de ligne ne déclenche pas de création automatique. Les mutations sont sérialisées dans la page. Après une réponse incertaine, le bouton de relecture recharge le panier et les produits.
- **Paiement.** Le formulaire envoie carte avec numero_carte, mobile avec telephone, livraison ou virement seuls. Les saisies sont effacées à l’envoi et au masquage. Les boutons de mutation sont bloqués pendant l’opération. Après succès, relecture du panier et du catalogue filtré. Une panne de relecture conserve la confirmation. Un refus conserve les lignes, le serveur compense le stock. Le domaine calcule la livraison standard et le statut, y compris « payée » pour les moyens à encaissement différé.
- **Erreurs.** Les messages français dépendent du statut. 400 saisie ou panier, 402 refus, 403 accès, 404 ressource, 409 conflit ou quantité, 422 liste ou détail simple, 500 indisponibilité. Aucun détail brut n’est reproduit. Délai réseau de 15 s, réponse vide ou non JSON et confirmation incomplète traités comme des erreurs. Après rupture pendant la commande, le résultat reste incertain. Aucune répétition automatique.
- **Assistant et DOM.** La question nettoyée doit contenir 3 à 300 points de code. La page montre la question, le chargement, le texte reçu et les sources éventuelles. Création explicite des nœuds, textContent, replaceChildren et attributs non exécutables. Des marqueurs HTML dans la question, les cartes, la réponse et la source restent textuels. Aucun appel à Ollama.

## Vérification reproductible et limites

Depuis la racine, utiliser le Python de .venv avec `-m pytest tests/test_m08_frontend.py` pour les contrôles HTTP. Pour la navigation, lancer `-m uvicorn soukconnect.api:app --host 127.0.0.1 --workers 1`, ouvrir / dans un profil vierge et inspecter le réseau. Filtrer à 200 DH, ajouter deux ARG-250, actualiser, commander avec la carte de test du support puis demander « Puis-je payer en espèces ? ». Vérifier 299,80 DH hors livraison, 334,80 DH livrés, trois jours, stock de 38 et citation de paiement.md. Dans le même état, trois TAP-01 dépassent le plafond à la livraison. Le quatrième ajout donne 409. Le paiement à la livraison donne 402. Vérifier le stock et réessayer par virement.

Les preuves externes distinguent les réponses Uvicorn et les erreurs injectées avec Playwright. Chrome sous Windows, cinq dimensions de 360 × 800 à 1440 × 900, navigation par tabulation, libellés, focus, états désactivés, débordements et contrastes ciblés. Le vert sur blanc donne 6,02 pour 1, le gris sur sable 5,40 et l’erreur sur blanc 7,29. Ces vérifications ne constituent pas un audit WCAG exhaustif ou un essai sur appareils physiques.

Le verrou du serveur reste limité à un état et un processus. Le blocage des doubles soumissions concerne un seul document. Aucun mécanisme distribué ni garantie de reprise après paiement. Un redémarrage perd les paniers en mémoire. Le client ne stocke aucune donnée bancaire. Le simulateur mobile du domaine garde son téléphone sur son instance. Aucun usage de données réelles. La page ne synchronise pas automatiquement plusieurs onglets. Les tests Python mesurent le backend, les preuves navigateur couvrent séparément le JavaScript.

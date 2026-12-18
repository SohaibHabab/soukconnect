# SoukConnect — Architecture Decision Records

> TP2 à TP4 · Historique des décisions

## Objectif

Ce registre documente les décisions architecturales de SoukConnect, leurs motivations, les alternatives étudiées et leurs conséquences.

Les décisions sont révisables à mesure que le projet évolue.

## ADR-001 — Architecture monolithique modulaire

**Statut :** retenue pour le TP2.

**Contexte :** SoukConnect doit évoluer progressivement vers une plateforme SaaS complète, maintenue par un développeur unique.

**Alternatives :**
- Monolithe non structuré.
- Microservices.
- Monolithe modulaire.

**Décision :** organiser le domaine métier en trois domaines logiques : Catalogue, Expérience client et Transactions.

**Justification :** réduire la complexité technique tout en séparant les responsabilités.

**Conséquences :** développement et tests simplifiés, sans infrastructure distribuée. Les modules Python conservent les chemins attendus par le support pédagogique.

## ADR-002 — Decimal pour les montants

**Statut :** retenue.

**Contexte :** les calculs financiers nécessitent une représentation décimale fiable.

**Alternatives :**
- float.
- Entiers représentant les centimes.
- Decimal.
- Objet valeur Montant.

**Décision :** utiliser Decimal avec ROUND_HALF_UP et un arrondi au centime.

**Justification :** éviter les approximations binaires de float et respecter les contrats du TP2.

**Conséquences :** validation explicite des montants, refus des valeurs non finies et des prix nuls après arrondi. Un objet valeur Montant pourra être étudié ultérieurement.

## ADR-003 — Encapsulation des invariants métier

**Statut :** retenue.

**Contexte :** les modifications directes des attributs peuvent produire des états métier invalides.

**Décision :** utiliser des attributs internes, des propriétés contrôlées et des méthodes métier.

Les collections sont exposées en lecture seule. Les lignes du panier sont protégées contre les modifications externes non contrôlées.

**Justification :** centraliser les validations et empêcher les contournements accidentels des règles métier.

**Conséquences :** davantage de contrôles explicites, mais un comportement plus prévisible et testable.

## ADR-004 — Réservation transactionnelle du stock

**Statut :** retenue.

**Contexte :** une commande peut contenir plusieurs produits dont les stocks évoluent indépendamment.

**Alternatives :**
- Réserver dès l'ajout au panier.
- Réserver sans restauration en cas d'échec.
- Réserver à la création de la commande avec restauration.

**Décision :** le panier vérifie la disponibilité. La commande effectue les réservations selon le principe tout ou rien.

**Justification :** éviter les réservations inutiles et les modifications partielles du stock.

**Conséquences :** toute réservation déjà effectuée doit être restaurée si la création échoue. Cette garantie concerne le modèle en mémoire sans concurrence.

## ADR-005 — Conservation des montants historiques

**Statut :** retenue.

**Contexte :** les prix du catalogue et les tarifs de livraison peuvent évoluer après une commande.

**Décision :** figer le prix unitaire, la quantité et les frais de livraison au moment de la création de la commande.

**Justification :** garantir la stabilité du montant facturé.

**Conséquences :** les calculs utilisent les valeurs enregistrées. La référence au produit reste nécessaire pour la restitution du stock, sans garantir son immuabilité profonde.

## ADR-006 — Machine à états par table de transitions

**Statut :** retenue.

**Alternatives :**
- Conditions dispersées dans les méthodes.
- State Pattern.
- Table de transitions.

**Décision :** centraliser les transitions autorisées dans TRANSITIONS.

**Justification :** rendre les règles du cycle de vie explicites, lisibles et testables sans multiplier les classes.

**Conséquences :** les actions interdites déclenchent TransitionInterdite. L'historique est modifié uniquement lors des transitions autorisées.

## ADR-007 — Identité métier stable

**Statut :** retenue avec une limite connue.

**Décision :**
- Produit : identité fondée sur le SKU.
- Client : identité fondée sur l'adresse électronique normalisée.
- Commande : numéro unique dans le processus courant.

**Justification :** conserver des identifiants simples et compatibles avec le TP2.

**Limite :** l'unicité globale des SKU et la persistance des numéros nécessiteront un catalogue centralisé ou une base de données.

## ADR-008 — Stratégie de développement incrémental

**Statut :** retenue.

**Décision :** développer les fonctionnalités progressivement, sur des branches dédiées, avec des tests automatisés et des commits conventionnels.

Chaque TP se termine par une pull request et une étiquette de livraison.

**Justification :** faciliter la maintenance, la traçabilité et la validation pédagogique.

## ADR-009 — Utilisation responsable de l'intelligence artificielle

**Statut :** retenue.

**Décision :** utiliser les assistants IA pour les explications, la conception autorisée, les propositions de tests et les revues techniques, conformément à la charte du module M114.

Les usages en zone orange et les usages notables en zone verte sont documentés dans IA.md.

**Justification :** conserver la maîtrise humaine des décisions et du code.

**Conséquences :** aucune recommandation IA n'est acceptée automatiquement. Aucun code non compris ne doit être commité.

## ADR-010 — Refus de la surarchitecture

**Statut :** retenue.

**Décision :** ne pas introduire prématurément les microservices, CQRS, Event Sourcing, les repositories ou des abstractions sans besoin concret.

**Justification :** une architecture professionnelle doit répondre aux besoins réels, et non accumuler des design patterns.

**Conséquences :** les évolutions techniques sont introduites lorsque les exigences métier les justifient.

## Synthèse de l'audit architectural du TP2

| Recommandation | Décision |
|---|---|
| Renforcer l'encapsulation | Acceptée |
| Restaurer les réservations partielles | Acceptée |
| Figer les frais de livraison | Acceptée |
| Interdire l'annulation après paiement | Rejetée : incompatible avec le contrat du TP2 |
| Vider le panier séparément | Rejetée : incompatible avec le contrat du TP2 |
| Introduire un historique horodaté | Reportée |
| Expirer automatiquement les commandes impayées | Reportée |
| Introduire des patterns supplémentaires | Reportée jusqu'à l'apparition d'un besoin concret |

## Validation

Les décisions seront confrontées aux tests automatisés et aux exigences des prochains TP.

Ce registre décrit les choix de conception. Il ne constitue pas une preuve que leur implémentation est déjà validée.

## ADR-011 — Produit abstrait

**Statut :** retenue pour le TP3.

**Contexte :** Les trois familles partagent une identité et un prix, mais seule une famille gère un stock physique.

**Alternatives :**
- Donner un stock fictif aux produits numériques.
- Séparer les comportements par héritage.

**Décision :** Extraire Produit et rendre le poids et le délai abstraits.

**Justification :** Le panier peut manipuler les trois familles par le même contrat.

**Conséquences :** Les anciennes constructions de produits stockés utilisent ProduitEnStock. La coopérative délègue la valorisation.

## ADR-012 — Paiements et injection de passerelle

**Statut :** retenue pour le TP3.

**Contexte :** Les quatre moyens diffèrent par leurs contrôles et le moment de l’encaissement.

**Alternatives :**
- Sélectionner le moyen dans Commande.
- Déléguer à une ABC et injecter une passerelle par protocole.

**Décision :** Fournir le moyen à payer et la passerelle à PaiementCarte.

**Justification :** Une passerelle locale peut simuler un refus de manière déterministe.

**Conséquences :** Le reçu distingue acceptation et encaissement. Aucun service bancaire réel n’est utilisé.

## ADR-013 — Strategy pour les remises

**Statut :** retenue pour le TP3.

**Contexte :** Le tarif dépend du choix de l’appelant.

**Alternatives :**
- Imposer la remise selon le client.
- Injecter une PolitiqueRemise.

**Décision :** Appliquer la stratégie au brut une fois et utiliser SansRemise uniquement si la politique est absente.

**Justification :** Une stratégie personnalisée peut être utilisée sans héritage.

**Conséquences :** Le constructeur refuse avant réservation tout net non décimal, non fini, hors centime, nul, négatif ou supérieur au brut.

## ADR-014 — Historique de la commande

**Statut :** retenue pour le TP3.

**Contexte :** Le catalogue et les tarifs peuvent évoluer après validation.

**Alternatives :**
- Recalculer les valeurs à chaque consultation.
- Figer les conditions à la création.

**Décision :** Conserver les prix unitaires, le net, le poids cumulé, le délai maximal et les frais.

**Justification :** Une mutation de stratégie ou de produit ne doit pas changer les conditions convenues.

**Conséquences :** Les calculs précèdent la réservation atomique du constructeur. Un échec de réservation entraîne une restauration en ordre inverse.

## ADR-015 — Transition avant débit

**Statut :** retenue pour le TP3.

**Contexte :** Un deuxième appel au paiement peut produire un effet externe.

**Alternatives :**
- Vérifier le statut après le débit.
- Contrôler la transition avant tout appel au moyen.

**Décision :** Vérifier PAYEE, demander le paiement, conserver le reçu puis changer le statut.

**Justification :** Une transition interdite ne doit produire aucun débit.

**Conséquences :** Un refus conserve les réservations pour une nouvelle tentative. La protection séquentielle ne garantit ni concurrence sûre ni idempotence distribuée.


## ADR-016 — Préparation FIFO

**Statut :** retenue pour le TP4.

**Contexte :** Les commandes acceptées sont préparées dans leur ordre d’arrivée.

**Alternatives :** Liste avec retrait en tête ou deque.

**Décision :** Utiliser deque pour FileCommandes et conserver FileChainee à des fins pédagogiques.

**Justification :** Le retrait en tête évite le décalage des éléments.

**Conséquences :** La recherche de position reste linéaire. Le statut est contrôlé à l’admission.

## ADR-017 — Actions du panier et deux piles

**Statut :** retenue pour le TP4.

**Contexte :** Une modification peut être annulée puis rétablie sous réserve du stock disponible.

**Alternatives :** Copier tout le panier ou enregistrer des actions réversibles.

**Décision :** Associer à chaque pile un ensemble des identifiants des actions. Refuser une instance déjà inscrite dans l’une des piles avant son exécution. Transférer l’action et son identifiant ensemble après succès.

**Justification :** Une seconde inscription de la même instance écrasait les données d’annulation. Comparer les identifiants accepte les objets non hachables et distingue deux instances de même valeur.

**Conséquences :** Le contrôle coûte O(1) en moyenne et les ensembles occupent O(h) pour h entrées. Supprimer r rétablissements coûte O(r) et libère leurs identifiants. Une action reste disponible après une erreur. Chaque historique est indépendant et ne contrôle ni les modifications externes ni le partage entre historiques.

## ADR-018 — Index du catalogue et des publications

**Statut :** retenue pour le TP4.

**Contexte :** Les lectures par SKU et le contrôle des doublons sont fréquents.

**Alternatives :** Parcourir les produits ou conserver des index en mémoire.

**Décision :** Combiner dictionnaire par SKU, listes par nom de coopérative et ensemble local de SKU publiés.

**Justification :** Les accès directs préservent l’ordre de publication sans parcourir tout le catalogue.

**Conséquences :** Les index utilisent de la mémoire supplémentaire. Les homonymes sont regroupés et les retraits doivent synchroniser les index.

# SoukConnect — Cycle de vie des commandes

> TP3 · Réservation et paiement

## 1. Objectif

Garantir la cohérence des commandes, la protection du stock et la stabilité des montants facturés.

## 2. Machine à états

```mermaid
stateDiagram-v2
    direction LR

    [*] --> EN_ATTENTE : Creation

    EN_ATTENTE --> PAYEE : payer(moyen)
    EN_ATTENTE --> ANNULEE : annuler()

    PAYEE --> EXPEDIEE : expedier()
    PAYEE --> ANNULEE : annuler()

    EXPEDIEE --> LIVREE : livrer()

    LIVREE --> [*]
    ANNULEE --> [*]
```

## 3. Table des transitions

| Statut actuel | Statuts autorisés |
|---|---|
| EN_ATTENTE | PAYEE, ANNULEE |
| PAYEE | EXPEDIEE, ANNULEE |
| EXPEDIEE | LIVREE |
| LIVREE | Aucun |
| ANNULEE | Aucun |

Toute transition non autorisée déclenche une exception TransitionInterdite.

Une transition refusée ne modifie ni le statut, ni l'historique, ni le stock.

## 4. Création transactionnelle et tentative de paiement

```mermaid
sequenceDiagram
    actor A as Acheteur
    participant C as Commande
    participant P as Panier
    participant R as PolitiqueRemise
    participant S as Produits
    participant M as MoyenPaiement
    A->>C: depuis_panier(panier, remise)
    C->>P: Lire les lignes du panier non vide
    C->>C: Figer les prix et calculer le brut
    C->>R: appliquer(brut)
    R-->>C: Net
    C->>C: Valider le net et figer poids, délai et frais
    C->>S: Réserver les lignes dans l’ordre
    alt Réservation partielle en échec
        C->>S: Libérer les réservations réussies en sens inverse
        C-->>A: Exception, panier intact
    else Réservation complète
        C->>C: Attribuer le numéro
        C->>P: vider()
        C-->>A: Commande en attente
        loop Tentative initiale puis nouvelle tentative éventuelle après refus
            A->>C: payer(moyen)
            C->>C: Vérifier la transition vers PAYEE
            alt Transition interdite
                C-->>A: TransitionInterdite avant débit
            else Transition autorisée
                C->>M: payer(total)
                alt Refus
                    M-->>C: PaiementRefuse
                    C-->>A: Refus, stock réservé et historique intact
                else Acceptation
                    M-->>C: RecuPaiement
                    C->>C: Conserver le reçu et passer à PAYEE
                    C-->>A: Reçu
                end
            end
        end
    end
```

Une erreur de remise interrompt la création avant le premier appel à `reserver`. Un refus de paiement survient après la création. La commande existe déjà et le panier est vide. L’acheteur peut réessayer ou annuler.

## 5. Garanties transactionnelles

### Création réussie

- Toutes les quantités demandées sont réservées.
- Les prix unitaires, le net après remise, le poids total, le délai maximal et les frais sont figés.
- La commande reçoit un numéro.
- Le statut initial est EN_ATTENTE.
- Le panier est vidé.

### Création échouée

- Les réservations déjà effectuées sont restaurées.
- Le panier conserve son contenu.
- Aucune commande valide n'est retournée.
- L'exception métier est propagée.

## 6. Annulation

Une commande peut être annulée avant son expédition.

L'annulation restitue les quantités réservées une seule fois.

Une seconde tentative d'annulation est refusée sans modification du stock.

Une annulation depuis PAYEE conserve le reçu. Aucun remboursement réel n’est effectué.

## 7. Intégrité financière

Le montant d'une commande est calculé à partir de ses propres lignes, et non des prix courants du catalogue.

Les frais de livraison sont déterminés au moment de la création :

- Poids nul ou net après remise strictement supérieur à 500 DH : livraison gratuite.
- Poids positif et net inférieur ou égal à 500 DH : livraison de 35 DH.

Une modification ultérieure des tarifs ne doit pas modifier le montant d'une commande existante.

## 8. Traçabilité

L'historique conserve la succession des statuts traversés par la commande.

Il est consultable en lecture seule et ne peut être modifié que par une transition autorisée.

`PAYEE` indique que le moyen a accepté la demande. Le reçu immuable indique si le montant a été encaissé dans la simulation. Un virement ou un paiement à la livraison reste à encaisser.

## 9. Limites du TP3

Les garanties transactionnelles concernent une exécution en mémoire, sans accès concurrent.

Une future version devra introduire :

- Des transactions de base de données.
- Le contrôle des accès concurrents au stock.
- L'expiration des commandes non payées.
- La gestion réelle des remboursements.
- Le suivi des expéditions par coopérative.

Ces évolutions sont volontairement reportées afin de conserver un modèle métier simple et testable.

## 10. Validation

Les scénarios de création, de refus et d’annulation sont reliés aux règles RM-CMD-001 à 013, RM-FIN-005 à 009 et RM-PAY-001 à 007 dans la [stratégie de tests](strategie_tests.md).

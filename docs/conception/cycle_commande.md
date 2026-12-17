# SoukConnect — Cycle de vie des commandes

> Version 0.2 · TP2 — Order Management

## 1. Objectif

Garantir la cohérence des commandes, la protection du stock et la stabilité des montants facturés.

## 2. Machine à états

```mermaid
stateDiagram-v2
    direction LR

    [*] --> EN_ATTENTE : Creation

    EN_ATTENTE --> PAYEE : payer()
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

## 4. Création transactionnelle

```mermaid
sequenceDiagram
    actor Acheteur
    participant Panier
    participant Commande
    participant Produit

    Acheteur->>Commande: depuis_panier(panier)
    Commande->>Panier: Consulter les lignes

    alt Panier vide
        Commande-->>Acheteur: PanierVide
    else Panier non vide
        loop Chaque ligne
            Commande->>Produit: reserver(quantite)
            Produit-->>Commande: Resultat
        end

        alt Toutes les reservations reussissent
            Commande->>Commande: Figer prix et livraison
            Commande->>Commande: Initialiser la commande
            Commande->>Panier: vider()
            Commande-->>Acheteur: Commande EN_ATTENTE
        else Une reservation echoue
            loop Reservations deja effectuees
                Commande->>Produit: liberer(quantite)
            end
            Commande-->>Acheteur: StockInsuffisant
        end
    end
```

## 5. Garanties transactionnelles

### Création réussie

- Toutes les quantités demandées sont réservées.
- Les prix unitaires et les frais de livraison sont figés.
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

Au TP2, l'annulation d'une commande payée est autorisée conformément au sujet. Le remboursement financier réel sera traité lors d'une évolution ultérieure.

## 7. Intégrité financière

Le montant d'une commande est calculé à partir de ses propres lignes, et non des prix courants du catalogue.

Les frais de livraison sont déterminés au moment de la création :

- Sous-total supérieur à 500 DH : livraison gratuite.
- Sous-total inférieur ou égal à 500 DH : livraison de 35 DH.

Une modification ultérieure des tarifs ne doit pas modifier le montant d'une commande existante.

## 8. Traçabilité

L'historique conserve la succession des statuts traversés par la commande.

Il est consultable en lecture seule et ne peut être modifié que par une transition autorisée.

## 9. Limites du TP2

Les garanties transactionnelles concernent une exécution en mémoire, sans accès concurrent.

Une future version devra introduire :

- Des transactions de base de données.
- Le contrôle des accès concurrents au stock.
- L'expiration des commandes non payées.
- La gestion réelle des remboursements.
- Le suivi des expéditions par coopérative.

Ces évolutions sont volontairement reportées afin de conserver un modèle métier simple et testable.

## 10. Validation

Règles associées : RM-CMD-001 à RM-CMD-011 et RM-FIN-005 à RM-FIN-007.

Les comportements décrits devront être confirmés par les tests automatisés.

**État :** contrat de conception, implémentation à venir.
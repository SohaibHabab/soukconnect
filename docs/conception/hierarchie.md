# Héritage et interfaces (TP3)

Une commande peut regrouper deux tajines de 2,5 kg, un tapis de 6 kg fabriqué en 21 jours et un cours numérique. Elle pèse 11 kg et son délai est de 24 jours. Seuls les tajines diminuent le stock physique. Ces trois résultats proviennent du même parcours des lignes et des opérations propres à chaque produit.

## Produits et lignes de commande

```mermaid
classDiagram
    class Produit {
        <<abstract>>
        +str sku
        +str nom
        +Decimal prix
        +Decimal poids_kg
        +delai_livraison_jours() int*
        +est_disponible(quantite) bool
        +verifier_disponibilite(quantite) void
        +reserver(quantite) void
        +liberer(quantite) void
        +valeur_stock() Decimal
    }
    note for Produit "poids_kg est une propriété abstraite en lecture seule"
    class ProduitEnStock {
        +int stock
        -Decimal _poids_kg
        +reapprovisionner(quantite) void
        +valeur_stock() Decimal
    }
    class ProduitSurMesure {
        -int _delai_fabrication_jours
        -Decimal _poids_kg
        +delai_livraison_jours() int
    }
    class ProduitNumerique {
        +Decimal poids_kg
        +delai_livraison_jours() int
    }
    class LigneCommande {
        <<immutable>>
        +int quantite
        +Decimal prix_unitaire
        +sous_total() Decimal
    }
    class Commande {
        +poids_kg() Decimal
        +delai_livraison_jours() int
    }
    Produit <|-- ProduitEnStock
    Produit <|-- ProduitSurMesure
    Produit <|-- ProduitNumerique
    Commande "1" *-- "1..*" LigneCommande
    LigneCommande --> "1" Produit : référence
```

Le SKU détermine l’égalité et le hachage. La classe de base valide les quantités, accepte toute quantité valide et valorise le stock à zéro. Le sur-mesure et le numérique héritent de ces comportements. Seul `ProduitEnStock` contrôle et modifie une quantité disponible. La coopérative additionne les valeurs retournées par chaque produit.

## Paiements et passerelle

```mermaid
classDiagram
    class MoyenPaiement {
        <<abstract>>
        +str libelle
        +payer(montant) RecuPaiement*
        -_verifier_montant(montant) void$
    }
    class PasserelleBancaire {
        <<Protocol>>
        +debiter(jeton, montant) str
    }
    class PasserelleSimulee {
        +Decimal plafond
        +list operations
        +debiter(jeton, montant) str
    }
    class RecuPaiement {
        <<frozen_dataclass>>
        +str moyen
        +Decimal montant
        +str reference
        +bool encaisse
    }
    MoyenPaiement <|-- PaiementCarte
    MoyenPaiement <|-- PaiementVirement
    MoyenPaiement <|-- PaiementLivraison
    MoyenPaiement <|-- PaiementMobile
    PaiementCarte --> PasserelleBancaire : passerelle injectée
    PasserelleBancaire <|.. PasserelleSimulee
    MoyenPaiement ..> RecuPaiement : retourne
    Commande ..> MoyenPaiement : payer
    Commande --> "0..1" RecuPaiement : conserve
```

Le moyen est fourni à chaque tentative. Une carte conserve sa passerelle et les quatre derniers chiffres. La simulation utilise un jeton fictif. Le contrôle de Luhn ne confirme ni l’existence de la carte ni la capacité de paiement.

## Strategy et remises

```mermaid
classDiagram
    class PolitiqueRemise {
        <<Protocol>>
        +appliquer(montant) Decimal
    }
    class RemiseRamadan {
        +Decimal TAUX
    }
    class RemisePro {
        +Decimal TAUX
    }
    PolitiqueRemise <|.. SansRemise
    PolitiqueRemise <|.. RemiseRamadan
    PolitiqueRemise <|.. RemisePro
    Commande ..> PolitiqueRemise : injection à la création
    Commande ..> SansRemise : défaut si None
```

L’appelant choisit la politique. Pour 550 DH de marchandises physiques, `RemiseRamadan` donne 467,50 DH nets. Les 35 DH de livraison portent le total à 502,50 DH. La commande conserve le montant net sans garder la stratégie.

## ABC et Protocol

Les triangles reliés par un trait continu indiquent un héritage explicite. Une classe issue de `Produit` doit concrétiser la propriété `poids_kg` et la méthode de délai pour être instanciable. L’ABC `MoyenPaiement` impose de définir `payer` et fournit un contrôle commun du montant que chaque implémentation appelle.

Le triangle en pointillé représente une conformité structurelle. Une passerelle peut fournir `debiter` et une politique peut fournir `appliquer` sans hériter du protocole. Un analyseur statique peut vérifier leurs signatures. Les annotations seules ne contrôlent pas les objets à l’exécution. Le constructeur vérifie donc explicitement le montant renvoyé par la politique. La flèche simple en pointillé indique une dépendance ponctuelle.

## SOLID dans le dépôt

| Principe | Exemple observable |
|---|---|
| SRP | Le produit gère sa disponibilité, la politique calcule le net, le moyen produit le reçu et la commande coordonne les transitions. |
| OCP | Le moyen local `PaiementTest` dans les tests de commande accepte un paiement sans changement de `Commande`. |
| LSP | Panier et commande utilisent les mêmes opérations pour les trois familles. Toutes refusent les quantités invalides, y compris sans stock. |
| ISP | Une passerelle fournit seulement `debiter`. Une remise fournit seulement `appliquer`. |
| DIP | La carte reçoit une passerelle et la commande reçoit une politique et un moyen via leurs contrats. |

Les tests illustrent ces choix pour des cas concrets. Ils ne prouvent pas la conformité universelle de toute extension future.

## Garanties et limites du TP3

Le constructeur fige les prix unitaires, le net après remise, le poids, le délai et les frais avant de réserver. Le net doit être un Decimal fini au centime, strictement positif et au plus égal au brut. Une réservation partielle échouée est défaite en ordre inverse. Le panier est vidé seulement en cas de succès.

Le contrôle de transition précède le débit. Un refus permet une nouvelle tentative. `PAYEE` signale une acceptation et le reçu indique si la simulation a encaissé le montant. L’annulation conserve le reçu et restitue le stock sans remboursement bancaire. Le contrôle séquentiel ne garantit ni sécurité concurrente ni idempotence distribuée.

Voir le [cycle de commande](cycle_commande.md), les [décisions](decisions.md) et la [stratégie de tests](strategie_tests.md).

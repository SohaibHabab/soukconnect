# SoukConnect — Modèle objet

## Architecture du domaine métier

Version 0.2 — Modèle révisé après audit architectural.
```mermaid
classDiagram
    direction LR

    namespace Catalogue {
        class Cooperative {
            -str nom
            -str ville
            -list~Produit~ produits
            +publier(produit) void
            +valeur_stock() Decimal
        }

        class Produit {
            -str sku
            -str nom
            -Decimal prix
            -int stock
            -Cooperative cooperative
            +reserver(quantite) void
            +liberer(quantite) void
            +reapprovisionner(quantite) void
            +est_disponible(quantite) bool
            +verifier_disponibilite(quantite) void
        }
    }

    namespace ExperienceClient {
        class Client {
            -str nom
            -str email
            -str ville
            -bool professionnel
            +est_pro() bool
        }

        class Panier {
            -Client client
            -dict lignes
            +ajouter(produit, quantite) void
            +retirer(produit, quantite) void
            +changer_quantite(produit, quantite) void
            +quantite_de(produit) int
            +nombre_articles() int
            +sous_total() Decimal
            +est_vide() bool
            +vider() void
        }

        class LignePanier {
            <<immutable>>
            +Produit produit
            +int quantite
            +sous_total() Decimal
        }
    }

    namespace Transactions {
        class Commande {
            -str numero
            -Client client
            -StatutCommande statut
            -tuple lignes
            -list historique
            -Decimal frais_livraison_figes
            +depuis_panier(panier) Commande$
            +payer() void
            +expedier() void
            +livrer() void
            +annuler() void
            +sous_total() Decimal
            +frais_livraison() Decimal
            +total() Decimal
            -_changer_statut(nouveau) void
        }

        class LigneCommande {
            <<immutable>>
            +Produit produit
            +Decimal prix_unitaire
            +int quantite
            +sous_total() Decimal
        }

        class StatutCommande {
            <<enumeration>>
            EN_ATTENTE
            PAYEE
            EXPEDIEE
            LIVREE
            ANNULEE
        }
    }

    Cooperative "0..1" o-- "0..*" Produit : publie
    Client "1" -- "0..*" Panier : possede
    Panier "1" *-- "0..*" LignePanier : contient
    LignePanier --> Produit : reference
    Client "1" -- "0..*" Commande : passe
    Commande "1" *-- "1..*" LigneCommande : contient
    LigneCommande --> Produit : reference
    Commande --> StatutCommande : statut
    Commande ..> Panier : creation

    style Cooperative fill:#134E4A,stroke:#2DD4BF,color:#FFFFFF
    style Produit fill:#134E4A,stroke:#2DD4BF,color:#FFFFFF
    style Client fill:#1E3A8A,stroke:#60A5FA,color:#FFFFFF
    style Panier fill:#1E3A8A,stroke:#60A5FA,color:#FFFFFF
    style LignePanier fill:#1E3A8A,stroke:#60A5FA,color:#FFFFFF
    style Commande fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF
    style LigneCommande fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF
    style StatutCommande fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF
```
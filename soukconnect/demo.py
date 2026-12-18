"""Demonstration du parcours d'achat SoukConnect."""

from decimal import Decimal

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.outils import formater_prix
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


def main() -> None:
    print("=" * 60)
    print("SOUKCONNECT | Moroccan Artisan Marketplace")
    print("TP3 - Commande et paiement simulé")
    print("=" * 60)

    # 1. Catalogue de la cooperative
    mogador = Cooperative("Coopérative Argan Mogador", "Essaouira")

    huile = ProduitEnStock(
        "ARG-250",
        "Huile d'argan 250 ml",
        Decimal("149.90"),
        20,
        mogador,
    )

    amlou = ProduitEnStock(
        "ARG-310",
        "Amlou aux amandes 300 g",
        Decimal("89.00"),
        12,
        mogador,
    )

    mogador.publier(huile)
    mogador.publier(amlou)

    print("\n[1] CATALOGUE")
    print(f"Cooperative : {mogador}")
    print(f"Produits publies : {len(mogador.produits)}")
    print(f"Valeur du stock : {formater_prix(mogador.valeur_stock())}")

    # 2. Creation du client et du panier
    client = Client("Youssef Alaoui", "youssef@example.ma", "Casablanca")

    panier = Panier(client)
    panier.ajouter(huile, 2)
    panier.ajouter(amlou)

    print("\n[2] PANIER")
    print(f"Client : {client.nom}")
    print(f"Nombre d'articles : {panier.nombre_articles()}")
    print(f"Sous-total : {formater_prix(panier.sous_total())}")

    # 3. Reservation et paiement simule
    commande = Commande.depuis_panier(panier)
    recu = commande.payer(PaiementLivraison())

    print("\n[3] COMMANDE")
    print(f"Commande {commande.numero} — {commande.statut.value}")
    print("-" * 60)

    for ligne in commande.lignes:
        print(f"  {ligne.quantite} × {ligne.produit.nom} : {formater_prix(ligne.sous_total())}")

    print("-" * 60)
    print(f"  Livraison : {formater_prix(commande.frais_livraison())}")
    print(f"  Total     : {formater_prix(commande.total())}")

    print(f"Poids total : {commande.poids_kg()} kg")
    print(f"Délai de livraison : {commande.delai_livraison_jours()} jours")
    print(f"Moyen de paiement : {recu.moyen}")
    print(f"Référence : {recu.reference}")
    libelle = "Montant encaissé" if recu.encaisse else "Reste à encaisser"
    print(f"{libelle} : {formater_prix(recu.montant)}")

    # 4. Verification des invariants
    print("\n[4] CONTROLE TRANSACTIONNEL")
    print(f"Stock restant d'huile : {huile.stock}")
    print(f"Stock restant d'amlou : {amlou.stock}")
    print(f"Panier vide : {'Oui' if panier.est_vide() else 'Non'}")

    historique = " -> ".join(statut.value for statut in commande.historique)
    print(f"Historique : {historique}")
    print(f"Valeur du stock restant : {formater_prix(mogador.valeur_stock())}")

    print("\n" + "=" * 60)
    print("SOUKCONNECT | Fin de la demonstration")
    print("=" * 60)


if __name__ == "__main__":
    main()

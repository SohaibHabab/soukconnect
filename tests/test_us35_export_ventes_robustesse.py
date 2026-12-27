"""US-35 · Sélection, montants historiques et intégrité des ventes."""

import csv
from decimal import Decimal
from io import StringIO

import pytest

from soukconnect.catalogue import Catalogue
from soukconnect.commande import Commande, LigneCommande
from soukconnect.cooperative import Cooperative
from soukconnect.export_ventes import ExportCSV, ExportTexte
from soukconnect.paiement import PaiementLivraison, PaiementVirement
from soukconnect.panier import Panier
from soukconnect.produit import ProduitNumerique, ProduitSurMesure
from soukconnect.remise import RemiseRamadan

ENTETE = "commande;sku;quantite;montant"
VIDE = "0 ligne(s) vendue(s), total 0.00 DH"


def test_sans_commande(mogador):
    assert ExportCSV().exporter([], mogador.nom).splitlines() == [ENTETE]
    assert ExportTexte().exporter([], mogador.nom) == VIDE


@pytest.mark.parametrize(
    ("etapes", "vendue"),
    [
        ((), False),
        (("annuler",), False),
        (("payer",), True),
        (("payer", "annuler"), False),
        (("payer", "expedier"), True),
        (("payer", "expedier", "livrer"), True),
    ],
)
def test_statut_courant_meme_si_recu_conserve(commande_en_attente, mogador, etapes, vendue):
    commande = commande_en_attente
    for etape in etapes:
        if etape == "payer":
            assert not commande.payer(PaiementLivraison()).encaisse
        else:
            getattr(commande, etape)()
    lignes = ExportCSV().exporter([commande], mogador.nom).splitlines()
    assert lignes == ([ENTETE, f"{commande.numero};ARG-250;2;299.80"] if vendue else [ENTETE])
    resume = ExportTexte().exporter([commande], mogador.nom)
    assert resume == ("1 ligne(s) vendue(s), total 299.80 DH" if vendue else VIDE)


def test_filtrage_exact_par_ligne_et_caracteres_speciaux(youssef, mogador, huile, tajine):
    autre = Cooperative('Étoile, "أمل";\nSud', "Agadir")
    cours = ProduitNumerique("NUM-44", "Atelier", Decimal("9.05"), autre)
    panier = Panier(youssef)
    for produit in (huile, cours, tajine):
        panier.ajouter(produit, 1)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementVirement())

    export = ExportCSV()
    assert export.exporter([commande], mogador.nom).splitlines() == [
        ENTETE,
        f"{commande.numero};ARG-250;1;149.90",
    ]
    contenu = export.exporter([commande], autre.nom)
    assert list(csv.reader(StringIO(contenu), delimiter=";")) == [
        ENTETE.split(";"),
        [commande.numero, "NUM-44", "1", "9.05"],
    ]
    assert contenu.encode("utf-8").startswith(b"commande;")
    assert ExportTexte().exporter([commande], autre.nom) == "1 ligne(s) vendue(s), total 9.05 DH"
    assert ExportTexte().exporter([commande], "Étoile") == VIDE


def test_prix_fige_apres_retrait_et_renommage(commande_en_attente, huile, mogador):
    catalogue = Catalogue()
    catalogue.ajouter(huile)
    commande_en_attente.payer(PaiementLivraison())
    huile.prix = Decimal("0.10")
    huile.nom = 'Huile, "été";\nزيت'
    catalogue.retirer(huile.sku)
    contenu = ExportCSV().exporter([commande_en_attente], mogador.nom)
    assert contenu.splitlines() == [ENTETE, f"{commande_en_attente.numero};ARG-250;2;299.80"]
    assert huile.sku not in catalogue


def test_ordre_iterable_unique_et_absence_de_double_comptage(youssef, huile, mogador):
    tapis = ProduitSurMesure("TAP-34", "Tapis", Decimal("50"), 7, Decimal("1"), mogador)
    panier = Panier(youssef)
    panier.ajouter(huile, 1)
    a = Commande.depuis_panier(panier)
    panier.ajouter(tapis, 2)
    panier.ajouter(huile, 3)
    b = Commande.depuis_panier(panier)
    for commande in (a, b):
        commande.payer(PaiementVirement())
    commandes = [b, a, b]
    assert ExportCSV().exporter(iter(commandes), mogador.nom).splitlines() == [
        ENTETE,
        f"{b.numero};TAP-34;2;100.00",
        f"{b.numero};ARG-250;3;449.70",
        f"{a.numero};ARG-250;1;149.90",
    ]
    resume = ExportTexte().exporter(iter(commandes), mogador.nom)
    assert resume == "3 ligne(s) vendue(s), total 699.60 DH"


def test_deux_lignes_distinctes_du_meme_sku(youssef, huile, mogador):
    lignes = [LigneCommande(huile, Decimal(p), 1) for p in ("0.10", "0.20")]
    commande = Commande(youssef, lignes)
    commande.payer(PaiementLivraison())
    assert ExportTexte().exporter([commande], mogador.nom) == "2 ligne(s) vendue(s), total 0.30 DH"


def test_lignes_brutes_sans_frais_ni_ventilation_de_remise(youssef, huile, mogador):
    panier = Panier(youssef)
    panier.ajouter(huile, 1)
    commande = Commande.depuis_panier(panier, remise=RemiseRamadan())
    commande.payer(PaiementLivraison())
    assert commande.sous_total() == Decimal("127.42")
    assert commande.frais_livraison() == Decimal("35")
    assert (
        ExportTexte().exporter([commande], mogador.nom) == "1 ligne(s) vendue(s), total 149.90 DH"
    )


def test_export_repetable_sans_mutation_ni_donnees_client(commande_en_attente, huile, mogador):
    commande = commande_en_attente
    recu = commande.payer(PaiementVirement())
    commandes = [commande]
    mogador.publier(huile)

    def etat():
        return (
            commande.statut,
            commande.historique,
            commande.lignes,
            commande.total(),
            mogador.produits,
            huile.stock,
            huile.prix,
            huile.nom,
            commande.recu,
        )

    avant = etat()
    for export in (ExportCSV(), ExportTexte()):
        contenu = export.exporter(commandes, mogador.nom)
        assert contenu == export.exporter(commandes, mogador.nom)
        client = commande.client
        for champ in (client.nom, client.email, client.ville, recu.reference, recu.moyen):
            assert champ not in contenu
    assert commandes == [commande]
    assert commande.recu is recu
    assert etat() == avant

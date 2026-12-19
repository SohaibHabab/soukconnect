# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).



## Auteur du projet

| Nom | Compte GitHub | Rôle |
| --- | --- | --- |
| Sohaib HABAB | [@SohaibHabab](https://github.com/SohaibHabab) | Owner et développeur |

## Fonctionnalités

Une coopérative publie des produits en stock, sur mesure ou numériques. Le panier vérifie leur disponibilité et la commande réserve le stock, applique une remise facultative et fige les conditions de livraison. Quatre moyens de paiement simulés produisent des reçus. Aucun débit bancaire réel n’est effectué.

Le TP4 ajoute l’annulation et le rétablissement dans le panier, une file de préparation des commandes acceptées et un catalogue indexé par SKU et nom de coopérative. Chaque historique refuse la réinscription d’une action encore présente dans l’une de ses deux piles. Pour rejouer une action annulée, utiliser `retablir()`. Voir les [structures linéaires](docs/conception/structures_lineaires.md) et le [rapport de mesures](docs/mesures/predictions_tp4.md).

Le TP5 organise les catégories en arbre et permet de rechercher des produits dans une fourchette de prix, bornes incluses. Le [rapport de mesures](docs/mesures/rapport_tp5.md) compare le filtre linéaire, l’arbre binaire de recherche et une liste triée avec `bisect`.

Consulter la [documentation technique](docs/README.md) et le [journal IA](IA.md).

## Installer le projet

Python 3.12 minimum. Le TP5 a été vérifié sous Windows avec Python 3.13.15 et sous Linux avec Python 3.12.16 et 3.13.5.

```powershell
git clone https://github.com/SohaibHabab/soukconnect.git
cd soukconnect
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Démonstration et vérifications dans l'environnement activé

```powershell
python -m soukconnect.demo
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

Les 340 tests comprennent les 294 cas du TP4, les 34 cas officiels du TP5 et 12 cas sur les catégories (6 sur le renommage et 6 sur les SKU). Voir la [répartition des cas](docs/conception/strategie_tests.md).

Les mesures se lancent depuis la racine du dépôt. Les temps dépendent de la machine.

- TP4 · `python -m mesures.mesure_tp4`
- TP5 · `python -m mesures.bench_tp5`. Chaque exécution remplace le [CSV](docs/mesures/resultats_tp5.csv) et la [courbe](docs/mesures/courbe_tp5.png). Utiliser une copie de travail distincte pour conserver les mesures du rapport.

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure des TP4 et TP5
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces — livré sous le tag `tp3`
- [x] TP4 · Structures linéaires — livré sous le tag `tp4`
- [ ] TP5 · Arbres et complexité — code et mesures prêts pour la revue
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## Organisation du développement

Le projet SoukConnect est développé et maintenu par Sohaib HABAB.

Le développement suit une organisation basée sur Git :

- Une branche main stable.
- Une branche dédiée à chaque fonctionnalité.
- Des commits clairs et structurés.
- Des pull requests avant chaque fusion.
- Des tests automatiques avec pytest.
- Une vérification de la qualité du code avec Ruff.

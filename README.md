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

Consulter la [documentation technique](docs/README.md) et le [journal IA](IA.md).

## Installer le projet

Python 3.12 minimum. Le TP4 a été vérifié sous Python 3.13.15.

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

La suite de 294 tests comprend les 256 tests du TP3, les 16 tests officiels TP4 et 22 tests de robustesse TP4. Voir la [répartition des cas](docs/conception/strategie_tests.md).

Pour reproduire les mesures depuis la racine, lancer `python -m mesures.mesure_tp4`. Les temps varient selon la machine.

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance du TP4
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces — livré sous le tag `tp3`
- [ ] TP4 · Structures linéaires — implémentation terminée, livraison en préparation
- [ ] TP5 · Arbres et complexité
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

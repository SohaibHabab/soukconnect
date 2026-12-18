# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).



## Auteur du projet

| Nom | Compte GitHub | Rôle |
| --- | --- | --- |
| Sohaib HABAB | [@SohaibHabab](https://github.com/SohaibHabab) | Owner et développeur |

## Fonctionnalités

Une coopérative publie des produits en stock, sur mesure ou numériques. Le panier vérifie leur disponibilité et la commande réserve le stock, applique une remise facultative et fige les conditions de livraison. Quatre moyens de paiement simulés produisent des reçus. Aucun débit bancaire réel n’est effectué.

Consulter la [documentation technique](docs/README.md) et le [journal IA](IA.md).

## Installer le projet

Python 3.12 minimum. Le TP3 a été vérifié sous Python 3.13.15.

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

Les 256 tests du TP3 réussissent, dont 186 cas historiques et 70 nouveaux cas de robustesse ajoutés en M07. Voir la [répartition des cas](docs/conception/strategie_tests.md).

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       futurs scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [ ] TP3 · Héritage et interfaces — implémentation et validation technique terminées (256 tests réussis). Après validation humaine et fusion, le tag `tp3` identifiera la version livrée.
- [ ] TP4 · Structures linéaires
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

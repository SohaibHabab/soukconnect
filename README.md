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

Le TP6 permet d’appliquer un code promotionnel à une commande. Par exemple, le code `BIENVENUE` à 10 % retire 29,98 DH d’un panier de 299,80 DH. Le sous-total après remise est de 269,82 DH. Le code reste valable le jour de son expiration.

Consulter la [documentation technique](docs/README.md) et le [journal IA](IA.md).

## Installer le projet

Python 3.12 minimum. Le TP6 a été vérifié sous Windows avec Python 3.13.15 et sur GitHub Actions sous Linux avec Python 3.12.16 et 3.15.3.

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

Les **377 tests** comprennent 340 cas du TP5, 6 cas de doublures et 31 cas sur les codes promotionnels. La [stratégie de tests](docs/conception/strategie_tests.md) détaille les scénarios et leurs limites.

## Qualité du TP6

Pour vérifier le seuil de 80 % sur les lignes et les branches combinées, lancer cette commande depuis la racine. Ouvrir ensuite `htmlcov/index.html` pour repérer les chemins non couverts.

```powershell
python -m pytest --cov --cov-report=term-missing --cov-report=html --cov-report=xml
```

Résultats de la [PR #7](https://github.com/SohaibHabab/soukconnect/pull/7) au commit [c7fe218](https://github.com/SohaibHabab/soukconnect/commit/c7fe2188c50221e08fd27b3e16f93bd1a563259b) du 20 décembre 2026.

| Contrôle | Résultat | Périmètre |
|---|---|---|
| [GitHub Actions · Python 3.12](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610/job/156263436591) | 377 tests réussis, Ruff conforme, 97,50 % | Couverture globale Pytest |
| [GitHub Actions · Python 3.15](https://github.com/SohaibHabab/soukconnect/actions/runs/50641802610/job/156263436381) | 377 tests réussis, Ruff conforme, 97,49 % | Couverture globale Pytest |
| [SonarQube Cloud](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) | **Quality Gate réussi**, 100 % de couverture et 0 % de duplication | Nouveau code de la PR |

Le [bilan SonarQube](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7) indique zéro nouvelle anomalie de code, zéro point sensible de sécurité et un risque de dépendance de sévérité faible. Le [suivi de Pillow](docs/conception/strategie_tests.md#suivi-de-pillow) décrit la dépendance concernée.

### Tableau de bord SonarQube de la PR #7

[![Quality Gate réussi sur le nouveau code de la PR #7, couverture de 100 % et duplication de 0 %](docs/qualite/sonarqube-tp6-pr7.jpg)](https://sonarcloud.io/dashboard?id=SohaibHabab_soukconnect&pullRequest=7)

Capture du 20 décembre 2026 pour la révision [8507c8f](https://github.com/SohaibHabab/soukconnect/commit/8507c8f40b82d49270b56e8bb1d6665584e6c43d). Les [deux jobs](https://github.com/SohaibHabab/soukconnect/actions/runs/50667165303) ont chacun exécuté les 377 tests avec succès.

## Mesures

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
- [x] TP5 · Arbres et complexité — livré sous le tag [tp5](https://github.com/SohaibHabab/soukconnect/tree/tp5)
- [ ] TP6 · Tests et qualité — [PR #7](https://github.com/SohaibHabab/soukconnect/pull/7) en revue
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

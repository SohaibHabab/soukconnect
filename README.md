# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).



## Auteur du projet

| Nom | Compte GitHub | Rôle |
| --- | --- | --- |
| Sohaib HABAB | [@SohaibHabab](https://github.com/SohaibHabab) | Owner et développeur |

## Installer le projet

```bash
git clone https://github.com/<compte>/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [ ] TP2 · Modèle objet
- [ ] TP3 · Héritage et interfaces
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
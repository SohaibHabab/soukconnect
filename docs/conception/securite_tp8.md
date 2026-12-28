# Sécurité TP8 · Clôture pédagogique avec réserves

Sohaib a validé M10-A et sa correction et autorisé cette clôture pédagogique. La revue défensive M10-B est partielle. Aucun scan Daybreak n’a été exécuté, les avis de dépendances ne sont pas tous à jour et aucune certification n’a été obtenue. Déploiement public déconseillé.

## Conditions de démonstration

Utiliser 127.0.0.1 avec un processus, un profil local et des données exclusivement fictives. Ne saisir aucun moyen de paiement réel. Le navigateur garde un identifiant de panier. L’API contrôle les DTO et partage une instance Etat. Le courriel X-Client-Email est déclaratif. Le verrou ne coordonne pas plusieurs serveurs. Les dépôts sont volatils et les paiements simulés. Le chargement documentaire de production contrôle les quatre FAQ et leurs empreintes. Cette garantie suppose que le code de référence reste intègre.

La [recette M10-A](recette_tp8.md) a exposé un compteur incohérent et une réponse incomplète sur le retour d’un tapis. La correction valide le panier avant affichage et sélectionne deux extraits pour un tapis ambigu. Les 850 tests précédents et 17 tests complémentaires passent. Cette recette fonctionnelle ne lève pas les réserves de sécurité.

## Registre historique M10-B

Extrait du rapport local SHA-256 `72bae27deaf982959db1943acd08a7360c0754b3343959d94e5ef88a06ebb24e`. D désigne une limite connue, E une recommandation, B un risque à vérifier et F un contrôle non exécuté. Gravité pour un usage public, P0 avant ouverture, P1 avant usage réel, P2 pour le durcissement. Chemins Python relatifs à soukconnect.

| ID, catégorie et titre | Gravité, confiance, priorité, statut | Preuve et cause | Conditions et impact | Recommandation |
|---|---|---|---|---|
| B01 · D · Identité | Haute, élevée, P0, limite connue | api.py 105–169, depots.py 24–51, commande.py 113. Courriel facultatif déclaratif, UUID du panier, numéro séquentiel. | En environnement partagé, l’application ne garantit ni propriété des ressources ni autorité sur les actions. | Identité vérifiée côté serveur, droits par objet et par rôle, tests d’autorisation. |
| B02 · D · État volatile | Haute, élevée, P0, limite connue | donnees_demo.py 37, depots.py 21–51, api.py 73–169. Verrou par instance et stockage en mémoire. | Redémarrage ou plusieurs processus. Perte d’état et absence de cohérence interprocessus. | Un seul processus local. Pour un service partagé, persistance transactionnelle et coordination du stock. |
| B03 · D · Paiement simulé | Haute, élevée, P1, limite connue | service_commande.py 17–32, commande.py 218–243, paiement.py 40–128. Compensation locale puis enregistrement et événement après acceptation. | Un futur débit externe suivi d’une panne dépasserait cette garantie. Aucun débit réel testé. | Maintenir la simulation. Avant intégration réelle, idempotence, état durable et rapprochement. |
| B04 · E · Minimisation | Moyenne, élevée, P1, proposé | web/boutique.js 58–61 et paiement.py 115–128. Identifiant persistant et téléphone dans l’objet mobile en mémoire. | Profil partagé ou données réelles. Durée de rétention à définir. Le stockage navigateur observé concerne l’identifiant du panier. | Données fictives, expiration et minimisation des données de paiement. |
| B05 · E · Contrat | Faible, élevée, P2, proposé | schemas.py 60–68, 105–110 et 156–164. Conversions Pydantic. M10-A a observé true converti en 1. | Si un entier strict devient obligatoire, interprétation inattendue. | Documenter les conversions et évaluer la compatibilité avant changement. |
| B06 · E · Erreurs | Faible, élevée, P2, proposé | api.py 181–211. Erreur générique 500, sélection loc, msg et type pour 422, certaines exceptions métier converties en texte. | De futurs messages métier pourraient modifier les données renvoyées. Aucune fuite avérée rapportée ici. | Maintenir des messages publics maîtrisés et des tests de confidentialité. |
| B07 · E · Reproductibilité | Moyenne, élevée, P1, proposé | requirements.txt 1–7, .github/workflows/ci.yml 8–44 et sonar-project.properties 1–8. Versions minimales. | Une installation ultérieure peut différer du poste local. | Contrôler la résolution par version Python et vérifier la CI lors d’une publication autorisée. |
| B08 · B · Avis Pillow | Gravité locale indéterminée, confiance moyenne, P1, à vérifier | requirements.txt 4, dépendance de matplotlib. Pillow 13.0.0 et avis historique ci-dessous. | Aucun usage direct d’ImageMath relevé dans les fichiers du projet. Impact non établi. | Vérifier avis, usages transitifs et versions corrigées avant décision. |
| B09 · F · Daybreak | Non cotée, confiance élevée, P1, suspendu | Session hors code, outil indisponible. | Aucune couverture native du TP8 local. | Reprendre avec l’outil autorisé et les fichiers non suivis, sans transfert non autorisé. |
| B10 · F · Avis actualisés | Non cotée, confiance élevée, P1, incomplet | Environnement hors code, pas de consultation externe pendant M10-B. | Impossible de conclure sur les avis actuels. | Utiliser une base hors ligne actualisée ou autoriser séparément les avis publics. |

## Décisions restantes

Le relevé historique de Pillow 13.0.0 mentionne GHSA-rr9w-vmjp-9cg9 et CVE-2026-137940. Son applicabilité et une éventuelle version corrigée restent à établir. Le risque reste ouvert. pip check vérifie la cohérence des distributions installées, sans établir leur absence de vulnérabilités.

Avant toute extension publique, traiter en priorité identité et autorisations, stockage transactionnel, coordination du stock et minimisation des données. Prévoir la gestion des paiements incertains, une revue des avis actualisée et les contrôles spécialisés manquants. Aucune nouvelle analyse de sécurité en M11-A.

## M11-C · Diagnostic et correction proposée

Sur la PR #15 au commit `b7abdd4b3143920f3655f03daa90f19398103754`, SonarCloud a détecté deux alertes ouvertes : `python:S5863` sur l’assertion de reproductibilité (tests/test_m09_evaluation.py, L80) et `python:S5332` sur le transport optionnel Ollama (soukconnect/assistant.py, L236). Le Quality Gate était FAILED (fiabilité C, sécurité B ; A exigé pour les deux). La couverture du nouveau code était 100 % et sa duplication 0 %.

La correction distingue les deux mesures dans le test et remplace HTTP par HTTPS pour le générateur optionnel. Le port reste contrôlé, l’adresse de connexion reste 127.0.0.1 et le contexte TLS standard vérifie la chaîne de confiance et l’identité IP du serveur. Aucun contournement de certificat, repli HTTP, suivi de redirection ou connexion extérieure n’est autorisé. Les tests de transport simulent les réponses et les échecs, sans serveur réel. Ollama standard ne fournit pas TLS : un service TLS de boucle locale configuré avec un certificat de confiance valable pour 127.0.0.1 est nécessaire pour activer cette option. À défaut, le premier extrait est retourné ; le mode extractif de production reste inchangé.

Le passage du Quality Gate doit être constaté sur une nouvelle analyse GitHub/SonarCloud. Le correctif ne résout pas B01–B10 ; en particulier, aucune certification de sécurité, réévaluation de Pillow ou exécution Daybreak n’est revendiquée. Le déploiement public reste déconseillé.

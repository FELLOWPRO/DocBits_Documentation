# VESTA · Version de décembre V2612 (Prévue)

> **Disponible dans l’environnement de test depuis le 8 décembre 2026. La mise en production est prévue le mercredi 16 décembre 2026.**

Cet aperçu reflète l’environnement de test au 11 décembre. La disponibilité dépend de la version finale, des modules activés et des droits d’accès.

## Nouvelles fonctionnalités

### Company Brain

Posez des questions sur les documents de votre organisation et ouvrez les passages cités pour vérifier les réponses. Comparez par exemple une fiche produit aux certificats du fournisseur pour déterminer lequel expire en premier et lequel ne précise aucune date d’expiration.

Les administrateurs peuvent activer Company Brain sous **Paramètres → Modules → Intégration de documents**. Les équipes peuvent organiser leurs documents en bases de connaissances, partager des sources et utiliser des agents pour les questions récurrentes.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Identifiez la raison d’une intervention manuelle. Filtrez par fournisseur, période ou type de document et ouvrez les documents concernés dans un panneau latéral.
* **Workflows.** Recherchez les journaux par identifiant de document, ouvrez-les dans une fenêtre distincte et ajoutez des notes aux cartes du workflow.
* **Commandes et factures électroniques.** Comparez côte à côte le PDF et les données de la commande. Les règles et les scripts peuvent aussi vérifier le contenu original de la facture électronique.

## Améliorations

L’éditeur de mise en page permet d’annuler, de rétablir et de prévisualiser les modifications. Les exports du tableau de bord utilisent les formats numériques et de date d’Excel pour faciliter les calculs et le tri.

## Performances

L’application récupère les abonnements une fois par session et charge les soldes à la demande. Lors de l’enregistrement, DocBits supprime uniquement les entrées de cache concernées et évite de traiter deux fois les valeurs extraites.

Lors d’un essai sur un document synthétique de 10,02 Mo dans l’environnement de test, la durée de préparation des données a diminué de **54,8 %**. Le gain total dépend de la taille du document, des règles et de la charge du système.

## Corrections de bugs

* Pour les factures CII, les majorations de prix figurent dans les frais de ligne et dans le total des frais de l’en-tête.
* Le choix de fractionnement par code-barres ou code QR est conservé après actualisation. La liste des personnes affectées ne revient plus au début lors du défilement dans le filtre.
* Une nouvelle importation d’une commande volumineuse conserve ses lignes. Si un workflow atteint la limite d’imbrication, la raison de son arrêt s’affiche.

## La version en chiffres

Du 17 novembre au 11 décembre, les historiques de versions regroupent 1 804 demandes de fusion, dont 53 pour le paquet Company Brain. Les 16 dépôts de services comptent 12 864 définitions de tests supplémentaires en valeur nette. Les équipes ont enregistré 1 855 nouveaux identifiants de cas de test et au moins 486 712 exécutions automatisées en environnement de test, répétitions sur différentes versions comprises.

[Notes de version](README.md) · [VESTA · Version de novembre V2611](vesta-hotfix-18-november-2026.md)

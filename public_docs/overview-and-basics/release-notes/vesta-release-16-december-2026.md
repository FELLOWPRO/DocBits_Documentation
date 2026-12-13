# VESTA · Version de décembre V2612 (Prévue)

> **Disponible dans l’environnement de test depuis le 8 décembre 2026. La mise en production est prévue le mercredi 16 décembre 2026.**

Cet aperçu reflète l’environnement de test au 11 décembre. La disponibilité dépend de la version finale, des modules activés et des droits d’accès.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/fr.mp4" %}

## Nouvelles fonctionnalités

Avec V2612, DocBits introduit deux versions de reconnaissance optique de caractères, **Nexus** et **Nexus Classic**.

### Company Brain

Posez des questions sur les documents de votre organisation et ouvrez les passages cités pour vérifier les réponses. Comparez par exemple une fiche produit aux certificats du fournisseur pour déterminer lequel expire en premier et lequel ne précise aucune date d’expiration.

Les administrateurs peuvent activer Company Brain sous **Paramètres → Modules → Intégration de documents**. Les équipes peuvent organiser leurs documents en bases de connaissances, partager des sources et utiliser des agents pour les questions récurrentes.

Si le graphe de connaissances est activé, il relie par exemple un fournisseur, un article et ses certificats. L’équipe peut regrouper ces pièces dans une base de connaissances et les confier à un agent pour des contrôles récurrents. L’administrateur choisit les modèles et les fonctions disponibles. L’application Web 11.55.6 intègre l’interface Company Brain 0.10.23. La liste des services ne précise pas la version du serveur Company Brain.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Configurer une base de connaissances](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat avec sources](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Prise de commandes

La prise de commandes (Order Intake) prépare une commande client à partir d’un courriel ou de texte collé. DocBits rapproche chaque ligne du référentiel articles. Si le client demande « deux filtres » sans référence, vous pouvez comparer les suggestions et choisir le bon filtre avant validation. Pour les commandes reçues par courriel, vous pouvez aussi demander des précisions au client.

L’organisation doit disposer de l’abonnement **AI Workforce**. L’administrateur accorde les droits et configure un export actif pour **Sales Order (Order Intake)**. Les commandes PDF ne sont pas encore prises en charge.

Un export vers **Infor M3** a abouti en sandbox. Le traitement du texte collé peut encore se bloquer. La correction reste à vérifier en sandbox et les autres destinations ERP restent à confirmer.

[Prise de commandes](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Activation](../../end-user-and-partner-section/end-user-section/order-intake.md#activation) · [Vérifier une nouvelle commande](../../end-user-and-partner-section/end-user-section/order-intake.md#verifier-une-nouvelle-commande) · [Configurer l'export ERP (administrateurs)](../../end-user-and-partner-section/end-user-section/order-intake.md#configurer-lexport-erp-administrateurs)

### Délégation des approbations

**Aperçu · Disponibilité à confirmer pour V2612**

Choisissez qui peut traiter vos approbations personnelles pendant vos congés. En cas d’absence imprévue, le responsable peut activer le remplacement immédiatement. [Délégation des approbations](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Retrouver les pièces dans Touchless Intelligence

Sélectionnez un motif d’intervention manuelle, une période et un type de document, puis ouvrez **Documents**. Le volet latéral conserve le motif, la zone concernée, le nombre de pièces et les filtres. Recherchez un fournisseur pour vérifier si plusieurs pièces présentent le même problème. Lorsqu’une modification est proposée, la vue détaillée permet de la prévisualiser. L’application d’une sélection modifiée reste à vérifier.

[Utiliser le tableau de bord](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence : Propositions de modification et rapports](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Workflows, demandes de renseignements et exports

* **Retrouver un workflow.** Recherchez son journal par identifiant de document et ouvrez-le dans une autre fenêtre pour garder le tableau de bord visible. Une note sur une carte donne des précisions sur l’étape concernée. La persistance de la note après réouverture reste à vérifier. [Journaux de workflow](../../administration-and-setup/workflow/workflow-logs.md)
* **Relancer des workflows.** Sélectionnez un ou plusieurs documents, puis les workflows en cours à relancer. La fenêtre de sélection a été testée. L’exécution, les droits et la journalisation restent à vérifier.
* **Demander une information.** Avec *Pending Input*, le destinataire répond à une question sur un document en lecture seule. La pièce revient ensuite à l’équipe. Ce parcours a été testé en sandbox. Les courriels, les rappels et l’expiration restent à vérifier. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Relancer une destination d’export.** Si l’archive accepte une pièce mais que l’ERP la refuse, la relance doit cibler uniquement l’ERP. Le code est présent dans les versions candidates. Le test de bout en bout avec échec partiel reste à effectuer.

### Commandes d’achat et factures électroniques

* **Lignes de commande.** Le PDF et les données de commande défilent indépendamment. Sur un écran étroit, le PDF apparaît au-dessus des données. Un réglage par type de document limite la liste aux lignes rapprochables, avec une option pour tout afficher. Le parcours par défaut est testé. Le test complet avec filtrage activé reste ouvert. [Tableau de bord des bons de commande](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Origine des valeurs.** L’historique d’un champ d’en-tête peut indiquer si une valeur vient de l’extraction, d’une règle, d’un script ou du référentiel. Certaines séquences restent à vérifier. Les scripts peuvent lire le contenu électronique d’origine, y compris les données absentes du rendu de la facture. La sélection du champ dans les éditeurs de règles reste à vérifier.

## Partenaires et conseil

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v1/fr.mp4" %}

**Combien de temps pour vos clients ?** Posez une question à Company Brain pour retrouver la source dans le guide client importé. Le chat DocBits aide à vérifier les paramètres. MCP aide à comparer les champs cibles et à préparer les questions en suspens. Le client vérifie la réception dans l’ERP et valide les changements.

> Estimation pour une configuration récurrente avec connexion Infor existante, profil de champs validé et modèle préparé. Aucune étude de temps à ce jour.

| Manuel | Avec le chat | Avec MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

Dans cet exemple, le temps estimé pour comparer les champs passe de 60 à 32 minutes. Ce gain est déjà inclus dans le total.

Dix configurations complètes avec MCP pourraient libérer 13,5 heures par mois avant préparation et corrections.

[**Module de test**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Relancez et analysez un test enregistré dans DocBits ou via un agent MCP connecté. Le temps gagné en réutilisant les étapes est exclu du calcul. Les juniors interrogent l’IA sans mémoriser les menus ni les champs.

L’exemple Infor nécessite les fonctionnalités et les droits correspondants. Pour lancer un test via MCP, un administrateur de l’organisation autorise le démarrage externe dans **Paramètres → Testing → Entrées** et laisse l’onglet ouvert.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Assistant de configuration](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Améliorations

L’éditeur de mise en page permet d’annuler, de rétablir et de prévisualiser les modifications. Les exports du tableau de bord utilisent les formats numériques et de date d’Excel pour faciliter les calculs et le tri.

* **Modèles et paramètres.** La liste des mises en page ouvre un modèle existant sans en créer un nouveau. L’assistant de configuration indique qui a désactivé un paramètre et à quelle date si l’historique le permet.
* **eDocs et messagerie.** Les formats électroniques sont regroupés par pays, avec aperçu XML, JSON et PDF. L’écran de modification d’un compte OAuth permet de remplacer le secret client. L’écran a été testé. Un import après rotation du secret reste à vérifier.
* **Live Testing.** Importez un modèle de test JSON dans le navigateur connecté ou lancez un test via MCP. Après suppression, annulation ou réorganisation d’étapes, leur numérotation correspond au journal d’exécution. [Modèles](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Performances

L’application récupère les abonnements une fois par session et charge les soldes à la demande. Lors de l’enregistrement, DocBits supprime uniquement les entrées de cache concernées et évite de traiter deux fois les valeurs extraites.

Lors d’un essai sur un document synthétique de 10,02 Mo dans l’environnement de test, la durée de préparation des données a diminué de **54,8 %**. Le gain total dépend de la taille du document, des règles et de la charge du système.

* **Démarrage.** Deux nouvelles sessions sandbox ont chacune demandé une seule fois les données d’abonnement. Huit requêtes mesurées ont pris de 50 à 118 ms, avec une moyenne de 77,9 ms. Le solde est chargé à l’ouverture de la vue de consommation.
* **Enregistrement.** Dans le test ci-dessus, la préparation est passée de 84,6–93,7 ms à 36,9–41,0 ms. Sur 762 enregistrements observés en sandbox, aucune erreur de nettoyage des données n’est survenue. L’invalidation ciblée du cache a été vérifiée sur quatre instances API.
* **Traitement parallèle.** L’API regroupe les lectures des alias du référentiel et des règles de validation. Le dimensionnement automatique tient compte des tâches de priorité normale en attente. La réparation de l’index de recherche se poursuit après le premier lot et ignore les organisations où la recherche vectorielle est désactivée. L’effet en production pourra être mesuré après déploiement.

## Corrections de bugs

* Pour les factures CII, les majorations de prix figurent dans les frais de ligne et dans le total des frais de l’en-tête.
* Le choix de fractionnement par code-barres ou code QR est conservé après actualisation. La liste des personnes affectées ne revient plus au début lors du défilement dans le filtre.
* Une nouvelle importation d’une commande volumineuse conserve ses lignes. Si un workflow atteint la limite d’imbrication, la raison de son arrêt s’affiche.

* **Extraction et rapprochement.** Une expiration temporaire lors de la lecture de la structure d’extraction déclenche une nouvelle tentative. Une tolérance de quantité reçue sous forme de texte ne bloque plus l’export. En préproduction, une commande de 7 000 lignes a été importée deux fois sans perdre de lignes.
* **Tableau de bord et fournisseurs.** Un lien direct ouvre le journal même si le document ne figure pas dans les résultats visibles. La création d’un fournisseur reste accessible après suppression d’un champ personnalisé. Les tâches respectent l’ordre local du jour et du mois.
* **Rapports et exports.** Le taux de diagnostic Touchless utilise les totaux complets du serveur. Un message explique le blocage d’un doublon dans le cas testé. L’export groupé du tableau de bord libère son verrou avant l’échéance. Sur une version antérieure en sandbox, 472 exécutions en huit heures ont abouti sans dépassement de délai.

## La version en chiffres

* **1 804 pull requests liées à la version**, du 17 novembre au 11 décembre à 18 h 05 CET. Les 16 services en représentent 1 751 et le nouveau paquet Company Brain 53. Les 17 dépôts totalisent 4 679 fusions, y compris celles hors de ces versions.
* **15 392 définitions de test ajoutées et 2 528 retirées**, soit un gain net de 12 864 dans les 16 dépôts. Les 594 comptes rendus distincts contiennent 1 855 identifiants de cas de test nouvellement documentés et 9 097 étapes avec résultat.
* **Au moins 486 712 exécutions automatisées** ont produit un résultat en sandbox en Europe et aux États-Unis. On compte 480 502 réussites, 6 210 échecs et, séparément, 7 701 tests ignorés. Les répétitions entre versions sont incluses. Pour 49 561 exécutions avec résultat, la révision ou l’arborescence du code correspond à celle d’une version candidate.

La recette finale couvre notamment les droits au deuxième niveau d’approbation, la relance après export partiel, le traitement OCR, ainsi que l’activation de Company Brain et l’isolation des sources entre organisations.

## Versions en production et en sandbox au 11 décembre

Les deux environnements indiquent 15/15 services chargés. Ideas fournit aussi une version, sans indicateur d’état. Pour Auth Bridge, seules les marques de version et de déploiement diffèrent dans les sources. Les 53 PR de Company Brain s’ajoutent aux lignes du tableau.

| Composant | Production | Version candidate en sandbox | PR de la version |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Notes de version](README.md) · [VESTA · Version de novembre V2611](vesta-hotfix-18-november-2026.md)

# Module

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-fr.png" alt="Modules — commande et financement dans leur configuration existante."><figcaption><p>Modules — commande et financement dans leur configuration existante.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-fr.png" alt="Modules d'intégration de documents : scripts, numérisation de documents, extraction de codes-barres et données de base personnalisées."><figcaption><p>Modules d'intégration de documents : scripts, numérisation de documents, extraction de codes-barres et données de base personnalisées.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-dashboards-analytics-fr.png" alt="La carte Tableaux de bord de Paramètres → Traitement des documents → Module → Dashboards & Analytics : les interrupteurs Advance Shipment Dashboard, Invoice Dashboard avec sa limite de date de facture, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log et Touchless Intelligence, et sous le dernier interrupteur les quatre champs du rapport Touchless."><figcaption><p>La carte Tableaux de bord avec les interrupteurs et les champs du rapport Touchless.</p></figcaption></figure>

Les modules sont des fonctions optionnelles que vous activez ou désactivez pour votre organisation. L'activation d'un module met sa fonction à disposition des utilisateurs ; certains modules nécessitent en outre une configuration complémentaire ou un abonnement supplémentaire, comme indiqué ci-dessous.

Vous les trouvez sous **Paramètres → Traitement des documents → Module** (groupe **Traitement des documents** de la barre latérale). Les modules sont répartis sur trois pages : **Order & Finance**, **Dashboards & Analytics** et **Document Integration**. Lorsqu'un module dispose de son propre guide, il est lié dans les tableaux.

## Commande fournisseur

Paramètres de PO Matching et de validation.

| Paramètre | Description |
|---------|-------------|
| **Auto Export if PO matched 100%** | Exporte automatiquement le document lorsque le rapprochement avec le bon de commande atteint 100 %. Voir [Export automatique en cas de rapprochement PO à 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Active le tableau de bord des bons de commande. Comprend un champ **PO Date Limit** pour restreindre les données de bons de commande par date. |
| **PO Shipment Order** | Active le traitement des ordres d'expédition liés aux bons de commande. Voir [PO Shipment Order](po-shipment-order-setting.md). |
| **Tableau de bord des commandes d'expédition** | Active un tableau de bord dédié aux ordres d'expédition. |

## Comptabilisation automatique

| Paramètre | Description |
|---------|-------------|
| **Auto Accounting** | Active la comptabilisation automatique des documents. Sélectionnez le type d'ERP (par exemple Infor ERP / SAP ou M3). |

## Tableaux de bord

| Paramètre | Description |
|---------|-------------|
| **Tableau de bord avancé des expéditions** | Tableau de bord pour le suivi des activités d'expédition avancées. |
| **Invoice Dashboard** | Tableau de bord pour le suivi et l'analyse des factures. Lorsque l'interrupteur est activé, **Invoice Date Limit** limite les factures chargées par le tableau de bord à celles datant de cette date ou d'une date ultérieure. |
| **Recherche en texte intégral** | Active la recherche en texte intégral dans les documents. Voir [Recherche plein texte](fulltext-search.md). |
| **Analytics Dashboard** | Active le tableau de bord de présentation des analyses et son rapport Touchless Intelligence. |
| **Change log** | Active le journal des modifications. |
| **Touchless Intelligence** | Active le rapport Touchless Intelligence. L'objectif et les valeurs de coût du rapport se définissent dans les champs situés sous l'interrupteur. |

### Paramètres du rapport Touchless

Le rapport Touchless indique combien de documents ont été traités sans intervention et ce que coûte une intervention. Il nécessite deux groupes de valeurs : l'objectif par rapport auquel il mesure et la vue des coûts. Les deux sont des paramètres de l'organisation.

Les quatre champs situés sous l'interrupteur **Touchless Intelligence** s'affichent lorsque **Analytics dashboard** est activé. Laissez un champ vide pour utiliser la valeur par défaut indiquée dans son texte indicatif : 70 %, 6 min, 40 par heure, EUR. DocBits enregistre un champ dès que vous le quittez et n'enregistre pas une valeur qu'il ne peut pas utiliser.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="L'interrupteur Touchless Intelligence de la carte Tableaux de bord avec l'indication « Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR) » et les champs Touchless target (pure rate) avec un signe pourcentage, Minutes per AP intervention avec le suffixe min, Cost per AP hour et Currency (ISO code)."><figcaption><p>Les champs du rapport Touchless s'affichent sous l'interrupteur Touchless Intelligence.</p></figcaption></figure>
<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/module-touchless-report-settings-en-20261109.png -->

| Paramètre | Valeur par défaut | Ce qu'il contrôle |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | La part des documents qui doivent passer sans intervention de traitement. Le rapport l'utilise comme repère d'objectif dans le graphique du taux. |
| **Minutes per AP intervention** | 6 min | Le temps dont un collaborateur de la comptabilité fournisseurs a besoin pour corriger et libérer un document. |
| **Cost per AP hour** | 40 | Le coût d'une heure de travail en comptabilité fournisseurs, dans la devise ci-dessous. |
| **Currency (ISO code)** | EUR | La devise de la vue des coûts, sous forme de code ISO 4217 à trois lettres, par exemple `EUR`, `CHF` ou `USD`. DocBits enregistre le code en majuscules et rejette une valeur qui n'est pas un code de devise. |

Le rapport et son calcul sont décrits dans le [guide Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Accès à la base de données

| Paramètre | Description |
|---------|-------------|
| **DB Access** | Active l'accès direct à la base de données pour l'organisation. Voir [Accès direct à la base de données](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## Tableau de bord IA

Ces interrupteurs sont regroupés dans la section **AI Dashboard** de la page **Paramètres → Traitement des documents → Module → Dashboards & Analytics**. **AI Document Warehouse** nécessite un abonnement Clickhouse ; **Clickhouse Direct Access** et **Supplier Statistics** n'apparaissent qu'une fois **AI Document Warehouse** activé.

| Paramètre | Description |
|---------|-------------|
| **AI Document Warehouse** | Analyses de l'entrepôt de documents basées sur l'IA. |
| **Clickhouse Direct Access** | Active l'accès direct à la base de données Clickhouse. |
| **Supplier Statistics** | Active les statistiques et les rapports au niveau des fournisseurs. Voir le guide utilisateur [Statistiques fournisseurs](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Expédition et fournisseur

| Paramètre | Description |
|---------|-------------|
| **Supplier Portal** | Active le portail fournisseurs pour la collaboration avec les fournisseurs. |

## Type de document

| Paramètre | Description |
|---------|-------------|
| **Workflow Builder** | Permet de créer et de personnaliser les workflows de traitement des documents. |
| **Annotation Mode** | Permet aux utilisateurs d'annoter les documents dans la vue de validation. Voir [Annotation Mode](annotation-mode.md). |
| **Show Report** | Active la génération de rapports pour les documents. |
| **Inbound Emails** | Active la gestion des e-mails entrants par type de document. Voir [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Gère les modèles d'IA et les libellés pour la reconnaissance des documents. |
| **Document Script** | Active les scripts personnalisés pour le traitement des documents. |
| **Document Scan** | Active la fonctionnalité de numérisation de documents. Voir [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extrait les données des codes-barres/codes QR des documents. Sélectionnez les types de codes pris en charge. Voir [Extraction de codes-barres/codes QR](bar-code-qr-code-extraction/README.md). |
| **Données de base personnalisées** | Active les champs de données de base personnalisés. |
| **Tasks & Notifications** | Active les fonctionnalités de gestion des tâches et de notification. Comprend l'option **Dashboard Tasks Count**. Voir [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Active la fonctionnalité d'automatisation du navigateur DocBits Operator. |
| **DocNet** | Active la mise en réseau de documents DocNet. |
| **IDM ACL Updater** | Met à jour les listes de contrôle d'accès d'Infor Document Management. Téléversez un fichier ION-Mapping et configurez les correspondances entre Infor-Doctype et ACL. Voir [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Active l'affectation de codes-barres aux documents. Voir [Barcode Assignment](barcode-assignment.md). |
| **Définir le signe négatif pour les notes de crédit** | Applique automatiquement le signe négatif aux montants des avoirs. Voir [Définir le signe négatif pour les notes de crédit](set-negative-sign-for-credit-notes.md). |

## Flux de connexion BOD

| Paramètre | Description |
|---------|-------------|
| **BOD Connection Stream** | Active l'intégration BOD (Business Object Document). Affiche le **Stream Name** utilisé pour la connexion. |

## Analytique

| Paramètre | Description |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Permet de basculer entre Prometheus (temps réel, réinitialisé à chaque déploiement) et PostgreSQL (persistant sur 90 jours, analyse des tendances, champs les moins performants). |

## Intégration fiscale Vertex

| Paramètre | Description |
|---------|-------------|
| **Vertex Tax Integration** | Active le calcul des taxes Vertex. Configurez **Base URL**, **Client ID** et **Client Secret**. Utilisez **Test Connection** pour vérifier. |

## Tutoriel vidéo : aperçu des paramètres et modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/fr.mp4" %}
Aperçu des paramètres et modules dans DocBits
{% endembed %}

La vidéo présente les cinq groupes de l'aperçu des paramètres, la recherche et les liens rapides, ainsi que ce que contrôlent les trois pages Module.

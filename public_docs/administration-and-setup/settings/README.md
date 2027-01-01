# Paramètres

[Configuration et recette](../../practice/implementation.md) · [Automatisation des Tests de Factures avec DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Vérifiez chaque jour les imports et exports en attente. Chaque semaine, regroupez les erreurs par source et règle. Chaque mois, contrôlez les droits des groupes et les délégations. Notez l’organisation, la valeur initiale et l’effet attendu de chaque changement.

[Que voulez-vous faire dans DocBits ?](../../practice/README.md) · [Assistant de paramètres](settings-assistant/README.md) · [50 cas pratiques par tâche](../../practice/50-cases.md)

Besoin d'aide sur un paramètre ? Interrogez le [Settings Assistant](settings-assistant/README.md).

## Tutoriel vidéo : vue d'ensemble des Paramètres et modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/fr.mp4" %}
Vue d'ensemble des Paramètres et modules dans DocBits
{% endembed %}

La vidéo montre les cinq groupes de la vue d'ensemble des Paramètres, la recherche et les liens rapides, ainsi que ce que contrôlent les trois pages de modules.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-fr.png" alt="Vue d'ensemble des Paramètres avec les cinq groupes, le champ de recherche et les liens rapides"><figcaption><p>La vue d'ensemble des Paramètres avec ses cinq groupes et ses liens rapides.</p></figcaption></figure>

Les **Settings** (Paramètres) permettent aux administrateurs de configurer DocBits pour leur organisation : qui peut y travailler, comment les documents sont importés, traités et exportés, quels messages sont envoyés et comment DocBits se connecte à d'autres systèmes. Les Paramètres s'adressent aux administrateurs. Une modification s'applique aux documents en cours et aux autres utilisateurs dès son enregistrement ; testez donc les nouvelles configurations dans une organisation de test.

## Par où commencer ?

| Je veux... | Ouvrir Settings → | Page |
|---|---|---|
| Modifier le nom de l'entreprise, l'adresse ou les identifiants légaux | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Ajouter un utilisateur ou modifier un rôle | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Limiter qui voit quels documents | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Appliquer les couleurs de mon entreprise à l'application | Organization & Access → Appearance | [Appearance](appearance.md) |
| Configurer un nouveau type de document (champs, tableaux, scripts) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Recevoir des documents par e-mail, FTP ou téléversement | Document Processing → Import | [Import](document-processing/import/README.md) |
| Envoyer les documents traités vers l'ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Obtenir une clé d'API ou configurer l'authentification unique | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Connecter Infor ION ou Vertex Tax | Système et administration → Intégrations tierces | [Intégrations tierces](third-party-integrations.md) |
| Modifier les destinataires des alertes e-mail | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Utilisez le champ de recherche en haut de la vue d'ensemble des Paramètres pour trouver une page par son nom ; les liens rapides mènent aux pages les plus utilisées.

## Les cinq groupes

Le menu de gauche et la vue d'ensemble regroupent les pages selon leur finalité. Certaines pages comportent des sous-pages ; par exemple, Document Types contient Classification and Extraction et OCR Settings.

## 1. Organisation et accès

Gérez le profil de votre entreprise et contrôlez qui peut accéder à quoi.

* **Company Information** : nom de l'entreprise, adresse, numéro fiscal et autres identifiants légaux. Voir [Company Information](global-settings/company-information/README.md).
* **Users** : ajouter, modifier ou désactiver des comptes utilisateurs et attribuer des rôles (Admin, System Admin). Voir [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations** : créer et gérer des sous-organisations pour les configurations multi-entités. Voir [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions** : définir des groupes d'utilisateurs et configurer des permissions détaillées pour chaque groupe. Voir [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan** : votre offre, les applications incluses et votre consommation. Voir [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure** : les composants DocBits et la région dans laquelle votre organisation fonctionne. Voir [Infrastructure](infrastructure.md).
* **Appearance** : les couleurs, le rayon d'angle, la densité et la police de l'organisation ; toute l'application suit ce thème en mode clair et sombre. Voir [Appearance](appearance.md).

## 2. Traitement des documents

Configurez la manière dont les documents sont importés, traités et exportés.

* **Documents Expiry** : définir des règles de suppression automatique des documents (par exemple suppression après 48 heures ou 1 semaine). Voir [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types** : définir et configurer les types de documents traités par DocBits (Invoices, Orders, Delivery Notes, etc.), y compris les champs, les colonnes de tableau et les scripts. Voir [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction** : séparation des documents, format des montants, méthodes d'extraction de tableaux, règles de classification et modèles d'IA. Voir [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings** : seuils de qualité OCR, usage de l'E-Text, version d'AI OCR et comportement de l'extraction de tableaux. Voir [OCR Settings](document-processing/ocr-settings.md).
* **Import** : comment les documents entrent dans DocBits, par e-mail (IMAP/Office 365), FTP ou téléversement de fichiers, y compris les types de fichiers et les limites de pages. Voir [Import](document-processing/import/README.md).
* **Lookup Master Data** : comment les données extraites sont validées par rapport aux données de référence de votre ERP (par exemple comptes fournisseurs et commandes d'achat). Voir [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values** : listes de valeurs prédéfinies utilisées dans les listes déroulantes et la validation des données. Voir [List of Values](document-processing/list-of-values.md).
  * **Rule Management** : règles de résolution des conflits pour le rapprochement facture-commande, y compris les tolérances et les workflows d'approbation. Voir [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents** : règles de validation, routage des notifications et mappage des codes de taxe pour les factures électroniques. Voir [E-Documents](document-processing/e-documents/README.md).
* **Export** : comment et où les documents traités sont envoyés, via Webhook, SFTP, SMB ou les intégrations Infor (IDM, ION, M3). Les cibles Infor ERP / SAP se configurent ici. Voir [Export](document-processing/export/README.md).
* **Due Date Calculation** : calcul des échéances de facture et d'escompte. Voir [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module** : activer ou désactiver des fonctions optionnelles, comme PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder et QR-Code Extraction. Voir [Module](document-processing/module/README.md).
* **Decision Trees** : logique de décision basée sur des règles, construite dans un designer visuel, avec plusieurs policies (Unique, First, Priority, Collect, etc.). Voir [Decision Trees](document-processing/decision-trees/README.md).

## 3. Communication et notifications

Contrôlez la manière dont DocBits communique avec les utilisateurs.

* **Email Notification** : alertes e-mail pour les événements de traitement des documents et les changements de statut. Voir [Email Notification](global-settings/email-notification/README.md).
* **Email Templates** : modèles d'e-mail réutilisables pour les notifications, organisés par type de document. Voir [E-Mail templates](global-settings/e-mail-templates.md).

## 4. Système et administration

Gérez les intégrations, surveillez l'activité du système et maintenez la sécurité.

* **Integration & SSO** : clés d'API pour les intégrations externes et Single Sign-On avec des fournisseurs d'identité. Voir [Integration](global-settings/integration/README.md).
* **[Intégrations tierces](third-party-integrations.md)** – Configurez les connexions à Infor ION et à Vertex Tax et choisissez les données Infor que DocBits peut consulter.
* **Watchdog** : import automatique de documents depuis des répertoires locaux. Voir [Watchdog](../setup/watchdog/README.md).
* **Dashboard** : comportement du tableau de bord, comme les filtres, les paramètres d'export, les permissions d'action et l'affichage des statuts. Voir [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit** : événements système et pistes d'audit des connexions et des modifications dans votre organisation. Voir [Access Audit](log-settings/access-audit.md) et [Analytics](log-settings/analytics.md).
* **System Licenses** : informations sur les licences d'API et leur utilisation. Voir [System Licenses](api-licenses.md).
  * **Cache Management** : intervalles de vidage automatique du cache (TTL). Voir [Cache Management](cache-management.md).
  * **Fulltext Search Settings** : recherche plein texte sur vos documents et données (nécessite le module Fulltext Search). Voir [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Paramètres fournisseurs

Configurez le Supplier Portal et les workflows liés aux fournisseurs. Voir [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings** : champs d'invitation, statuts de workflow (Not Invited, Open, Pending Registration, Approved, Rejected) et paramètres d'approbation.
* **Email Templates** : modèles d'e-mail pour la communication avec les fournisseurs.
* **Supplier Layout** : mise en page et apparence du Supplier Portal.
* **Export Configuration** : manière dont les données fournisseurs sont exportées vers des systèmes externes.
* **Supplier Group** : groupes qui catégorisent vos fournisseurs.
* **User and Supplier Group Mapping** : associer des utilisateurs internes à des groupes de fournisseurs pour contrôler la visibilité et l'accès.

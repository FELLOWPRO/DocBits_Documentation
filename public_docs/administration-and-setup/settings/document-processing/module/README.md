# Module

Les modules sont des fonctions optionnelles que vous activez ou désactivez pour votre organisation. L'activation d'un module met sa fonction à disposition des utilisateurs ; certains modules nécessitent en outre une configuration complémentaire ou un abonnement supplémentaire, comme indiqué ci-dessous.

Vous les trouvez sous **Paramètres → Module** (groupe **Traitement des documents** de la barre latérale). Les modules sont répartis sur trois pages : **Commande et financement**, **Tableaux de bord et analyses** et **Intégration de documents**. Seuls les administrateurs peuvent ouvrir ces pages. Lorsqu'un module dispose de son propre guide, il est lié dans les tableaux.

{% hint style="info" %}
**Les modifications sont enregistrées immédiatement.** Chaque interrupteur et chaque liste de ces pages est enregistré dès que vous le modifiez, et une courte confirmation s'affiche. Il n'y a pas de bouton **Enregistrer** au niveau de la page ; les exceptions sont indiquées dans les tableaux. Les paramètres s'appliquent à toute l'organisation, et non à un seul type de document. Utilisez **Search Settings** pour trouver un paramètre : les cartes sans correspondance sont estompées.
{% endhint %}

Les interrupteurs qui démarrent une fonction payante (**Constructeur de flux de travail**, **Numérisation de documents**, **Opérateur DocBits**, **AI Workforce**, **Tableau de bord du fournisseur** et **BOD Connection Stream**) affichent d'abord une boîte de dialogue de confirmation ou de choix de l'offre. L'interrupteur reste désactivé tant que vous ne confirmez pas. Vérifiez l'offre et les conditions de votre contrat dans la boîte de dialogue.

## Order & Finance

Cette page régit tout ce qui concerne les bons de commande, la comptabilisation et les commandes clients. Elle comporte quatre cartes. **Bon de commande** est ouverte à votre arrivée ; les autres sont repliées jusqu'à ce que vous cliquiez dessus :

| Carte | À quoi elle sert |
|------|----------------|
| **Bon de commande** (*PO Matching & Validation*) | Export automatique après le rapprochement PO, tableaux de bord des bons de commande et des expéditions, panneau d'expédition dans le rapprochement PO |
| **Comptabilité automatique** | Affectation automatique des comptes pour les factures |
| **Intégration fiscale Vertex** | Simple avis : Vertex se configure sous **Paramètres → Intégrations tierces** |
| **Prise de commandes** | Commandes clients par e-mail ou texte collé. Affichée uniquement si votre organisation dispose d'AI Workforce (DocNet). Voir [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-fr.png" alt="La page Commande et financement de Paramètres → Module avec la carte Bon de commande ouverte ; les cartes Comptabilité automatique, Intégration fiscale Vertex et Prise de commandes sont repliées en dessous."><figcaption><p>La page Commande et financement : la carte Bon de commande est ouverte, les trois autres cartes sont repliées.</p></figcaption></figure>

### Purchase Order

Utilisez cette carte pour décider dans quelle mesure le rapprochement des bons de commande peut agir seul et quels tableaux de bord de bons de commande vos utilisateurs voient. Tous les interrupteurs sont désactivés tant que vous ne les activez pas.

| Paramètre | Par défaut | Ce qu'il fait | Qui doit le modifier |
|---------|---------|--------------|----------------------|
| **Auto Export if PO matched 100%** | Désactivé | Permet à DocBits d'exporter une facture de lui-même juste après **Auto Match** dans l'écran de rapprochement des bons de commande. Lorsqu'un utilisateur ouvre l'écran de rapprochement (via le bouton **PO** de l'écran de validation ou depuis le tableau de bord), DocBits rapproche la facture du bon de commande et, si le rapprochement est complet et que rien n'est en attente, l'exporte sans clic supplémentaire. Cela ne modifie pas l'export des documents lors de l'import ou dans les workflows DocFlow. Les factures sont alors exportées sans contrôle humain du rapprochement ; n'activez donc ce paramètre que si vos règles de rapprochement sont fiables. Voir [Export automatique en cas de rapprochement PO à 100%](auto-export-if-po-matched-100.md). | Un administrateur financier qui fait confiance aux règles de rapprochement PO |
| **Tableau de bord PO** | Désactivé | Ajoute le tableau de bord **Purchase Order** au menu de gauche. Il ne modifie aucune donnée. | Les administrateurs |
| **Date limite du bon de commande** | Vide | Apparaît à côté de l'interrupteur **Tableau de bord PO** tant que celui-ci est activé. Les fournisseurs qui ouvrent leurs bons de commande dans le portail fournisseurs ne voient que les bons de commande créés après cette date. Cliquez sur le calendrier, choisissez la date puis cliquez sur **Enregistrer** ; cliquez sur **Fermer** pour quitter sans enregistrer. Vide signifie que tous les bons de commande sont affichés. Cela ne filtre pas votre propre tableau de bord. | Les administrateurs qui travaillent avec le portail fournisseurs |
| **PO Ordre d'expédition** | Désactivé | Affiche le panneau **PO Ordre d'expédition** (quantité expédiée, facturée et ouverte par article) dans l'écran de rapprochement des bons de commande. Il nécessite des données de livraison de votre ERP et n'a aucun effet sur l'export. Voir [PO Shipment Order](po-shipment-order-setting.md). | Les administrateurs dont l'ERP fournit des données d'entrée de marchandises |
| **Tableau de bord de l'ordre d'expédition** | Désactivé | Ajoute le tableau de bord **Shipment Order** au menu de gauche. Il fonctionne indépendamment de **PO Shipment Order**. | Les administrateurs |

Outre **Auto Export if PO matched 100%**, chaque type de document possède sa propre autorisation **Auto Match and Export permission** (type de document **More settings → Purchase Order**). Vérifiez les deux lorsque l'export automatique ne se comporte pas comme prévu.

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-fr.png" alt="La carte Bon de commande avec la fenêtre de calendrier du champ Date limite du bon de commande ouverte ; la fenêtre comporte les boutons Enregistrer et Fermer."><figcaption><p>Un clic sur le calendrier de <strong>Date limite du bon de commande</strong> ouvre un sélecteur de date ; <strong>Enregistrer</strong> enregistre la date, <strong>Fermer</strong> quitte sans enregistrer.</p></figcaption></figure>

### Auto accounting

Auto accounting propose des affectations de comptes et de dimensions pour les factures. N'activez-le que lorsque les données de base de votre ERP sont disponibles. L'icône d'information à côté de l'interrupteur rappelle qu'il ne fonctionne que pour les **factures**.

| Paramètre | Par défaut | Ce qu'il fait |
|---------|---------|--------------|
| **Comptabilité automatique** (*Auto accounting*) | Désactivé | Met l'action **Auto Accounting** à disposition sur les factures. |
| **Type** | LN | Votre modèle comptable, **LN** ou **M3**. Il détermine les champs qui s'affichent en dessous. Si le type n'a jamais été enregistré, **LN** est affiché ; vérifiez donc le type avant d'activer Auto accounting, car un type erroné fausse l'affectation des comptes. |
| **Comptes** | Vide | La liste de données de base qui contient vos comptes, par exemple *chartofaccounts*. S'affiche lorsque Auto accounting est activé. |
| **Dimension Range Dropdown** | Vide | La liste de données de base avec les plages de dimensions. Affichée pour les deux types ; peut être effacée avec le x. |
| **Dimension List Name** (LN uniquement) | Vide | La liste de données de base avec les dimensions. |
| **Dimension General Dropdown** (M3 uniquement) | Vide | La liste de données de base avec les dimensions générales. Peut être effacée. |
| **Nom de la liste de comptes** (M3 uniquement) | Vide | La liste de données de base avec les comptes utilisés pour les écritures basées sur les bons de commande. |
| **Éliminer les lignes comptables lors de la modification des données fiscales** (*Clear accounting lines when tax data is edited*) | Désactivé | Activé : si une facture comporte déjà des lignes comptables et qu'un utilisateur modifie **Net Amount**, **Tax Code** ou **Tax Country** d'une ligne de taxe, DocBits demande confirmation puis supprime les lignes comptables, afin qu'aucune ligne obsolète ne soit exportée. **Cancel** conserve la valeur d'origine. Désactivé : ces modifications laissent les lignes inchangées. La modification du **Invoice Sub Type** efface toujours les lignes. Les utilisateurs perdent leur travail de comptabilisation manuel lorsqu'ils confirment. |

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-fr.png" alt="La carte Comptabilité automatique ouverte avec l'interrupteur Comptabilité automatique activé, le type M3, les listes Comptes, Dimension Range Dropdown, Dimension General Dropdown et Nom de la liste de comptes, et l'interrupteur Éliminer les lignes comptables lors de la modification des données fiscales."><figcaption><p>La carte Comptabilité automatique avec le type <strong>M3</strong> : les listes de données de base et l'interrupteur pour effacer les lignes comptables.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-fr.png" alt="L'infobulle de l'interrupteur Éliminer les lignes comptables lors de la modification des données fiscales, qui explique ce qui se passe lorsqu'il est activé et lorsqu'il est désactivé."><figcaption><p>L'icône d'information à côté de <strong>Éliminer les lignes comptables lors de la modification des données fiscales</strong> explique les deux états.</p></figcaption></figure>

Les listes que vous pouvez choisir proviennent des données de base que vous importez sous **Paramètres → Lookup Master Data**. Voir les guides pour [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) et [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md), ainsi que le [guide de test](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

La carte **Intégration fiscale Vertex** de cette page ne contient plus aucun champ. Elle affiche la note *Vertex Tax is now configured under Third-party integrations* et le bouton **Taxe Open Vertex**, qui vous mène à **Paramètres → Intégrations tierces → Vertex Tax** (groupe **Système et administration** de la barre latérale). Les données de connexion, la tolérance et le déclencheur sont décrits dans [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-fr.png" alt="La carte Intégration fiscale Vertex ouverte avec la note indiquant que Vertex Tax est désormais configuré dans la section Intégrations tierces et le bouton Taxe Open Vertex."><figcaption><p>La carte Intégration fiscale Vertex renvoie uniquement vers Intégrations tierces.</p></figcaption></figure>

### Order Intake

La carte **Prise de commandes** commande l'agent qui transforme les commandes clients en commandes de vente contrôlées : activation, écarts sur lesquels l'agent peut interroger le client, ce qu'il peut envoyer ou exporter seul, données de commande requises, seuils de rapprochement, contrôle des prix et export vers l'ERP. Chaque élément est expliqué dans [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#activation).

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-fr.png" alt="La carte Prise de commandes ouverte avec l'interrupteur Activer le tableau de bord Prise de commandes, les interrupteurs Automatisation, Exigences de commande, Seuils d'association avec Annuler et Enregistrer, et la section Export ERP."><figcaption><p>La carte Prise de commandes, de l'interrupteur d'activation jusqu'à l'export ERP.</p></figcaption></figure>

## Dashboards

La page **Tableaux de bord et analyses** comporte quatre cartes dans cet ordre : **Tableaux de bord**, **Tableau de bord de l'IA**, **Analytique** et **Accès aux bases de données**. Seule la carte **Tableaux de bord** est ouverte à votre arrivée ; cliquez sur l'en-tête d'une carte pour ouvrir les autres (les cartes se referment à la prochaine ouverture de la page). Utilisez **Search Settings** pour trouver un paramètre ; les cartes sans correspondance sont estompées. Chaque interrupteur de cette page est enregistré dès que vous cliquez dessus ; il n'y a pas de bouton Save. Les sections ci-dessous suivent les cartes. Un paramètre est modifié par un administrateur et s'applique à toute l'organisation.

La carte **Tableaux de bord** active les tableaux de bord et les fonctions de recherche que les utilisateurs voient dans l'application.

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-fr.png" alt="La carte Tableaux de bord ouverte avec les interrupteurs Advance Shipment Dashboard, Tableau de bord des factures avec son champ Date limite de facturation, Fiche d'information PDF, Document de facturation, Recherche de texte intégral, Tableau de bord analytique, Journal des modifications et Intelligence sans contact, et en dessous les quatre champs du rapport Touchless."><figcaption><p>La carte Tableaux de bord. <strong>Tableau de bord analytique</strong> et <strong>Journal des modifications</strong> sont grisés tant que l'entrepôt AI Document Warehouse est désactivé.</p></figcaption></figure>

| Paramètre | Par défaut | Ce qu'il fait | À savoir |
|---------|---------|--------------|--------------|
| **Advance Shipment Dashboard** | Désactivé | Affiche le tableau de bord des avis d'expédition (ASN) et son entrée de menu. | Activez-le lorsque vous recevez des avis d'expédition et souhaitez les suivre. Le même paramètre figure aussi dans les paramètres Shipping & Supplier ; le modifier à un endroit le modifie aux deux. |
| **Tableau de bord des factures** | Désactivé | Met à disposition de vos fournisseurs et utilisateurs le tableau de bord des factures. Tant qu'il est activé, trois éléments supplémentaires apparaissent : **Date limite de facturation**, **Fiche d'information PDF** et **Document de facturation**. | Le désactiver masque le tableau de bord et les trois éléments. N'activez-le que si les données de factures doivent être visibles pour les personnes qui utilisent le tableau de bord. |
| **Date limite de facturation** | Vide (affiché « - ») | Limite le tableau de bord aux factures créées après la date choisie. | Cliquez sur l'icône de calendrier, choisissez une date puis cliquez sur **Enregistrer** dans la fenêtre. **Fermer** laisse la valeur enregistrée inchangée. La date s'affiche dans votre propre format de date. L'icône (i) à côté du champ indique : « If date is set, suppliers will be shown invoices created after this date. » Une date trop tardive masque des factures à vos fournisseurs. |
| **Fiche d'information PDF** | Désactivé | Affiche chaque facture sous forme de fiche récapitulative PDF générée comme aperçu de la facture. | Un seul des deux, **Fiche d'information PDF** ou **Document de facturation**, peut être activé. Activer l'un désactive l'autre et réinitialise l'aperçu de facture enregistré. |
| **Document de facturation** | Désactivé | Affiche le document de facture d'origine comme aperçu de la facture. | Voir **Fiche d'information PDF**. Choisissez-le lorsque les fournisseurs doivent voir le document tel qu'il est arrivé. |
| **Recherche de texte intégral** | Désactivé | Active la recherche dans le contenu de vos documents. | L'activation ouvre une boîte de dialogue d'abonnement ; l'index de recherche est créé après votre confirmation. La désactivation est enregistrée immédiatement, **supprime l'index de recherche** et désactive aussi les options de recherche vectorielle des paramètres Fulltext Search. Une nouvelle activation ne réactive pas les options vectorielles, et l'index doit être reconstruit. Planifiez la désactivation avec vos administrateurs. Voir [Recherche plein texte](fulltext-search.md). |
| **Tableau de bord analytique** | Désactivé | Active l'espace d'analyse et le rapport Touchless Intelligence. | Nécessite **AI Document Warehouse** de la carte **Tableau de bord de l'IA**. Tant qu'il est désactivé, l'interrupteur est grisé et l'icône d'information orange indique « Requires AI Document Warehouse subscription ». Les utilisateurs ne peuvent ouvrir les analyses que s'ils sont administrateurs ou si leur rôle a reçu l'autorisation Analytics Dashboard. |
| **Journal des modifications** | Désactivé | Active le Change Log, l'historique des modifications de vos objets. | Nécessite également **AI Document Warehouse** et est grisé de la même manière. Si l'entrepôt est désactivé par la suite, **Tableau de bord analytique** et **Journal des modifications** conservent leur dernière valeur mais ne peuvent plus être modifiés avant la réactivation de l'entrepôt. |
| **Intelligence sans contact** | Désactivé | Affiche les pages Touchless Intelligence dans l'application. | Fonctionne avec **Tableau de bord analytique** : le rapport ne s'ouvre que si **Tableau de bord analytique** est activé et que l'utilisateur y a accès. Contrairement aux deux interrupteurs ci-dessus, cet interrupteur n'est pas grisé lorsque l'entrepôt est désactivé. |

### Paramètres du rapport Touchless

Le rapport Touchless indique combien de documents ont été traités sans intervention et ce que coûte une intervention. Il nécessite deux groupes de valeurs : l'objectif par rapport auquel il mesure et la vue des coûts. Les deux sont des paramètres de l'organisation.

Les quatre champs situés sous l'interrupteur **Intelligence sans contact** s'affichent lorsque **Tableau de bord analytique** est activé. Sous les interrupteurs, une indication rappelle qu'un champ vide utilise la valeur par défaut (70 %, 6 min, 40 par heure, EUR). DocBits enregistre un champ dès que vous le quittez et n'enregistre pas une valeur qu'il ne peut pas utiliser : un message rouge sous le champ signifie que la valeur n'a pas été enregistrée. Une virgule ou un point décimal est accepté.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="L'interrupteur Touchless Intelligence de la carte Tableaux de bord avec l'indication « Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR) » et les champs Touchless target (pure rate) avec un signe pourcentage, Minutes per AP intervention avec le suffixe min, Cost per AP hour et Currency (ISO code)."><figcaption><p><em>Illustration · anglais</em> — Les champs du rapport Touchless s'affichent sous l'interrupteur Touchless Intelligence.</p></figcaption></figure>
<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/module-touchless-report-settings-en-20261109.png -->

| Paramètre | Par défaut | Valeurs autorisées | Ce qu'il contrôle |
|---------|---------|----------------|------------------|
| **Touchless target (pure rate)** | 70 % | Plus de 0 et jusqu'à 100 | La part des documents qui doivent passer sans intervention de traitement. Le rapport l'utilise comme repère d'objectif dans le graphique du taux. Réglez-le sur l'objectif d'automatisation convenu dans votre organisation. |
| **Minutes per AP intervention** | 6 min | Plus de 0 et jusqu'à 480 | Le temps dont un collaborateur de la comptabilité fournisseurs a besoin pour corriger et libérer un document. Utilisé pour la vue des coûts ; utilisez votre propre moyenne mesurée. |
| **Cost per AP hour** | 40 | 0 à 10 000 | Le coût d'une heure de travail en comptabilité fournisseurs, dans la devise ci-dessous. La valeur 0 est autorisée. |
| **Currency (ISO code)** | EUR | Un code ISO 4217 à trois lettres, par exemple `EUR`, `CHF` ou `USD` | La devise de la vue des coûts. DocBits enregistre le code en majuscules et rejette une valeur qui n'est pas un code de devise. |

La modification de ces valeurs change le repère d'objectif et les chiffres de coûts du rapport, et non le traitement des documents. L'API vérifie à nouveau les valeurs enregistrées et utilise la valeur par défaut pour une valeur qu'elle ne peut pas exploiter. Le rapport et son calcul sont décrits dans le [guide Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

La carte **Tableau de bord de l'IA** contient l'entrepôt d'analyse. Elle est fermée à votre arrivée.

| Paramètre | Par défaut | Ce qu'il fait | À savoir |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Désactivé | Copie les données de vos documents dans un entrepôt Clickhouse pour les analyses. | Nécessite un abonnement Clickhouse : une boîte de dialogue demande de confirmer avant l'activation de l'interrupteur ; tant que vous ne confirmez pas, il reste désactivé. Il déverrouille **Tableau de bord analytique** et **Journal des modifications** dans la carte Dashboards ainsi que les deux paramètres ci-dessous. Le désactiver désactive aussi le Reporting Engine et efface ses identifiants. |
| **Reporting Engine** (affiché uniquement tant que l'entrepôt est activé ; d'anciennes captures d'écran l'appellent **Clickhouse Direct Access**) | Désactivé | Crée des identifiants de lecture pour que des outils BI puissent lire directement l'entrepôt. | Affiche **Username**, **Password**, **Database**, **Host**, **Port** et la liste **Tables disponibles pour le rapport** ; cliquez sur l'icône de copie à côté d'une valeur pour la copier. Le mot de passe est affiché en clair : ne partagez pas de captures d'écran de cette carte et ne transmettez les données qu'aux personnes autorisées à lire les données d'analyse de votre organisation. Le désactiver efface les identifiants. |
| **Supplier Statistics** (affiché uniquement tant que l'entrepôt est activé) | Désactivé | Active les statistiques fournisseurs. | DocBits active aussi le regroupement des bons de commande que les statistiques utilisent. Voir le guide utilisateur [Statistiques fournisseurs](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Database Access

La carte **Accès aux bases de données** est fermée à votre arrivée.

<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-fr.png" alt="La carte Accès aux bases de données ouverte avec l'interrupteur Accès à la DB activé et les identifiants en lecture seule Nom d'utilisateur, Mot de passe, Base de données, Hôte et Port avec des icônes de copie, suivis de la liste Tables disponibles pour le rapport. Les valeurs affichées sont des valeurs fictives."><figcaption><p>La carte Accès aux bases de données avec <strong>Accès à la DB</strong> activé. Les valeurs des identifiants de cette capture d'écran sont fictives.</p></figcaption></figure>

| Paramètre | Par défaut | Ce qu'il fait | À savoir |
|---------|---------|--------------|--------------|
| **Accès à la DB** | Désactivé | Donne à votre organisation un utilisateur de base de données en lecture seule pour les outils SQL et BI. | L'activation ouvre une boîte de dialogue d'abonnement. Après votre confirmation, **Nom d'utilisateur**, **Mot de passe**, **Base de données**, **Hôte**, **Port** et la liste **Tables disponibles pour le rapport** apparaissent, chacun avec une icône de copie. Le désactiver supprime les identifiants. Voir [Accès direct à la base de données](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (carte AI Dashboard) et **Accès à la DB** sont deux accès différents : le premier lit l'entrepôt d'analyse, le second lit la base de données de l'application. Traitez les identifiants de l'un comme de l'autre comme des informations sensibles.

## Shipping & Supplier

Cette carte se trouve sur la page **Intégration de documents**. Elle est fermée par défaut ; ouvrez-la pour voir l'interrupteur.

| Paramètre | Description |
|---------|-------------|
| **Tableau de bord du fournisseur** | Active le portail fournisseurs pour la collaboration avec les fournisseurs. **Effet :** l'interrupteur ne fait que mettre le portail à disposition de votre organisation ; il n'invite et n'enregistre aucun fournisseur. **Dépendances :** l'activation ouvre une boîte de dialogue d'abonnement et le paramètre n'est enregistré qu'après votre confirmation ; la désactivation est enregistrée directement. **Par défaut :** désactivé. Voir le [guide du portail fournisseurs](../../../setup/supplier-portal/README.md) pour la configuration du portail et les invitations. |

## Document Type

Cette carte se trouve sur la page **Intégration de documents** et est ouverte par défaut. Les paramètres apparaissent dans l'ordre du tableau. Sauf indication contraire dans une ligne, un interrupteur est **désactivé** tant qu'un administrateur ne l'active pas, et il est enregistré immédiatement.

<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-fr.png" alt="Le haut de la carte Type de document sur la page Intégration de documents avec les interrupteurs Constructeur de flux de travail, Mode d'annotation, Afficher le rapport, Courriels entrants, Modèles et étiquettes, Script de document, Numérisation de documents, Extraction de codes-barres/codes QR avec son champ Sélectionner, et Données de base personnalisées."><figcaption><p>Les premières lignes de la carte Type de document, de <strong>Constructeur de flux de travail</strong> à <strong>Données de base personnalisées</strong>.</p></figcaption></figure>

| Paramètre | Ce qu'il fait et quand le modifier | Dépendances, effet et risque |
|---------|------------------------------------|-------------------------------|
| **Constructeur de flux de travail** | L'interrupteur principal de DocFlow, le moteur de workflows pour l'acheminement, les étapes d'approbation, les conditions et les actions de suite. Activez-le lorsque les documents doivent suivre des étapes définies. Une boîte de dialogue demande l'offre (DocFlow Standard, éventuellement DocFlow Advanced). | L'activation démarre un abonnement ; le paramètre n'est activé qu'après votre confirmation. **La désactivation résilie l'abonnement et arrête tous les workflows de l'organisation.** Convenez-en d'abord avec les responsables des workflows et le contrat. Voir [Workflow Builder](workflow-builder.md). |
| **Mode d'annotation** | Les utilisateurs peuvent placer des notes sur un document en validation et en approbation. Les annotations sont incluses lorsque le document est exporté vers Infor IDM. Activez-le si les relecteurs doivent commenter directement le document. | Aucune dépendance. Risque faible. Voir [Annotation Mode](annotation-mode.md). |
| **Afficher le rapport** | Ajoute **Report** au menu principal afin que les utilisateurs puissent ouvrir la page de rapports. Désactivez-le pour retirer l'entrée du menu. | Aucune dépendance. Risque faible. Voir [Show Report](show-report.md). |
| **Courriels entrants** | Affiche la section **E-mails entrants** sous **Paramètres → Traitement des documents → Import** avec l'adresse d'import, la liste des expéditeurs autorisés et la réponse en cas d'échec. Activez-le avant de transférer des documents à l'adresse d'import. | L'interrupteur ne fait qu'afficher la section ; l'adresse d'import et les expéditeurs autorisés s'y configurent. Risque moyen : il ouvre une boîte aux lettres par laquelle des documents entrent dans votre organisation ; tenez donc la liste des expéditeurs autorisés à jour. Voir [Inbound Emails](inbound-emails.md). |
| **Modèles et étiquettes** | Affiche l'onglet **AI Models** sous **Paramètres → Traitement des documents → Classify & Extract**, où les modèles personnalisés sont gérés. Activez-le uniquement si votre organisation entraîne ou maintient ses propres modèles. | Aucune dépendance. Le désactiver masque l'onglet. Voir [Models & Labels](models-and-labels.md). |
| **Script de document** | Autorise les scripts de document personnalisés. Lorsqu'il est activé, la liste des types de document propose un lien **Scripts** pour chaque type de document, et les écrans de validation et d'approbation affichent un bouton de journal de script avec le nombre d'erreurs de script. Activez-le uniquement si votre organisation utilise des scripts de document. | Uniquement pour les administrateurs qui connaissent l'effet d'un script. Le désactiver supprime ces points d'accès. |
| **Numérisation de documents** | Ajoute le bouton **Scan Document** au tableau de bord afin que les utilisateurs puissent créer des documents avec un scanner local. | L'activation ouvre une boîte de dialogue d'abonnement ; le paramètre est enregistré après votre confirmation. Le logiciel du scanner doit être installé sur le PC de l'utilisateur. Voir [Doc Scan](doc-scan.md). |
| **Extraction de codes-barres/codes QR** | Lit les codes-barres et codes QR pendant le traitement d'un document. Après l'activation, le champ **Sélectionner** apparaît ; choisissez les types de codes que DocBits doit lire (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 et SQ-CODE). | Ne choisissez que les types de codes que vos documents contiennent réellement. Les valeurs extraites sont la base de [Barcode Assignment](barcode-assignment.md). Voir [Extraction de codes-barres/codes QR](bar-code-qr-code-extraction/README.md). |
| **Données de base personnalisées** | Permet de connecter votre propre API comme source de données de base : il déverrouille la boîte de dialogue de données de base personnalisées sous Lookup Master Data (**ERP API Data**). Activez-le lorsque vos données de base ne sont pas fournies par l'une des connexions standard. | Nécessite un point d'accès API de votre propre système. Voir [Données de base personnalisées](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Tâches et notifications** | Active la gestion des tâches : les utilisateurs s'attribuent des documents et reçoivent des notifications. Quatre lignes supplémentaires apparaissent en dessous tant que l'interrupteur est activé : **Nombre de tâches dans le tableau de bord**, **Autoriser le filtre « Tous » pour les non-administrateurs**, **Suppression de tâches par les non-administrateurs** et **Clôture des tâches par les non-administrateurs**. | Le désactiver désactive aussi **Nombre de tâches dans le tableau de bord**. Les options de suppression et d'achèvement déterminent ce que les utilisateurs non administrateurs peuvent faire avec les tâches ; les administrateurs ne sont jamais limités. **Clôture des tâches par les non-administrateurs** influence aussi le flux d'approbation : avec une restriction, les tâches ouvertes sont rejetées automatiquement lorsqu'un document en approbation est renvoyé en validation. Toutes les options et leurs valeurs par défaut sont expliquées dans [Tasks & Notifications](tasks-and-notifications.md). |
| **Opérateur DocBits** | Active DocBits Operator, l'automatisation du navigateur qui exécute des tâches à partir d'instructions. Il apparaît ensuite dans la navigation principale. | L'activation ouvre une boîte de dialogue d'abonnement ; le paramètre est enregistré après votre confirmation. Voir [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Active l'application AI Workforce (anciennement DocNet) : une équipe d'IA qui traite les cas que vos règles manquent. | L'activation ouvre une boîte de dialogue d'abonnement ; le paramètre est enregistré après votre confirmation. Tant qu'il est désactivé, les pages d'AI Workforce ne peuvent pas être ouvertes. Voir [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Active Company Brain : discussion avec vos propres documents, avec des bases de connaissances, des agents et des automatisations. Après l'activation, Company Brain apparaît dans le menu de gauche et le bloc **Functions** apparaît sous l'interrupteur. | Enregistré directement, sans boîte de dialogue. Seuls les administrateurs voient le bloc **Functions**. Company Brain traite vos documents avec l'IA ; impliquez donc votre responsable de la protection des données avant de l'activer. Voir [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) et les fonctions ci-dessous. |
| **Mise à jour de l'ACL IDM** | Fait correspondre le statut ACL des documents exportés vers Infor IDM. Après l'activation, vous pouvez téléverser un **Fichier de cartographie ION** et gérer le tableau avec les colonnes Infor-Doctype, Old-ACL, New-ACL et Actions. **Ajouter** ouvre la boîte de dialogue **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Uniquement pour l'export Infor IDM. Risque élevé : une correspondance erronée donne de mauvais droits d'accès aux documents exportés ; faites-la donc vérifier par l'administrateur Infor. Voir [IDM ACL Updater](idm-acl-updater.md). |
| **Attribution de codes-barres** | Ajoute un bouton de code-barres à la barre d'outils de validation afin que les valideurs puissent affecter une valeur de code-barres à un champ. | Fonctionne mieux avec **Extraction de codes-barres/codes QR**. Risque faible. Voir [Barcode Assignment](barcode-assignment.md). |
| **Signe négatif pour les notes de crédit** | Pour les factures dont le type de facture est **credit note**, les montants sont rendus négatifs ; si le type est remis sur **invoice**, ils redeviennent positifs. Ne le désactivez que si votre système en aval gère lui-même le signe. | Dépend d'un type de facture correct. Risque moyen : il modifie les montants comptabilisés. Si le paramètre n'a jamais été enregistré, le traitement le considère comme activé, même si l'interrupteur peut être affiché comme désactivé. Voir [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Ignorer l'extraction XML du PDF hybride** | Traite les PDF ZUGFeRD/Factur-X par OCR et ignore la facture XML intégrée. Le PDF d'origine avec son XML reste conservé. Il est destiné aux organisations sans obligation de facturation électronique, par exemple les organisations américaines. | Laissez-le **désactivé** dans l'UE et en Allemagne, où la facture électronique structurée est la facture juridiquement pertinente. Voir [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-fr.png" alt="La carte Type de document avec Tâches et notifications activé et ses quatre sous-lignes Nombre de tâches dans le tableau de bord, Autoriser le filtre « Tous » pour les non-administrateurs, Suppression de tâches par les non-administrateurs et Clôture des tâches par les non-administrateurs, suivies de Opérateur DocBits, AI Workforce et Company Brain."><figcaption><p><strong>Tâches et notifications</strong> avec ses quatre sous-lignes, puis <strong>Opérateur DocBits</strong>, <strong>AI Workforce</strong> et <strong>Company Brain</strong>.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-fr.png" alt="La partie inférieure de la carte Type de document avec Mise à jour de l'ACL IDM (champ Fichier de cartographie ION et tableau Infor-Doctype, Old-ACL, New-ACL, Actions), Attribution de codes-barres, Signe négatif pour les notes de crédit et Ignorer l'extraction XML du PDF hybride."><figcaption><p><strong>Mise à jour de l'ACL IDM</strong>, <strong>Attribution de codes-barres</strong>, <strong>Signe négatif pour les notes de crédit</strong> et <strong>Ignorer l'extraction XML du PDF hybride</strong>.</p></figcaption></figure>

### Fonctions de Company Brain

Sous **Company Brain**, le bloc **Functions** (visible pour les administrateurs tant que Company Brain est activé) permet de choisir les fonctions de Company Brain que votre organisation utilise. Une modification s'applique après la réouverture de Company Brain ; un message sous la liste le rappelle. Une ligne qui indique **Not available in this version.** ne peut pas être activée. Une ligne qui indique **Switch on "..." first.** nécessite d'abord une autre fonction (**Skills** nécessite **Code sandbox**). Si la liste ne peut pas être chargée, le bloc affiche une erreur avec un bouton **Try again**.

| Fonction | Ce qu'elle fait |
|----------|--------------|
| **Web search** | Les réponses peuvent utiliser une recherche web lorsque la question exige des informations actuelles. |
| **Import from web addresses** | Ajouter des pages web à une base de connaissances à partir de leur adresse. |
| **Data sources** | Connecter des sources externes et garder les bases de connaissances synchronisées. |
| **Code sandbox** | Les agents peuvent exécuter du code dans un environnement isolé. |
| **Skills** | Les agents peuvent utiliser des compétences réutilisables. Nécessite le code sandbox. |
| **Local browser** | Les agents peuvent ouvrir et lire des pages dans un navigateur. |
| **Memory** | L'assistant retient des faits issus de conversations précédentes. Vérifiez vos règles de protection des données avant de l'activer. |
| **Speech input** | Poser des questions à la voix. |
| **Own models** | Utiliser des modèles de langage que votre organisation connecte elle-même. Vérifiez où vont les données avant de l'activer. |
| **Channels** | Utiliser l'assistant depuis des canaux de discussion connectés. |
| **MCP services** | Connecter des services d'outils externes pour les agents. Vérifiez vos règles de sécurité avant de l'activer. |
| **Images and multimodal** | Comprendre les images dans les documents et les conversations. |

## BOD Connection Stream

Cette carte se trouve sur la page **Intégration de documents** et est fermée par défaut. L'icône d'information à côté de l'interrupteur indique **Cloud only feature** : le flux est la cible de flux de données pour les clients cloud d'Infor.

| Paramètre | Description |
|---------|-------------|
| **BOD Connection Stream** | Active l'intégration BOD (Business Object Document). **Effet :** l'activation ouvre une boîte de dialogue de confirmation ; après votre confirmation, la connexion est créée sous forme d'abonnement et DocBits génère le **Nom du flux**. La désactivation résilie l'abonnement au flux. **Par défaut :** désactivé. |
| **Nom du flux** | Apparaît tant que l'interrupteur est activé. Le champ est en lecture seule ; utilisez l'icône de copie pour copier le nom et saisissez-le dans Infor OS sous **ION → Data Flows**. Voir [Flux pour les clients cloud](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-fr.png" alt="La page Intégration de documents avec la carte Expédition et fournisseur qui affiche l'interrupteur Tableau de bord du fournisseur et la carte BOD Connection Stream qui affiche l'interrupteur avec le champ Nom du flux en lecture seule et une icône de copie. Le nom du flux est une valeur fictive."><figcaption><p>Les cartes <strong>Expédition et fournisseur</strong> et <strong>BOD Connection Stream</strong> (le nom du flux est une valeur fictive).</p></figcaption></figure>

## Analytics

La carte **Analytique** comporte un seul interrupteur, **Use PostgreSQL for Quality Analytics**. Il détermine où les analyses de qualité lisent leurs données. La modification est enregistrée immédiatement et aucun message de confirmation n'apparaît. Les textes de cette carte s'affichent en anglais dans toutes les langues d'interface.

<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-fr.png" alt="La carte Analytique ouverte avec l'interrupteur Use PostgreSQL for Quality Analytics et le tableau Feature Comparison de Prometheus et PostgreSQL."><figcaption><p>La carte Analytique avec l'interrupteur et le tableau comparatif (ces textes ne sont pas encore traduits dans le produit).</p></figcaption></figure>

| | Prometheus (interrupteur désactivé) | PostgreSQL (interrupteur activé) |
|---|---|---|
| Persistance des données | Réinitialisée à chaque déploiement | Conservées 90 jours |
| Analyse des tendances | Non | Oui |
| Liste des champs les moins performants | Non | Oui |
| Indicateur de fraîcheur des données | Non | Oui |
| Mises à jour en temps réel | Immédiates | Actualisées toutes les 15 minutes |

La valeur par défaut est désactivé. Activez-le si vous souhaitez des tendances et la liste des champs les moins performants. Laissez-le désactivé si vous n'avez besoin que de la vue en direct.

## Tutoriel vidéo : aperçu des paramètres et modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/fr.mp4" %}
Aperçu des paramètres et modules dans DocBits
{% endembed %}

La vidéo présente les cinq groupes de l'aperçu des paramètres, la recherche et les liens rapides, ainsi que ce que contrôlent les trois pages Module.

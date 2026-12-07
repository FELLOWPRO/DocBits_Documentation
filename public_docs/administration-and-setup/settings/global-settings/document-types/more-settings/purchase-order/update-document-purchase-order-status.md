# Mettre à jour le statut du bon de commande du document

**Mettre à jour le statut du bon de commande du document** maintient le statut du bon de commande affiché sur le tableau de bord en phase avec la commande. Lorsque le statut du bon de commande lié change, la valeur **Statut du BC** (**PO Status**) du document change avec lui : les utilisateurs voient ainsi sur le tableau de bord si la commande est encore ouverte, réceptionnée ou clôturée, sans ouvrir le document.

Le commutateur se configure par type de document. Pour afficher le statut du BC sur le tableau de bord, le champ doit également être disponible et visible en tant que colonne.

Un accès administrateur est nécessaire pour modifier les paramètres d'un type de document. Un bon de commande doit être lié au document avant que son statut puisse être mis à jour.

## Activer le paramètre

1. Ouvrez **Paramètres → Traitement des documents → Types de Documents**.
2. Repérez le type de document utilisé pour les documents liés aux bons de commande, par exemple **Facture**, et sélectionnez l'engrenage sur sa carte pour ouvrir **Plus de paramètres**.
3. Développez **Appariement et validation des bons de commande**. Trouvez **Mettre à jour le statut du bon de commande du document** et activez-le. L'icône d'aide à côté du commutateur explique l'option dans l'application.

<figure><img src="../../../../../../.gitbook/assets/dbdc697_document_types_fr.png" alt="Page Types de documents avec la carte Facture et son engrenage Plus de paramètres"><figcaption>Ouvrez les paramètres du type de document que vous utilisez.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc697_po_settings_fr.png" alt="Section Appariement et validation des bons de commande avec le commutateur Mettre à jour le statut du bon de commande du document"><figcaption>Le commutateur de mise à jour du statut dans les paramètres du bon de commande.</figcaption></figure>

## Afficher un statut de bon de commande dans le tableau de bord

1. Revenez au tableau de bord et sélectionnez l'engrenage au-dessus du tableau des documents.
2. Ouvrez **Paramètres de colonnes** dans le menu des paramètres avancés.
3. Sélectionnez **Ajouter un champ à partir du type de document**, choisissez le type de document, puis recherchez le champ de statut du bon de commande. Si ce champ est disponible, sélectionnez-le, choisissez de l'ajouter aux colonnes visibles, puis sélectionnez **Terminé**.

La boîte de dialogue des colonnes contient **Colonnes cachées** et **Colonnes visibles**. Utilisez les flèches pour déplacer une colonne sélectionnée entre les deux. Consultez [Modifier les colonnes de document](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md) pour le guide complet des colonnes. Si le champ de statut est absent pour le type sélectionné, demandez à un administrateur de vérifier son champ et sa configuration de consultation ; le commutateur d'affichage seul ne crée pas un champ manquant.

<figure><img src="../../../../../../.gitbook/assets/dbdc697_dashboard_columns_fr.png" alt="Boîte de dialogue Paramètres de colonnes du tableau de bord avec Colonnes cachées, Colonnes visibles et Ajouter un champ à partir du type de document"><figcaption>Choisissez les colonnes qui apparaissent dans le tableau de bord.</figcaption></figure>

## Vérifier la consultation des données de base du bon de commande

Dans **Paramètres → Traitement des documents → Types de Documents → Champs → Paramètres des données maîtres**, développez **Consultation des données de base**, puis **Purchase Order Header**. Vérifiez que le mappage du champ de bon de commande requis existe et que la consultation concernée a **Déclenchement Automatique** lorsque la consultation automatique est nécessaire. La capture ci-dessous montre la liste de configuration . Une croix rouge signifie que **Déclenchement Automatique** est désactivé pour cette ligne.

<figure><img src="../../../../../../.gitbook/assets/dbdc697_lookup_po_header_fr.png" alt="Configuration Order Header Lookup montrant Recherche Possible et Déclenchement Automatique pour chaque champ"><figcaption>Vérifiez les lignes réelles de la consultation pour le type de document.</figcaption></figure>

Pour configurer une consultation, consultez [Configuration de données floues avec les données maîtres](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Vérifier avec un document connu

Utilisez un document lié à un bon de commande de test. Modifiez le statut de ce bon de commande selon votre processus habituel, actualisez le tableau de bord, puis vérifiez la colonne **Statut du BC** du document. Si le statut ne se met pas à jour, vérifiez le lien du document avec le bon de commande, la configuration de consultation, et si le champ a bien été ajouté au tableau de bord.

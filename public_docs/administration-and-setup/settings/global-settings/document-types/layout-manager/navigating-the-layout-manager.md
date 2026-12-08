# Navigation dans le Gestionnaire de Mise en Page

Le **Gestionnaire de mise en page** sert à organiser les groupes et les champs que les utilisateurs voient sur un document. Les exemples utilisent le type de document **Facture**.

## Ouvrir la mise en page de la facture

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Repérez **Facture** et sélectionnez **Layouts** dans la rangée de liens sous son nom.
3. Dans la liste des mises en page, sélectionnez **Edit** sur la mise en page sur laquelle vous voulez travailler. Le Layout Builder s'ouvre pour ce type de document. Une mise en page **System default** affiche **View** au lieu de **Edit** et s'ouvre en lecture seule.

Le lien **Layouts** ouvre toujours **Layouts & Selection Rules**. Si **Manage Layouts** est désactivé pour le type de document, les mises en page s'ouvrent à la place dans le générateur basé sur l'origine ; voir [Mises en page par origine](../../../../setup/document-types/origin-layouts.md). Si vous ouvrez une adresse du générateur sans mise en page, DocBits vous ramène à la liste : une mise en page n'est créée que lorsque vous sélectionnez **New layout**.

L'en-tête du générateur affiche le nom de la mise en page avec un crayon pour la renommer (une mise en page a besoin d'un nom pour être enregistrée), le **Type de document** et le **Type de mise en page**.

Choisissez un autre **Type de document** ou **Type de mise en page** pour passer à une mise en page de ce type. Si votre organisation possède exactement une mise en page du type cible, elle s'ouvre. Si elle en possède plusieurs, DocBits vous demande d'en choisir une (**Choisir une mise en page**). Si elle n'en possède pas encore, on vous demande s'il faut la créer : **Copy default** copie la mise en page par défaut du système, **Create empty** démarre avec une mise en page vide. La nouvelle mise en page porte le nom du type de document et du type de mise en page. Les modifications non enregistrées sont d'abord vérifiées, voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-fr.png" alt="Liste des types de documents par défaut avec la carte Facture, son badge Standard et les liens d'accès à ses plans, champs, tables et règles"><figcaption><p>Les plans d'un type de document s'ouvrent depuis sa carte.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-fr.png" alt="Boîte de dialogue Choisir une mise en page pour Facture – Approbation avec la liste des mises en page existantes et leur date de dernière modification"><figcaption><p>La boîte de dialogue <strong>Choisir une mise en page</strong> apparaît lorsque plusieurs mises en page du type cible existent.</p></figcaption></figure>

## Travailler avec les trois onglets du panneau

Le panneau de gauche comporte trois onglets : **Structure**, **Champs** et **Éléments**. Le Gestionnaire de mise en page s'ouvre sur **Champs**.

**Structure** présente la mise en page sous forme d'arborescence, dans l'ordre où les groupes et les champs apparaissent sur le document. Dépliez un groupe avec son chevron pour voir les champs qu'il contient ; le nom technique du champ apparaît dans le panneau **Propriétés** et à côté de son libellé. La zone de recherche filtre l'arborescence et, lorsque vous sélectionnez une ligne, l'élément correspondant est sélectionné sur le canevas.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-fr.png" alt="Gestionnaire de mise en page avec l'onglet Structure ouvert : l'arborescence dépliée jusqu'au groupe Delivery Details, le champ ID du fournisseur sélectionné, la mise en page de la facture sur le canevas et le panneau Propriétés à droite"><figcaption><p>L'arborescence Structure, le canevas et le panneau Propriétés.</p></figcaption></figure>

**Champs** réunit tous les champs proposés par le type de document, regroupés en groupes. Le compteur à droite du nom d'un groupe indique combien de ses champs sont déjà placés, par exemple **4/14**. Les trois boutons sous la zone de recherche, sans texte, filtrent la liste : tous les champs, uniquement ceux qui ne sont pas encore placés, ou uniquement ceux qui sont masqués. À côté de chaque libellé, la liste affiche le nom technique du champ en gris (raccourci s'il est long ; survolez le champ pour le voir en entier). Le panneau **Propriétés** l'affiche aussi, et vous pouvez configurer le champ lui-même dans les [paramètres Champs](../fields/configuring-field-properties-1.md). Chaque ligne affiche le libellé du champ ; une coche verte à droite signale les champs déjà présents dans la mise en page, qui apparaissent en grisé.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-fr.png" alt="Onglet Champs du Gestionnaire de mise en page avec ses trois boutons de filtre sous la recherche, le premier groupe ouvert avec son compteur 4/14 et les champs déjà placés, grisés et cochés"><figcaption><p>Filtrez les champs et repérez les champs déjà placés à leur coche.</p></figcaption></figure>

**Éléments** contient les blocs à faire glisser sur le canevas : **Groupes**, avec les groupes de cette mise en page, et **Éléments de formulaire**. Les éléments de formulaire dépendent de l'écran :

- Mises en page **Field Validation** : Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields et Sub Group.
- Mises en page **Approval**, **Reject** et **Review** : une palette différente avec PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes et Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-fr.png" alt="Onglet Éléments du Gestionnaire de mise en page : la section Groupes avec les huit groupes de la facture et la section Éléments de formulaire avec douze éléments"><figcaption><p>Les palettes Groupes et Éléments de formulaire.</p></figcaption></figure>

## Placer et organiser les éléments

- Faites glisser un champ depuis **Champs**, ou un élément depuis **Éléments**, dans le groupe où il doit apparaître. Les champs déjà placés portent une coche dans l'onglet **Champs**.
- Faites glisser un champ à l'intérieur d'un groupe ou d'un groupe à l'autre pour le réordonner.
- Le **+** au-dessus du canevas ajoute un groupe vide ; l'icône JSON à côté crée un groupe à partir d'une définition JSON.
- Dans l'en-tête d'un groupe, vous pouvez renommer le groupe via **Titre du groupe**, copier son JSON, le déplacer vers le bas ou vers le haut, ou le supprimer. La poignée à droite de l'en-tête sert à déplacer le groupe.
- Sélectionnez un champ sur le canevas pour ouvrir ses propriétés à droite. La petite barre d'outils qui apparaît sous le champ sélectionné permet de le retirer de la mise en page.

## Le panneau Propriétés

Le panneau de droite reste toujours ouvert et suit l'élément que vous avez sélectionné. Ses réglages sont répartis en **Affichage**, **Comportement**, **Valeurs et listes** et **Automatisation**, plus **Borders & spacing** pour les groupes et les séparateurs horizontaux et **Table** pour les éléments de tableau ; seules les sections qui s'appliquent à l'élément sélectionné sont affichées. **Affichage** regroupe le libellé, le nom du champ et la **Largeur de l'élément en pourcentage**, à choisir parmi les valeurs 25, 33, 50, 66, 75 et 100. Le détail de chaque option figure dans [Configurer les propriétés des champs](configuring-field-properties.md).

Les réglages de validation, d'OCR et de correspondance concernent le champ lui-même, pas la mise en page : configurez-les dans les [paramètres Champs](../fields/configuring-field-properties-1.md), qui sont distincts.

## Aperçu et enregistrement

Le canevas montre la mise en page telle qu'elle apparaîtra sur le document. Les onglets **Mise en page principale** et **Tableau** permettent de passer de la page à un tableau de lignes, et **Document** ouvre le document d'exemple à côté du canevas. Voir [Utiliser l'aperçu du modèle](using-the-template-preview.md).

Sélectionnez **Enregistrer** dans l'en-tête lorsque vous avez terminé (ou appuyez sur **Ctrl+S**). Voir [Enregistrer et appliquer les modifications](save-and-apply-changes.md) pour la vérification avant l'enregistrement, l'annulation et le rétablissement, les boutons JSON, les paramètres de mise en page et, pour le générateur basé sur l'origine, les modèles par défaut et l'application d'une mise en page aux origines.

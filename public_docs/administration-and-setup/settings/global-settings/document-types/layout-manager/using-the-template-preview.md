# Utiliser l’aperçu d’un modèle

Le Layout Builder affiche votre mise en page sur un canevas et peut afficher à côté le **document d’exemple** sur lequel la mise en page a été construite. Le document d’exemple est la page de test du modèle : il permet de vérifier où se trouvent chaque champ et chaque groupe sur une vraie page avant d’enregistrer quoi que ce soit.

Les exemples utilisent le type de document **Facture** et l’une de ses mises en page **Field Validation**. Pour accéder au générateur, voir [Naviguer dans le Layout Builder](navigating-the-layout-manager.md) ; en bref :

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Repérez **Facture** et sélectionnez **Layouts** sur sa carte. Cela ouvre **Layouts & Selection Rules**.
3. Sélectionnez **Edit** sur la mise en page à vérifier. Pour consulter une mise en page **System**, clonez-la d’abord : les mises en page système s’ouvrent en lecture seule.

Le générateur comporte trois zones : le panneau de gauche avec les onglets **Structure**, **Fields** et **Elements**, le canevas au milieu et le panneau **Properties** à droite. L’en-tête affiche le nom de la mise en page ainsi que les sélecteurs **Document Type** et **Layout type**.

<figure><img src="../../../../../.gitbook/assets/template-preview-builder-overview-en-20261102.png" alt="Le Layout Builder pour une mise en page Field Validation de la facture : le panneau de gauche avec les onglets Structure, Fields et Elements, le canevas au milieu avec les onglets Main layout et Table et le bouton Document, et le panneau Properties à droite."><figcaption><p><em>Illustration · anglais</em> — Le Layout Builder : structure et champs à gauche, canevas de la mise en page au milieu, propriétés à droite.</p></figcaption></figure>

## Le canevas : Main layout et Table

Deux onglets se trouvent au-dessus du canevas :

- **Main layout** — les champs et groupes de la mise en page. Faites-y glisser des champs entre des groupes ou réordonnez-les.
- **Table** — la zone de tableau de la mise en page, avec **AI Extracted table**, **Extracted table** et **PO Tables**. L’interrupteur à côté du nom de l’onglet active ou désactive cette zone.

La sélection d’un champ sur le canevas ouvre ses paramètres dans le panneau **Properties** à droite.

## Afficher le document d’exemple

Sélectionnez **Document** dans la barre d’onglets du canevas. Le document d’exemple s’ouvre dans un panneau **Document** qui glisse par-dessus la colonne Properties :

- Le panneau affiche les pages du document d’exemple, avec les zones de la mise en page dessinées par-dessus.
- Les **miniatures de pages** à côté de la page : une petite image par page du document d’exemple. Sélectionnez une miniature pour basculer l’aperçu et les zones dessinées sur cette page.
- **Zoom in** et **zoom out** dans l’en-tête du panneau agrandissent ou réduisent la page.
- **Close** (la croix × dans l’en-tête du panneau) masque le panneau et réaffiche la colonne Properties.

Le document d’exemple reste disponible pendant que vous modifiez : agencez la mise en page sur le canevas et vérifiez le résultat par rapport à la vraie page dans le panneau.

### Remplacer le document d’exemple

Sélectionnez **Upload** (le bouton flèche vers le haut) dans l’en-tête du panneau. Le panneau passe à une zone de dépôt : déposez un PDF sur **Drag and Drop file(s) here**, ou sélectionnez **Upload** pour choisir un fichier. DocBits lit les images de pages du fichier importé ; l’aperçu montre donc toujours un vrai document.

Conservez comme exemple un document typique du type que vous configurez, afin que ce que vous voyez corresponde à l’aspect des documents de production. Le bouton d’import n’est pas proposé sur les mises en page **System** en lecture seule.

<figure><img src="../../../../../.gitbook/assets/template-preview-document-upload-en-20261102.png" alt="Le panneau Document du Layout Builder avec la zone d’import ouverte : l’en-tête du panneau avec les boutons zoom avant, zoom arrière, import et fermer, et une zone de dépôt intitulée Drag and Drop file(s) here avec un bouton Upload."><figcaption><p><em>Illustration · anglais</em> — Remplacement du document d’exemple dans le panneau Document.</p></figcaption></figure>

## Ajouter des éléments et ajuster des champs

- L’onglet **Elements** liste les **Groups** de la mise en page et la palette **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes et d’autres. Faites glisser un élément sur le canevas pour l’ajouter.

<figure><img src="../../../../../.gitbook/assets/template-preview-form-elements-en-20261102.png" alt="L’onglet Elements du panneau de gauche du Layout Builder avec la section Groups et la palette Form Elements, listant Text, Label, Check Box, Horizontal Separator, Multi Check Box et Table Of Checkboxes."><figcaption><p><em>Illustration · anglais</em> — L’onglet Elements : groupes de la mise en page et palette Form Elements.</p></figcaption></figure>

- Le panneau **Properties** à droite affiche les paramètres du champ sélectionné en quatre sections : **Display**, **Behaviour**, **Values & lists** et **Automation**. Le nom technique du champ apparaît au-dessus de ces sections. Les options disponibles sont décrites dans [Configuration des propriétés des champs](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/template-preview-field-properties-en-20261102.png" alt="Le Layout Builder avec le champ Invoice number sélectionné sur le canevas et son panneau Properties à droite, affichant le nom de champ invoice_id et les sections Display, Behaviour, Values and lists et Automation."><figcaption><p><em>Illustration · anglais</em> — Le panneau Properties d’un champ sélectionné.</p></figcaption></figure>

## Enregistrer vos modifications

Le canevas et le document d’exemple montrent l’état actuel de la mise en page ; ils n’enregistrent rien par eux-mêmes. Sélectionnez **Save** dans la barre supérieure lorsque l’agencement vous convient ; jusque-là, vos modifications n’existent que dans le générateur. Ce que fait l’enregistrement et la manière dont une mise en page parvient aux documents qui l’utilisent sont décrits dans [Enregistrer et appliquer les modifications](save-and-apply-changes.md).

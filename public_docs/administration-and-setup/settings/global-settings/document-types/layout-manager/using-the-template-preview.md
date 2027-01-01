# Utiliser l’aperçu d’un modèle

Le Layout Builder affiche votre mise en page sur un canevas et peut afficher à côté le **document d’exemple** sur lequel la mise en page a été construite. Le document d’exemple est la page de test du modèle : il permet de vérifier où se trouvent chaque champ et chaque groupe sur une vraie page avant d’enregistrer quoi que ce soit.

Les exemples utilisent le type de document **Facture** et l’une de ses mises en page **Field Validation**. Pour accéder au générateur, voir [Naviguer dans le Layout Builder](navigating-the-layout-manager.md) ; en bref :

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Repérez **Facture** et sélectionnez **Layouts** sur sa carte. Cela ouvre **Layouts & Selection Rules**.
3. Sélectionnez **Edit** sur la mise en page à vérifier. Pour consulter une mise en page **System**, clonez-la d’abord : les mises en page système s’ouvrent en lecture seule.

Le générateur comporte trois zones : le panneau de gauche avec les onglets **Structure**, **Fields** et **Elements**, le canevas au milieu et le panneau **Properties** à droite. L’en-tête affiche le nom de la mise en page ainsi que les sélecteurs **Document Type** et **Layout type**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-builder-20270101-fr.png" alt="La structure apparaît à gauche de la zone de travail et les propriétés à droite." width="750"><figcaption><p>La structure apparaît à gauche de la zone de travail et les propriétés à droite.</p></figcaption></figure>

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

<figure><img src="../../../../../.gitbook/assets/layout-builder-upload-20270101-fr.png" alt="Déposez un fichier d’exemple dans le volet du document ou utilisez le bouton d’importation." width="712"><figcaption><p>Déposez un fichier d’exemple dans le volet du document ou utilisez le bouton d’importation.</p></figcaption></figure>

## Ajouter des éléments et ajuster des champs

- L’onglet **Elements** liste les **Groups** de la mise en page et la palette **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes et d’autres. Faites glisser un élément sur le canevas pour l’ajouter.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-20270101-fr.png" alt="L’onglet des éléments affiche les groupes, puis les éléments de formulaire disponibles." width="300"><figcaption><p>L’onglet des éléments affiche les groupes, puis les éléments de formulaire disponibles.</p></figcaption></figure>

- Le panneau **Properties** à droite affiche les paramètres du champ sélectionné en quatre sections : **Display**, **Behaviour**, **Values & lists** et **Automation**. Le nom technique du champ apparaît au-dessus de ces sections. Les options disponibles sont décrites dans [Configuration des propriétés des champs](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-20270101-fr.png" alt="Le numéro de facture est sélectionné. Son nom technique, invoice_id, apparaît à droite." width="750"><figcaption><p>Le numéro de facture est sélectionné. Son nom technique, invoice_id, apparaît à droite.</p></figcaption></figure>

## Enregistrer vos modifications

Le canevas et le document d’exemple montrent l’état actuel de la mise en page ; ils n’enregistrent rien par eux-mêmes. Sélectionnez **Save** dans la barre supérieure lorsque l’agencement vous convient ; jusque-là, vos modifications n’existent que dans le générateur. Ce que fait l’enregistrement et la manière dont une mise en page parvient aux documents qui l’utilisent sont décrits dans [Enregistrer et appliquer les modifications](save-and-apply-changes.md).

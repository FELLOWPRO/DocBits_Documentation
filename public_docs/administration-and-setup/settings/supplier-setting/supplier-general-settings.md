# Paramètres généraux des fournisseurs

<figure><img src="../../../.gitbook/assets/supplier_general_settings_dbdc838.png" alt="Page Supplier General Settings avec les six sections"><figcaption><p>Page Supplier General Settings. De haut en bas : General (champs d'invitation supplémentaires, Status, Vendor ID Grouping), Upload Logo, Policy and Privacy Statement et Supplier Registration Reference Documents.</p></figcaption></figure>

### Aperçu

La page **Supplier General Settings** configure l'apparence et le comportement du portail fournisseur pour vos fournisseurs. Ouvrez-la depuis **Paramètres → Supplier Settings → Supplier General Settings**. Elle est disponible pour les administrateurs. Elle comporte six sections :

* **General** — trois modules qui façonnent le workflow d'intégration des fournisseurs :
  * **Supplier Portal Additional Invitation Fields** : ajoutez des champs supplémentaires au formulaire d'inscription du fournisseur.
  * **Status** : définissez les statuts de workflow qu'un fournisseur peut traverser et qui peut approuver chacun d'eux.
  * **Vendor ID Grouping** : regroupez plusieurs identifiants fournisseur afin qu'ils soient traités comme un seul fournisseur.
* **Upload Logo** — le logo de l'entreprise affiché dans le portail fournisseur et dans les e-mails d'invitation.
* **Policy and Privacy Statement** — votre politique et déclaration de confidentialité pour le portail fournisseur, affichée sous forme de PDF.
* **Supplier Registration Reference Documents** — des documents de référence que les fournisseurs peuvent consulter pendant l'inscription.

Les sections n'ont de sens qu'une fois le module **Supplier Portal** activé ; voir [Portail fournisseurs](../../setup/supplier-portal/README.md) pour savoir comment l'activer.

### Supplier Portal Additional Invitation Fields

Par défaut, les fournisseurs s'inscrivent avec les champs standard de la présentation fournisseurs. Cette section vous permet de demander en plus des champs issus de vos données de référence fournisseurs (par exemple **VAT ID**, **Website**, **IBAN** ou **Contact Person**) pendant l'inscription.

1. Activez le commutateur **Supplier Portal Additional Invitation Fields**.
2. Dans la liste déroulante **Fields** qui apparaît, sélectionnez un ou plusieurs champs. La liste contient les champs définis pour le type de données de référence fournisseurs ; si elle est vide, les champs des données de référence fournisseurs n'ont pas encore été configurés dans votre organisation.
3. La sélection est enregistrée automatiquement. Les fournisseurs invités voient désormais les champs sélectionnés dans le formulaire d'inscription.

### Status

La section **Status** définit le workflow que traverse l'inscription d'un fournisseur. Le panneau de gauche liste tous les statuts dans l'ordre ; le panneau de droite configure le statut que vous sélectionnez. Pour la différence entre les états d'activation, d'invitation, d'inscription et d'approbation, voir [Portail fournisseurs — Comprendre l'accès et le statut](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Réorganiser les statuts** : faites glisser un statut par la poignée à sa gauche. Le nouvel ordre est enregistré automatiquement.
* **Sélectionner un statut** : cliquez sur un statut dans la liste pour le charger dans le panneau **Configure Status**. Les statuts intégrés sont verrouillés : leur nom et leurs paramètres d'approbation ne peuvent pas être modifiés, et ils ne peuvent pas être supprimés.
* **Status Name** : saisissez un nom pour créer un nouveau statut personnalisé (lorsqu'aucun n'est sélectionné), ou renommez le statut personnalisé sélectionné.
* **Approval Status** : activez **Mark this as a status that requires approval** si un fournisseur ne peut quitter ce statut qu'après une approbation explicite. Le statut porte alors un badge *Approval* dans la liste.
* **Who Can Approve** : lorsqu'un statut exige une approbation, choisissez quels rôles peuvent l'approuver — **Admin User**, le **Referrer** (l'utilisateur qui a invité le fournisseur), l'**Assignee**, et un nombre quelconque de **User Groups**.
* **Save Changes** enregistre le statut sélectionné ; **Reset** vide le formulaire.
* **Supprimer un statut personnalisé** : cliquez sur l'icône de corbeille à côté de celui-ci et confirmez. Les statuts intégrés ne peuvent pas être supprimés.

### Vendor ID Grouping

Utilisez **Vendor ID Grouping** lorsque le même fournisseur apparaît dans votre système sous plusieurs identifiants fournisseur (par exemple après une fusion ou entre plusieurs sites). Tous les identifiants d'un groupe sont traités comme un seul fournisseur dans le portail fournisseur.

1. Dans le champ de saisie, saisissez les identifiants fournisseur séparés par des virgules (par exemple `1001, 1002`).
2. Cliquez sur **Create new group**. Chaque groupe exige au moins deux identifiants ; sinon, un avertissement s'affiche et aucun groupe n'est créé.
3. Chaque groupe apparaît sous la forme d'une ligne de pastilles d'identifiants intitulée **GROUP 1**, **GROUP 2**, etc. Les modifications sont enregistrées automatiquement.
4. **Modifier un groupe** : cliquez sur sa ligne, ajustez la liste séparée par des virgules, puis cliquez sur **Save** (ou **Cancel** pour annuler).
5. **Supprimer un groupe** : cliquez sur l'icône de corbeille à la fin de la ligne.

### Upload Logo

Le logo identifie votre entreprise dans le portail fournisseur et dans les e-mails d'invitation, afin que les fournisseurs reconnaissent que le portail est le vôtre.

1. Dans la section **Upload Logo**, sélectionnez le champ de fichier et choisissez un fichier image sur votre ordinateur.
2. Un aperçu de l'image s'affiche à côté du champ.
3. Sélectionnez **Save** pour appliquer le logo. Si vous sélectionnez **Save** sans avoir choisi d'image, DocBits vous demande d'abord de téléverser une image.

Utilisez une image avec un fond transparent ou blanc, lisible en petite taille, et vérifiez le résultat dans le portail fournisseur après l'enregistrement. La page n'indique ni dimensions d'image ni taille de fichier requises ; si un logo est refusé ou semble incorrect, essayez un fichier plus petit dans un format d'image courant tel que PNG ou JPEG.

### Policy and Privacy Statement

Cette section affiche la politique et déclaration de confidentialité qui appartient à votre portail fournisseur, afin que les fournisseurs puissent voir comment leurs données sont traitées. Le document est affiché sous forme d'aperçu PDF. Si aucune déclaration n'a encore été téléversée, la section l'indique.

1. Dans la section **Policy and Privacy Statement**, téléversez le document.
2. Vérifiez l'aperçu affiché.

Faites relire le document par votre service juridique avant de le téléverser, et tenez-le à jour lorsque vos politiques changent.

### Supplier Registration Reference Documents

Cette section contient des documents qui aident les fournisseurs pendant l'inscription — par exemple un formulaire d'enregistrement à la TVA ou un modèle de licence commerciale. Les documents téléversés sont listés dans un tableau avec les colonnes **Name** et **File Type**.

* **Upload** : cliquez sur **Upload**, puis choisissez le fichier. Il apparaît dans le tableau une fois le téléversement terminé.
* **Preview** : cliquez sur l'icône en forme d'œil à côté du nom d'un document pour l'ouvrir dans une fenêtre d'aperçu.
* **Copy link** : utilisez l'action de copie dans la colonne **Actions** pour copier un lien vers le document dans le presse-papiers, par exemple pour l'ajouter à vos propres instructions.
* **Delete** : utilisez l'action de suppression dans la colonne **Actions** et confirmez l'invite.

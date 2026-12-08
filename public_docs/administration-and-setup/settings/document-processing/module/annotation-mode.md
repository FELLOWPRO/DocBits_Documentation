# Mode annotation

Le mode annotation permet de placer des notes directement sur un document pendant la validation. Vous pouvez modifier, déplacer ou supprimer une note avant de télécharger un PDF annoté. Votre administrateur doit d'abord activer la fonction pour l'organisation. Si un document contient des annotations, elles sont incluses lors de l'**export vers IDM**.

## Activer le mode annotation

Un administrateur ouvre **Paramètres → Traitement des documents → Module → Document Integration → Document Type** et active **Annotation Mode**. Si vous ne voyez pas le bouton d'annotation pendant la validation, demandez à un administrateur de vérifier ce paramètre ainsi que votre accès.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224104758.jpg" alt="Section Document Type avec Workflow Builder et Annotation Mode activés"><figcaption><p>La carte Document Type sous Paramètres → Traitement des documents → Module → Document Integration. Dans cet exemple, Annotation Mode est activé.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
DocBits Tutoriel sur le mode annotation : ajouter des notes dans la validation et télécharger avec/sans annotations
{% endembed %}

## Ajouter une note pendant la validation

1. Ouvrez le document dans l'[écran de validation](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Sélectionnez la **bulle** dans la barre d'outils à droite. Son infobulle indique **Activate annotation-mode**. Sélectionnez-la à nouveau pour quitter le mode annotation.
3. Faites glisser le pointeur sur la partie du PDF où la note doit apparaître. Une petite barre d'outils apparaît à côté de la zone sélectionnée.
4. Sélectionnez le **stylo** pour ouvrir **Create/Edit Annotation**. Saisissez la note dans **Annotation-Text**. Vous pouvez choisir la police et la taille, utiliser le **gras** ou l'*italique* et définir **Text-Color**. **Cancel** ferme la boîte de dialogue sans appliquer le texte ; **Save** l'applique à l'annotation sélectionnée.
5. Utilisez le bouton **disquette** de la barre d'outils de l'annotation pour enregistrer votre modification. Utilisez le bouton **corbeille** pour supprimer l'annotation si elle n'est plus nécessaire.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105047.jpg" alt="Bouton bulle dans la barre d'outils de validation pour entrer dans le mode annotation"><figcaption><p>Ouvrez le mode annotation depuis la barre d'outils de validation.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105556.jpg" alt="Barre d'outils de l'annotation avec stylo pour modifier, disquette pour enregistrer et corbeille pour supprimer"><figcaption><p>La barre d'outils apparaît après la sélection d'une zone sur le PDF.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105351.jpg" alt="Boîte de dialogue Create/Edit Annotation avec police, taille, gras, italique, couleur du texte, zone de texte, Cancel et Save"><figcaption><p>Rédigez et mettez en forme la note dans la boîte de dialogue d'annotation.</p></figcaption></figure>

## Gérer une note existante

Sélectionnez une note en mode annotation pour afficher sa barre d'outils. Utilisez le **stylo** pour modifier le texte ou la mise en forme, faites glisser la note sélectionnée pour la déplacer ou utilisez la **corbeille** pour la supprimer. Vous pouvez créer plusieurs annotations dans le même document. Les annotations ne sont visibles que lorsque le mode annotation est activé, et elles apparaissent sur le PDF après leur enregistrement. Le bouton bulle n'indique pas si un document comporte déjà des notes ; activez le mode annotation pour les voir.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105935.jpg" alt="Note enregistrée sur une facture d'exemple, avec les boutons de modification, d'enregistrement et de suppression en dessous"><figcaption><p>Une note enregistrée reste visible sur le document en mode annotation.</p></figcaption></figure>

Les annotations sont également disponibles pendant l'[approbation des documents](../../global-settings/document-types/more-settings/approval/README.md), où vous pouvez les consulter, les ajouter et les modifier. Pour la sortie via Infor IDM, voir [Export vers IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## Télécharger le PDF d'origine ou annoté

Dans le **Dashboard**, ouvrez le menu d'actions à trois points du document. Choisissez **Download** pour le PDF d'origine ou **Download annotated PDF** pour la version avec les notes enregistrées. L'option annotée apparaît après l'enregistrement d'une annotation. Le menu propose aussi **Validate** (ouvrir l'écran de validation), **Assign to** (choisir une personne), **Document flow** (afficher le [flux du document](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)), **Restart** (traiter à nouveau le document), **Document Logs** (consulter l'activité) et **Delete** (supprimer le document). N'utilisez ces actions que si vous avez l'intention de modifier ou de consulter le document. Toutes les entrées, leurs conditions et leurs effets sont expliqués dans [Actions de ligne](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md).

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224115302.jpg" alt="Menu d'actions du tableau de bord avec Download pour le PDF d'origine et Download annotated PDF pour les notes enregistrées"><figcaption><p>Choisissez la version du PDF dont vous avez besoin dans le menu d'actions du document.</p></figcaption></figure>

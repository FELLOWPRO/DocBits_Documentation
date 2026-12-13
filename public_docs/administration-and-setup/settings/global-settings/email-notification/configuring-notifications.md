# Configurer les notifications par e-mail

Les notifications par e-mail peuvent alerter les destinataires lorsqu'un document atteint un statut choisi. Avant de créer une notification, assurez-vous qu'un [modèle d'e-mail](../e-mail-templates.md) existe pour le type de document que vous souhaitez utiliser.

## Ouvrir la liste des notifications

Dans **Paramètres**, choisissez **Communication et notifications → Notification par e-mail**. La liste affiche les règles existantes avec leur type de document, leur statut, leur priorité, leur délai, leur destinataire et leur dernière modification. Sélectionnez **Nouveau** pour créer une règle.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-list-en.png" alt="Liste des paramètres Notification par e-mail avec le bouton Nouveau au-dessus du tableau des règles"><figcaption><p><em>Illustration · anglais</em> — Sélectionnez Nouveau pour configurer une notification par e-mail.</p></figcaption></figure>

## Définir une règle

La boîte de dialogue **Nouveau** contient les éléments suivants :

| Élément | Que saisir |
| --- | --- |
| **Nom** | Un nom que vous reconnaîtrez dans la liste des notifications. Utilisez des lettres, des chiffres et des espaces. |
| **Type de document** | Le type de document auquel cette règle s'applique. Choisissez-le avant de sélectionner un modèle. |
| **Sélectionner un modèle d'e-mail** | Un modèle pour le type de document choisi. Le sélecteur n'est pas disponible tant que les modèles correspondants ne sont pas chargés. |
| **Statut** | Le statut du document qui déclenche la notification. |
| **Priorité** | **Faible**, **Moyenne** ou **Élevée**. La valeur est enregistrée avec la règle et affichée dans la colonne **Priorité** de la liste des notifications, afin de distinguer les règles urgentes des règles courantes. |
| **Unité de temps** et **Délai** | La durée d'attente avant l'envoi. L'unité de temps est en minutes, en heures ou en jours. L'e-mail n'est envoyé que si le statut du document est toujours inchangé après le délai. Pour les minutes, le délai doit être d'au moins cinq ; saisissez un nombre entier. |
| **Ne pas répéter / Répéter** | Activez **Répéter** si la notification doit être renvoyée tant que la condition s'applique, par exemple comme rappel pour un document qui reste dans le statut. |
| **Envoi d'un courrier électronique à l'utilisateur/groupe désigné** | Envoie le message au destinataire affecté au document au lieu d'une adresse fixe. Cela masque **Adresse e-mail**. |
| **Adresse e-mail** | Saisissez une adresse valide lorsque l'option du destinataire affecté est désactivée. |
| **Renvoyer la notification en cas de réaffectation** | Renvoie le message si le document est affecté à une autre personne, afin que le nouveau destinataire soit lui aussi informé. |

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-create-en.png" alt="Formulaire de nouvelle notification par e-mail avec nom, type de document, modèle, statut, priorité, minutage, destinataire et Enregistrer"><figcaption><p><em>Illustration · anglais</em> — Choisissez un type de document et son modèle d'e-mail, puis définissez le déclencheur et le destinataire.</p></figcaption></figure>

Lorsque **Envoi d'un courrier électronique à l'utilisateur/groupe désigné** est sélectionné, le champ fixe **Adresse e-mail** disparaît. Le libellé du commutateur de répétition passe de **Ne pas répéter** à **Répéter**.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-recipient-repeat-en.png" alt="Formulaire de notification avec Répéter activé et Envoi d'un courrier électronique à l'utilisateur/groupe désigné sélectionné"><figcaption><p><em>Illustration · anglais</em> — Utilisez l'option du destinataire affecté lorsque le responsable du document doit recevoir l'e-mail.</p></figcaption></figure>

Sélectionnez **Enregistrer** pour ajouter la règle à la liste, ou **Annuler** pour abandonner le brouillon. Si **Sélectionner un modèle d'e-mail** n'offre aucun choix, créez d'abord un modèle pour le type de document sélectionné, puis revenez à cette boîte de dialogue.

## Conseils pour de bonnes règles de notification

* **Choisissez soigneusement les déclencheurs.** Ne créez des règles que pour les statuts où quelqu'un doit agir, afin que les destinataires ne soient pas submergés d'e-mails.
* **Utilisez le délai et la répétition avec modération.** Un délai court associé à **Répéter** peut générer de nombreux e-mails pour un même document. Commencez avec un délai plus long et raccourcissez-le si nécessaire.
* **Privilégiez l'utilisateur ou le groupe affecté** plutôt qu'une adresse e-mail fixe, afin que les changements de responsabilité n'exigent aucune modification de la règle.
* **Maintenez à jour les adresses fixes** lorsque vous utilisez **Adresse e-mail**, par exemple après des changements de personnel.
* **Testez chaque nouvelle règle** avec un document de test dans le statut sélectionné, et contrôlez le résultat dans les [journaux de la règle](managing-notifications.md).

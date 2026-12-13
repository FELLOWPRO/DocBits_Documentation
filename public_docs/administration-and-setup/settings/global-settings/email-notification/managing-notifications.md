# Gestion des notifications

Ouvrez **Paramètres → Communication et notifications → Notification par e-mail** pour afficher les règles de votre organisation. Une règle relie un statut de document à un modèle d'e-mail et à un destinataire. L'exemple ci-dessous présente une règle pour des factures.

## Exemple : une facture est prête pour la validation

Avant de créer une règle, préparez un modèle d'e-mail pour **Facture** sous **Paramètres → Communication et notifications → Modèles d'e-mails**. Le modèle fournit l'objet et le message de l'e-mail.

1. Sélectionnez **+ Nouveau** sur la page **Notification par e-mail**.
2. Saisissez un nom tel que **Invoice ready for validation**, sélectionnez **Facture** comme type de document et choisissez le modèle d'e-mail préparé.
3. Choisissez **Prêt pour la validation** comme statut et **Moyenne** comme priorité. Définissez **Unité de temps** sur **MINUTES** et **Délai** sur **10**. Le délai minimum en minutes est de cinq.
4. Sélectionnez **Envoi d'un courrier électronique à l'utilisateur/groupe désigné**. Activez **Ne pas répéter** si le message ne doit être envoyé qu'une seule fois. Vérifiez le destinataire et le minutage, puis sélectionnez **Enregistrer**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-form-en-20260930.png" alt="Règle de notification remplie pour Facture, Prêt pour la validation, un délai de dix minutes et l'utilisateur ou le groupe désigné"><figcaption><p><em>Illustration · anglais</em> — La règle d'exemple ouverte pour modification. Ses valeurs montrent quand et à qui la notification est envoyée.</p></figcaption></figure>

La règle apparaît désormais dans la liste. Vérifiez le nom, le type de document, le statut, le délai et le destinataire avant d'activer une règle. Une règle qui n'est pas active propose **Activer** dans son menu **Actions**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-list-en-20260930.png" alt="Liste Notification par e-mail avec la règle d'exemple pour Facture"><figcaption><p><em>Illustration · anglais</em> — La règle apparaît dans la liste.</p></figcaption></figure>

## Modifier, activer ou supprimer une règle

Ouvrez le menu **Actions** de la ligne. **Éditer** ouvre la règle et ses valeurs actuelles. **Activer** active une règle inactive ; une règle active propose **Désactiver** à la place. **Journaux** ouvre l'historique des notifications de la règle : pour chaque notification, il indique le nom du document, l'heure du déclenchement, le destinataire et le statut, afin que vous puissiez vérifier si et quand un e-mail a été envoyé pour un document. **Supprimer** supprime la règle après confirmation. Vérifiez les destinataires et le minutage avant d'activer ou de modifier une règle : un délai court associé à **Répéter** peut entraîner de nombreux e-mails pour un même document.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-actions-en-20260930.png" alt="Menu Actions d'une règle de notification inactive avec Éditer, Activer, Journaux et Supprimer"><figcaption><p><em>Illustration · anglais</em> — Les actions disponibles dépendent de l'état actif de la règle.</p></figcaption></figure>

Si la liste affiche **No Record Found!**, créez d'abord une règle. Si les listes **Type de document** ou de modèles d'e-mail sont vides, configurez un type de document actif et un modèle correspondant avant de revenir à ce formulaire.

Pour la configuration initiale, voir [Configurer les notifications](configuring-notifications.md). Si les e-mails n'arrivent pas comme prévu, voir [Dépannage](troubleshooting.md).

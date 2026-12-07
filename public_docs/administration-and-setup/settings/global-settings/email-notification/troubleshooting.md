# Dépannage

Si un e-mail attendu n'arrive pas, parcourez le tableau suivant. Vérifiez d'abord la règle, puis le document, puis le destinataire.

| Symptôme | Cause probable | Que faire |
| --- | --- | --- |
| Aucun e-mail | La règle n'est pas active. | Dans **Paramètres → Communication et notifications → Notification par e-mail**, ouvrez le menu **Actions** de la règle et sélectionnez **Activer**. |
| Aucun e-mail pour un document | Le document n'a jamais atteint le statut de la règle, ou son type diffère du type de la règle. | Comparez le statut et le type de document du document avec la règle. |
| L'e-mail arrive plus tard que prévu | Le délai de la règle n'est pas encore écoulé. Le délai minimum est de cinq minutes. | Vérifiez **Unité de temps** et **Délai** de la règle. |
| Aucun e-mail alors que le délai est écoulé | Le statut du document a changé avant la fin du délai. L'e-mail n'est envoyé que si le statut est inchangé après le délai. | Ouvrez les **Journaux** de la règle pour voir quelles notifications ont été déclenchées. |
| Le modèle ne peut pas être sélectionné dans la règle | Il n'existe aucun modèle d'e-mail pour le type de document. | Créez un modèle pour le type de document sous **Paramètres → Communication et notifications → Modèles d'e-mails**, puis revenez à la règle. Voir [Modèles d'e-mails](../e-mail-templates.md). |
| Le destinataire ne reçoit pas l'e-mail | **Envoi d'un courrier électronique à l'utilisateur/groupe désigné** est activé, mais personne n'est affecté au document, ou l'adresse e-mail fixe est erronée. | Vérifiez l'affectation du document ou l'**Adresse e-mail** de la règle. Demandez aussi au destinataire de consulter son dossier de courrier indésirable. |
| Trop d'e-mails | **Répéter** est activé avec un délai court. | Passez à **Ne pas répéter** ou allongez le délai. |

## Consulter les journaux

Ouvrez le menu **Actions** de la règle et sélectionnez **Journaux**. Le journal indique, pour chaque notification, le nom du document, l'heure du déclenchement, le destinataire et le statut. Si le document n'apparaît pas dans le journal, la règle n'a pas été déclenchée pour lui. S'il y apparaît, l'e-mail a été déclenché ; l'étape suivante consiste alors à vérifier l'adresse du destinataire et le dossier de courrier indésirable.

# Modifier le statut en

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

## Objectif

La carte de Workflow **Change Status to** attribue au document un nouveau statut, par exemple pour l'envoyer en approbation ou pour le marquer comme rejeté. Vous la trouvez dans le workflow designer sous **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4" %}

**Vidéo :** carte Change status et prévention des boucles · 0:44 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=0.25)

La carte Change status attribue un nouveau statut au document, par exemple Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=10.116)

Trigger workflows détermine ce qui se passe ensuite. Lorsqu'il est activé et que le nouveau statut est un statut qui démarre des processus, comme Ready for validation, les processus s'exécutent à nouveau pour ce document.

**Désactivé : pas de boucle** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=23.05)

Si un processus définit un statut qui démarre le même processus à nouveau, il peut s'exécuter en boucle. Désactivez trigger workflows lorsque le changement de statut ne doit démarrer aucun processus.

**Exemple : rejet, pas de nouveau démarrage** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=35.416)

Par exemple : une vérification échoue, cette carte définit le statut sur Rejected avec trigger workflows désactivé, de sorte que rien ne redémarre.

</details>

## Paramètres

### Status

Le statut que le document reçoit. Vous pouvez choisir :

| Status | Signification |
| --- | --- |
| **Error** | Le document est marqué comme comportant une erreur. |
| **Rejected** | Le document est rejeté. |
| **Ready for validation** | Le document attend qu'un utilisateur le contrôle lors de la validation. |
| **Pending Approval** | Le document attend une approbation. |
| **Pending second approval** | Le document attend la deuxième approbation. |
| **Archived** | Le document est déplacé vers l'archive. Lorsqu'il est restauré, il retrouve son statut précédent. |
| **Finished** | Le traitement du document est terminé. |
| **Exported** | Le document a été exporté mais reste ouvert, par exemple pour pouvoir encore être renvoyé en approbation. |

Définir un statut n'exécute pas l'étape qui le sous-tend. Par exemple, **Pending second approval** ne signifie pas que quelqu'un a donné la première approbation.

### Trigger Workflows (version 3 uniquement)

Détermine si le changement de statut peut démarrer des processus.

* **false:** aucun processus n'est démarré par ce changement de statut. Utilisez cette valeur, sauf si un autre processus doit poursuivre le document dans son nouveau statut.
* **true:** DocBits démarre les processus dont les conditions correspondent au document dans son nouveau statut. Ils démarrent une fois le processus en cours terminé. La carte ne les attend pas et n'indique pas s'ils ont réussi ; voir les Workflow log.

Choisissez toujours une valeur. Avec **true**, assurez-vous que le processus qui contient cette carte ne correspond pas lui-même au nouveau statut, sinon il s'exécute une deuxième fois. Voir [Modifier le statut sans redémarrer votre processus](../../../workflow-learning-path/status-and-reentry.md).

## Versions de la carte

| Version | Paramètres | Démarre des processus après la modification |
| --- | --- | --- |
| **1** | Status | Oui, toujours |
| **2** | Status | Oui, toujours |
| **3** | Status, Trigger Workflows | Uniquement avec **Trigger Workflows** = **true** |

Les versions 1 et 2 fonctionnent de la même manière. La version 3 ajoute **Trigger Workflows**, ce qui vous permet de décider si le nouveau statut démarre d'autres processus. Utilisez la version 3 pour les nouveaux processus. Si vous repassez une carte existante de la version 3 à une version plus ancienne, **Trigger Workflows** ne s'applique plus et chaque changement de statut peut redémarrer des processus.

## Bon à savoir

* **Même statut, aucun effet.** Si le document a déjà le statut choisi, rien ne change et aucun processus ne démarre.
* **Archived ne démarre jamais de processus**, dans aucune version.
* **Les Webhooks ne sont pas concernés.** Les Webhooks pour les changements de statut sont envoyés quel que soit votre choix pour **Trigger Workflows**.
* **Un changement peut être refusé.** Si votre organisation verrouille les documents terminés, un document **Finished** ne peut être déplacé que vers **Archived** ou **Error**. Tout autre changement est refusé, le statut reste tel qu'il était et le Workflow log affiche une erreur.
* **Les tests ne font que simuler.** Dans un Test Card ou un Advanced Test du workflow designer, les cartes suivantes voient le nouveau statut, mais le statut n'est pas enregistré et aucun processus n'est démarré.

## Exemple

**Objectif :** après les vérifications, envoyer une facture en approbation.

1. Conditions : **Document type** est _Invoice_ et **Document status** **Is** **Ready for validation**.
2. **Change Status to** (version 3) : **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Résultat :** la facture passe à **Pending Approval** et attend une approbation. Aucun autre processus n'est démarré par le changement, et ce processus ne s'exécute pas à nouveau car le document n'est plus **Ready for validation**.

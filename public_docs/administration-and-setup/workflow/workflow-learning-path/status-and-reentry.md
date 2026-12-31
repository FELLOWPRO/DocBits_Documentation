---
description: >-
  Utilisez la carte Change Status to pour qu’un changement de statut ne
  relance pas le même Workflow.
---

# Changer le statut sans relancer votre Workflow

Lorsqu’un document reçoit un nouveau statut, DocBits lance les Workflows prévus pour ce statut. Cela peut inclure le Workflow qui vient de modifier le statut. Si ses conditions sont toujours remplies, il s’exécute à nouveau et crée une deuxième tâche ou un deuxième export.

Cette page montre comment configurer votre Workflow pour que chaque document ne le traverse qu’une seule fois.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4" %}

**Vidéo :** Carte Change status et prévention des boucles · 0:44 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=0.25)

La carte Change status attribue un nouveau statut au document, par exemple Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=10.116)

Trigger workflows décide de ce qui se passe ensuite. Lorsqu’il est activé et que le nouveau statut fait partie de ceux qui lancent des Workflows, comme Ready for validation, les Workflows s’exécutent à nouveau pour ce document.

**Désactivé : pas de boucle** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=23.05)

Si un Workflow définit un statut qui relance ce même Workflow, il peut tourner en boucle. Désactivez Trigger workflows lorsque le changement de statut ne doit lancer aucun Workflow.

**Exemple : rejet, aucun nouveau démarrage** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/fr.mp4#t=35.416)

Par exemple : une vérification échoue, cette carte définit le statut Rejected avec Trigger workflows désactivé, ainsi rien ne redémarre.

</details>

## Le réglage qui compte

La carte [Change Status to](../cards-overview/then/status/change-status-to.md) définit le nouveau statut. Son réglage **Trigger Workflows** détermine si ce changement de statut peut lancer des Workflows :

* **false :** aucun Workflow n’est lancé. Utilisez cette valeur sauf si un autre Workflow doit poursuivre le traitement du document.
* **true :** DocBits lance les Workflows dont les conditions correspondent au document dans son nouveau statut. Cela peut inclure le Workflow qui a effectué le changement.

La page de la carte décrit tous les statuts et les versions de la carte.

## Quels Workflows démarrent après un changement de statut

Lorsque **Trigger Workflows** est défini sur **true**, DocBits examine chaque Workflow actif et vérifie ses conditions sur le type et le statut du document, par exemple une carte **Document status**. Un Workflow démarre si le document, avec son nouveau statut, y correspond.

Un Workflow qui ne vérifie pas le statut correspond à **tous** les statuts. Ainsi, lorsqu’il modifie lui-même le statut, le nouveau statut le relance.

Modifier un document vers le statut qu’il possède déjà n’a aucun effet : le statut reste inchangé et aucun Workflow ne démarre.

## Exemple : une exécution ou deux

La règle : une fois que votre Workflow a fait son travail, ses propres conditions ne doivent plus être remplies.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-fr.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>Le même Workflow avec et sans condition sur le statut</p></figcaption></figure>

À droite, le Workflow s’exécute une deuxième fois et crée une tâche en double. Il s’arrête là uniquement parce que le deuxième changement de statut définit un statut que le document possède déjà.

**Deux Workflows peuvent se lancer mutuellement.** Si un Workflow définit **Pending Approval** et qu’un autre remet le document sur **Ready for validation**, tous deux avec **true**, ils continuent de se relancer l’un l’autre. Donnez à chaque Workflow une condition sur le statut dont il part et n’utilisez **true** que là où c’est nécessaire.

## Configuration pas à pas

1. **Utilisez la version 3 de Change Status to.** Les versions antérieures ne disposent pas du réglage **Trigger Workflows** (voir [Card versions](../cards-overview/then/status/change-status-to.md#versions-de-la-carte)).
2. **Vérifiez le statut de départ.** Ajoutez la carte **And** **Document status** (sous **And → Status**) et définissez-la sur **Is** **Ready for validation**. Voir [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Si le statut seul ne permet pas de savoir si l’étape est terminée, vérifiez aussi un champ que votre Workflow remplit lorsqu’il a terminé.
3. **Ajoutez l’action**, par exemple créer une tâche ou exporter le document.
4. **Ajoutez Change Status to** et choisissez le statut suivant, par exemple **Pending Approval**.
5. **Choisissez Trigger Workflows.** Commencez par **false**. Choisissez **true** uniquement si un autre Workflow doit poursuivre avec le nouveau statut.
6. **Testez avec un vrai document.** Vérifiez qu’exactement une tâche ou un export a été créé et que le document possède le nouveau statut.

{% hint style="info" %}
Les tests dans le concepteur de Workflows ne font que simuler le changement de statut. Le statut n’est pas enregistré et aucun autre Workflow ne démarre. Pour voir le comportement réel, utilisez un vrai document.
{% endhint %}

## Protection intégrée

DocBits limite les dégâts lorsque des Workflows se relancent les uns les autres encore et encore :

* **Une seule exécution de Workflow à la fois par document.** Les exécutions d’un même document s’attendent mutuellement, et chaque exécution voit le document tel que la précédente l’a laissé.
* **Limite d’exécutions.** Par défaut, le même Workflow s’exécute au maximum 50 fois sur un document. Au-delà, DocBits cesse de le lancer pour ce document.

Ces limites finissent par arrêter la répétition, mais de nombreuses tâches ou de nombreux exports peuvent déjà exister à ce moment-là. C’est une condition sur le statut qui l’empêche. Si un doublon représentait un vrai problème, vérifiez aussi son existence avant d’agir, par exemple si une tâche ouverte existe déjà pour le document.

## Voir aussi

* [Change Status to](../cards-overview/then/status/change-status-to.md) : la carte, ses statuts et ses versions
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md) : vérifier le statut du document dans une condition
* [Quand mon Workflow s’exécute-t-il ?](workflow-execution-model.md)
* [Vue d’ensemble du parcours d’apprentissage](./)

# Cambiar estado a

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Versión 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Versión 3</p></figcaption></figure>

## Propósito

La tarjeta **Change Status to** asigna al documento un nuevo estado, por ejemplo para enviarlo a aprobación o para marcarlo como rechazado. La encuentras en el workflow designer, en **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4" %}

**Vídeo:** tarjeta Change status y prevención de bucles · 0:44 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=0.25)

La tarjeta Change status asigna al documento un nuevo estado, por ejemplo Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=10.116)

Trigger Workflows decide qué ocurre a continuación. Cuando está activado y el nuevo estado es uno que inicia Workflows, como Ready for validation, los Workflows se ejecutan de nuevo para este documento.

**Desactivado: sin bucle** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=23.05)

Si un Workflow asigna un estado que inicia el mismo Workflow de nuevo, puede ejecutarse en bucle. Desactiva Trigger Workflows cuando el cambio de estado no deba iniciar ningún Workflow.

**Ejemplo: rechazar, sin nuevo inicio** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=35.416)

Por ejemplo: una comprobación falla, esta tarjeta asigna el estado Rejected con Trigger Workflows desactivado, así no se inicia nada de nuevo.

</details>

## Ajustes

### Status

El estado que recibe el documento. Puedes elegir:

| Status | Significado |
| --- | --- |
| **Error** | El documento se marca como que tiene un error. |
| **Rejected** | El documento se rechaza. |
| **Ready for validation** | El documento espera a que un usuario lo revise en la validación. |
| **Pending Approval** | El documento espera la aprobación. |
| **Pending second approval** | El documento espera la segunda aprobación. |
| **Archived** | El documento se mueve al archivo. Cuando se restaura, recupera su estado anterior. |
| **Finished** | El procesamiento del documento ha finalizado. |
| **Exported** | El documento se ha exportado pero sigue abierto, por ejemplo para que todavía se pueda enviar de vuelta a aprobación. |

Asignar un estado no ejecuta el paso que hay detrás. Por ejemplo, **Pending second approval** no significa que alguien haya dado la primera aprobación.

### Trigger Workflows (solo versión 3)

Decide si el cambio de estado puede iniciar Workflows.

* **false:** este cambio de estado no inicia ningún Workflow. Úsalo salvo que otro Workflow deba continuar con el documento en su nuevo estado.
* **true:** DocBits inicia los Workflows cuyas condiciones coinciden con el documento en su nuevo estado. Se inician después de que el Workflow actual haya terminado. La tarjeta no los espera ni muestra si tuvieron éxito; consulta los Workflow logs.

Elige siempre un valor. Con **true**, asegúrate de que el Workflow que contiene esta tarjeta no coincida con el nuevo estado, o se ejecutará una segunda vez. Consulta [Cambiar el estado sin reiniciar tu Workflow](../../../workflow-learning-path/status-and-reentry.md).

## Versiones de la tarjeta

| Versión | Ajustes | Inicia Workflows después del cambio |
| --- | --- | --- |
| **1** | Status | Sí, siempre |
| **2** | Status | Sí, siempre |
| **3** | Status, Trigger Workflows | Solo con **Trigger Workflows** = **true** |

Las versiones 1 y 2 funcionan igual. La versión 3 añade **Trigger Workflows**, así puedes decidir si el nuevo estado inicia otros Workflows. Usa la versión 3 para Workflows nuevos. Si cambias una tarjeta existente de la versión 3 a una versión anterior, **Trigger Workflows** ya no se aplica y cada cambio de estado puede iniciar Workflows de nuevo.

## Conviene saber

* **Mismo estado, sin efecto.** Si el documento ya tiene el estado elegido, no cambia nada y no se inicia ningún Workflow.
* **Archived nunca inicia Workflows**, en ninguna versión.
* **Los Webhooks no se ven afectados.** Los Webhooks para cambios de estado se envían sea cual sea el valor que elijas en **Trigger Workflows**.
* **Un cambio puede rechazarse.** Si tu organización bloquea los documentos terminados, un documento **Finished** solo puede moverse a **Archived** o **Error**. Cualquier otro cambio se rechaza, el estado queda como estaba y el Workflow log muestra un error.
* **Las pruebas solo simulan.** En una prueba de tarjeta o en Advanced Test del workflow designer, las tarjetas siguientes ven el nuevo estado, pero el estado no se guarda y no se inicia ningún Workflow.

## Ejemplo

**Objetivo:** después de las comprobaciones, enviar una factura a aprobación.

1. Condiciones: **Document type** es _Invoice_ y **Document status** **Is** **Ready for validation**.
2. **Change Status to** (versión 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Resultado:** la factura pasa a **Pending Approval** y espera la aprobación. El cambio no inicia ningún otro Workflow, y este Workflow no se ejecuta de nuevo porque el documento ya no está en **Ready for validation**.

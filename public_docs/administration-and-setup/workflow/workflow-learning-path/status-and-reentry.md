---
description: >-
  Use la tarjeta Change Status to de forma que un cambio de estado no vuelva a
  iniciar el mismo Workflow.
---

# Cambiar el estado sin volver a iniciar su Workflow

Cuando un documento recibe un nuevo estado, DocBits inicia los Workflows previstos para ese estado. Entre ellos puede estar el Workflow que acaba de cambiar el estado. Si sus condiciones se siguen cumpliendo, se ejecuta de nuevo y crea una segunda tarea o exportación.

Esta página muestra cómo configurar su Workflow para que cada documento pase por él una sola vez.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4" %}

**Vídeo:** Tarjeta Change status y prevención de bucles · 0:44 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=0.25)

La tarjeta Change status asigna al documento un nuevo estado, por ejemplo Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=10.116)

Trigger workflows decide qué ocurre a continuación. Cuando está activado y el nuevo estado es uno que inicia Workflows, como Ready for validation, los Workflows se ejecutan de nuevo para este documento.

**Desactivado: sin bucle** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=23.05)

Si un Workflow asigna un estado que vuelve a iniciar el mismo Workflow, puede ejecutarse en bucle. Desactive Trigger workflows cuando el cambio de estado no deba iniciar ningún Workflow.

**Ejemplo: rechazar, sin nuevo inicio** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/es.mp4#t=35.416)

Por ejemplo: una comprobación falla, esta tarjeta asigna el estado Rejected con Trigger workflows desactivado, de modo que nada se inicia de nuevo.

</details>

## El ajuste que importa

La tarjeta [Change Status to](../cards-overview/then/status/change-status-to.md) asigna el nuevo estado. Su ajuste **Trigger Workflows** decide si este cambio de estado puede iniciar Workflows:

* **false:** no se inicia ningún Workflow. Úselo salvo que otro Workflow deba continuar con el documento.
* **true:** DocBits inicia los Workflows cuyas condiciones coinciden con el documento en su nuevo estado. Entre ellos puede estar el Workflow que hizo el cambio.

La página de la tarjeta describe todos los estados y las versiones de la tarjeta.

## Qué Workflows se inician después de un cambio de estado

Con **Trigger Workflows** en **true**, DocBits revisa cada Workflow habilitado y comprueba sus condiciones sobre el tipo de documento y el estado, por ejemplo una tarjeta **Document status**. Un Workflow se inicia si el documento, con su nuevo estado, coincide.

Un Workflow que no comprueba el estado coincide con **cualquier** estado. Por eso, cuando cambia el estado él mismo, el nuevo estado lo vuelve a iniciar.

Cambiar un documento al estado que ya tiene no hace nada: el estado se mantiene y no se inicia ningún Workflow.

## Ejemplo: se ejecuta una vez o dos

La regla: una vez que su Workflow ha hecho su trabajo, sus propias condiciones ya no deben coincidir.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-es.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>El mismo Workflow con y sin condición de estado</p></figcaption></figure>

A la derecha, el Workflow se ejecuta una segunda vez y crea una tarea duplicada. Solo se detiene ahí porque el segundo cambio de estado asigna un estado que el documento ya tiene.

**Dos Workflows pueden iniciarse mutuamente.** Si un Workflow asigna **Pending Approval** y otro devuelve el documento a **Ready for validation**, ambos con **true**, se inician el uno al otro una y otra vez. Dé a cada Workflow una condición sobre el estado del que parte y use **true** solo donde sea necesario.

## Configúrelo paso a paso

1. **Use la versión 3 de Change Status to.** Las versiones anteriores no tienen el ajuste **Trigger Workflows** (consulte [Card versions](../cards-overview/then/status/change-status-to.md#versiones-de-la-tarjeta)).
2. **Compruebe el estado inicial.** Añada la tarjeta **And** **Document status** (en **And → Status**) y ajústela a **Is** **Ready for validation**. Consulte [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Si el estado por sí solo no indica si el paso está hecho, compruebe también un campo que su Workflow rellene cuando termine.
3. **Añada la acción**, por ejemplo crear una tarea o exportar el documento.
4. **Añada Change Status to** y elija el siguiente estado, por ejemplo **Pending Approval**.
5. **Elija Trigger Workflows.** Empiece con **false**. Elija **true** solo si otro Workflow debe continuar con el nuevo estado.
6. **Pruébelo con un documento real.** Compruebe que se ha creado exactamente una tarea o exportación y que el documento tiene el nuevo estado.

{% hint style="info" %}
Las pruebas en el diseñador de Workflows solo simulan el cambio de estado. El estado no se guarda y no se inicia ningún otro Workflow. Para ver el comportamiento real, use un documento real.
{% endhint %}

## Protección integrada

DocBits limita los daños cuando los Workflows se inician unos a otros una y otra vez:

* **Una ejecución de Workflow a la vez por documento.** Las ejecuciones del mismo documento se esperan entre sí, y cada ejecución ve el documento tal como lo dejó la anterior.
* **Límite de ejecuciones.** De forma predeterminada, el mismo Workflow se ejecuta como máximo 50 veces en un documento. A partir de ese momento, DocBits deja de iniciarlo para ese documento.

Estos límites detienen la repetición tarde o temprano, pero para entonces ya pueden existir muchas tareas o exportaciones. Lo que lo evita es una condición sobre el estado. Si un duplicado sería un problema real, compruébelo también antes de actuar, por ejemplo si ya existe una tarea abierta para el documento.

## Relacionado

* [Change Status to](../cards-overview/then/status/change-status-to.md): la tarjeta, sus estados y versiones
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md): comprobar el estado del documento en una condición
* [¿Cuándo se ejecuta mi Workflow?](workflow-execution-model.md)
* [Descripción general de la ruta de aprendizaje](./)

---
description: 'P1: Seguir la tabla de decisión hasta la asignación'
---

# P1: Seguir la tabla de decisión hasta la asignación

Una tabla de decisión decide **quién gestiona un documento** en un proceso. Compara los campos del documento con sus reglas y devuelve usuarios, grupos o ambos. Las tarjetas del proceso usan después esos resultados para asignar el documento o crear tareas.

Funciona en **dos pasos**:

1. Una **tarjeta AND** ejecuta la tabla de decisión y guarda sus resultados.
2. Las **tarjetas THEN** leen los resultados guardados y asignan el documento o crean tareas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4" %}

**Vídeo:** Tablas de decisión en las tarjetas de asignación · 1:59 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Tablas de decisión en dos pasos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=0.25)

Las tablas de decisión deciden quién se ocupa de un documento. En un proceso funcionan en dos pasos. Una tarjeta And ejecuta la tabla de decisión y guarda lo que devuelve. Las tarjetas Then usan esos resultados para asignar el documento o crear tareas.

**Success, failed condition or error** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=16.15)

La tarjeta And tiene éxito cuando la tabla devuelve al menos una coincidencia para el documento. Sin coincidencia termina como Failed condition y sigue la ruta naranja de Failed condition. Sin tabla seleccionada, o cuando la tabla no puede ejecutarse, termina como Error.

**Ejecutar la tabla y guardar sus resultados** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=31.25)

Añada la tarjeta And Decision table has returns y elija la tabla de decisión. Después configúrela para que guarde los datos devueltos. Sin eso, las tarjetas posteriores no tienen con qué trabajar.

**El primer usuario recibe el documento y todos una tarea** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=46.283)

En la ruta de Success, la tarjeta Then Assign the document based on the first user return entrega el documento al primer usuario que devuelve la tabla. Cada usuario devuelto, incluido el primero, recibe una tarea o una notificación. Asigne a la tarea un título, una descripción y una prioridad, y elija si también se envía un correo electrónico. Los grupos de los resultados se ignoran.

**Sin campos: todo desde la tabla** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=76.483)

En cambio, la tarjeta Assign the document sequentially to User or Group based on decision table no tiene ningún campo. Toma usuarios y grupos de la tabla, cada uno con la prioridad que devuelve la tabla, o una prioridad predeterminada. Al final de la ejecución, la entrada con el número de prioridad más bajo recibe el documento, salvo que otra tarjeta ya lo haya asignado directamente.

**Qué tarjeta para cada caso** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=98.916)

En resumen: para entregar el documento a una persona e informar a todos los demás, use la tarjeta del primer usuario. Para que la tabla lo decida todo, incluidas las prioridades, use la tarjeta secuencial sin campos. Para crear solo tareas, use la tarjeta de tareas para resultados de tablas de decisión.

</details>

---

## Ejemplo utilizado en esta página

Las facturas se dirigen por centro de coste e importe:

| Rule | Cost center | Total amount | Returns           |
| ---- | ----------- | ------------ | ----------------- |
| 1    | 4711        | hasta 1,000.00 | Reviewer A (usuario) |
| 2    | 4711        | más de 1,000.00 | Reviewer B (usuario) |

Asegúrese de que las reglas **no se solapen**, para que cada documento coincida exactamente con una regla. Use usuarios que existan en su organización.

---

## Paso 1: Ejecutar la tabla de decisión (tarjeta AND)

Añada la tarjeta AND **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| Setting        | What to choose                                           |
| -------------- | -------------------------------------------------------- |
| Decision table | La tabla que quiere ejecutar, p. ej. *Approval by cost center* |
| Returned data  | **Store**                                                |

> ⚠️ **Importante:** si elige *Do not store*, las tarjetas THEN posteriores no tienen con qué trabajar y no asignarán a nadie.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Workflow builder: una condición When sobre el Document type Invoice conduce a la tarjeta Logic Decision table, con Returned data definido en Store." width="800"><figcaption><p>La tarjeta AND ejecuta la tabla y guarda sus resultados</p></figcaption></figure>

### Las tres rutas de resultado

| Ruta                          | Cuándo ocurre                                        | Qué conectar                              |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Success**                   | La tabla devuelve al menos una coincidencia para el documento | Su tarjeta de asignación o de tarea (Paso 2) |
| **Failed condition** (naranja) | Ninguna regla coincide con el documento              | Una alternativa, p. ej. asignar a un grupo predeterminado |
| **Error** (rojo)              | No hay ninguna tabla de decisión seleccionada o la tabla no puede ejecutarse | Una alternativa y una notificación a un administrador |

> ℹ️ Conecte siempre las rutas **Failed condition** y **Error**. De lo contrario, el documento queda sin asignar y nadie recibe una notificación.

---

## Paso 2: Elegir qué ocurre con los resultados (tarjeta THEN)

Conecte una de estas tarjetas a la ruta **Success**:

| Su objetivo                                                 | Tarjeta                                                                                             | Qué hace                                                                                                                                                                                                                                                  |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Una persona es responsable del documento y todos los demás quedan informados** | *Assign the document based on the first user return of the decision table and create a task for all* | Asigna el documento al **primer** usuario devuelto. **Cada** usuario devuelto recibe una tarea o una notificación, incluido el primero. Los grupos de los resultados se ignoran.                                                                          |
| **La tabla lo decide todo, incluida la prioridad**           | *Assign the document sequentially to User / Group based on decision table*                          | No tiene campos. Toma usuarios y grupos de la tabla, cada uno con la prioridad que devuelve la tabla o una predeterminada. Al final de la ejecución, la entrada con el **número de prioridad más bajo** recibe el documento, salvo que otra tarjeta ya lo haya asignado directamente. |
| **Solo crear tareas, sin asignación**                        | *Assign task with title … to user/group return of decision table*                                   | Crea una tarea o una notificación para cada usuario o grupo devuelto. El documento no se asigna.                                                                                                                                                            |
| **Asignar a un usuario o a un grupo**                        | *Assign document to user/group based on decision table*                                             | Asigna el documento al usuario o grupo devuelto. Si coinciden varias reglas, gana la **última** coincidencia.                                                                                                                                              |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Workflow builder con la tarjeta Decision table conectada en su ruta Success a la tarjeta Assignee Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>La tarjeta del primer usuario en la ruta Success</p></figcaption></figure>

### Ajustes de la tarea

| Ajuste              | Significado                                      |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Una tarea requiere acción; una notificación solo informa |
| Title / Description | Se muestra al usuario en su lista de tareas     |
| Priority            | Low / Medium / High                              |
| Notify via email    | También notifica al usuario por correo electrónico |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Workflow builder: la tarjeta del primer usuario cumplimentada con el título Check invoice, la descripción Check the invoice and approve it, la prioridad High y la notificación por correo activada, además de una segunda tarjeta Assignee Assign the document sequentially to User / Group based on decision table sin campos." width="800"><figcaption><p>La tarjeta del primer usuario cumplimentada, además de la tarjeta secuencial sin campos</p></figcaption></figure>

### Otras tarjetas de tabla de decisión

| Tarjeta                                                                                               | Uso                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Como la tarjeta secuencial anterior, pero usted mismo define la prioridad en la tarjeta |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Asignación secuencial más una tarea en una sola tarjeta                      |
| *Assign the first returned user of the decision table to the supplier*                                | Procesos de proveedores: define el usuario responsable del proveedor         |

---

## Cuando coinciden varias reglas

Qué persona recibe el documento depende de la tarjeta:

| Tarjeta                        | Quién recibe el documento                    |
| ------------------------------ | -------------------------------------------- |
| First user return + tasks      | El **primer** usuario devuelto               |
| Assign based on decision table | El **último** usuario o grupo devuelto       |
| Sequential (user and/or group) | La entrada con el **número de prioridad más bajo** |

> ⚠️ Varias coincidencias **no** significan que todos esos usuarios deban aprobar. No confíe en el orden de las filas de la tabla. Si el orden importa, defina prioridades en la tabla y use la tarjeta secuencial.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Tres tarjetas Then comparadas: asignar al primer usuario y crear tareas, asignar de forma secuencial sin campos y crear tareas a partir de los resultados, cada una con una descripción de una línea." width="800"><figcaption><p>Qué tarjeta Then para cada caso</p></figcaption></figure>

---

## Pruebe su configuración

Pruebe solo con usuarios y documentos de prueba. La tarjeta AND ejecuta realmente la tabla de decisión, incluso en modo de prueba.

| #   | Prueba                                 | Resultado esperado                                  |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Centro de coste 4711, importe 1,000.00 | Reviewer A                                          |
| 2   | Centro de coste 4711, importe 1,000.01 | Reviewer B                                          |
| 3   | Centro de coste 9999 (ninguna regla coincide) | Ruta naranja → alternativa                          |
| 4   | Coinciden ambas reglas (importes solapados) | Depende de la tarjeta (véase "Cuando coinciden varias reglas") |
| 5   | Returned data definido en *Do not store* | No se asigna nada                                   |
| 6   | El usuario devuelto se eliminó          | Error → alternativa                                 |

Compruebe el resultado en el propio documento (responsable y tareas) y en el registro del proceso.

[Seguir aprendiendo](./) · [Kit de formación](workflow-training-kit.md)

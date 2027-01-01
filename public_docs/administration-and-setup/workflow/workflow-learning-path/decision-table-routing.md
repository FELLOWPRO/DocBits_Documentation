---
description: 'P1: Seguir la tabla de decisión hasta la asignación'
---

# P1: Seguir la tabla de decisión hasta la asignación

¿Quién debe revisar una factura de 1000,01 si el centro de coste es 4711? Una tabla de decisión compara los campos del documento con las reglas y devuelve usuarios, grupos y prioridades. El flujo de trabajo utiliza esos resultados para asignar el documento o crear tareas.

El proceso consta de dos pasos.

1. La tarjeta **Y** (AND) ejecuta la tabla y guarda los resultados.
2. Las tarjetas **ENTONCES** (THEN) utilizan esos resultados para asignar el documento o crear tareas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4" %}

**Vídeo:** Tablas de decisión en las tarjetas de asignación · 1:49 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Tablas de decisión en dos pasos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=0.25)

Las tablas de decisión deciden quién se ocupa de un documento. En un flujo trabajan en dos pasos. Una tarjeta Y ejecuta la tabla de decisión y guarda lo que devuelve. Las tarjetas ENTONCES usan esos resultados para asignar el documento o crear tareas.

**Éxito, condición fallida o error** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=15.183)

La tarjeta Y tiene éxito cuando la tabla devuelve al menos una coincidencia para el documento. Sin coincidencia termina como condición fallida y sigue el camino naranja. Sin tabla elegida o si la tabla no puede ejecutarse, termina como error.

**Ejecutar la tabla y guardar los resultados** · [0:29](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=29.883)

Añada la tarjeta Y que comprueba si la tabla de decisión devuelve resultados y elija la tabla. Luego configúrela para que guarde los datos devueltos. Sin eso, las tarjetas siguientes no tienen con qué trabajar.

**El primer usuario recibe el documento** · [0:44](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=44.916)

En el camino del éxito, la tarjeta ENTONCES que asigna según el primer usuario devuelto da el documento al primer usuario de la tabla. Cada usuario devuelto, también el primero, recibe una tarea o una notificación. Dé a la tarea un título, una descripción y una prioridad, y elija si también se envía un correo. Los grupos devueltos se ignoran.

**Sin campos: todo de la tabla** · [1:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=70.483)

En cambio, la tarjeta que asigna el documento de forma secuencial a un usuario o grupo según la tabla de decisión no tiene ningún campo. Toma usuarios y grupos de la tabla, cada uno con la prioridad que devuelve la tabla o una por defecto. Al final de la ejecución, la entrada con el número de prioridad más bajo recibe el documento, salvo que otra tarjeta ya lo haya asignado directamente.

**Qué tarjeta para cada caso** · [1:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/es.mp4#t=90.783)

En resumen, para dar el documento a una persona e informar a todos los demás, use la tarjeta del primer usuario. Para que la tabla lo decida todo, también las prioridades, use la tarjeta secuencial sin campos. Para crear solo tareas, use la tarjeta de tareas para resultados de tablas de decisión.

</details>

---

## Ejemplo utilizado en esta página

Estas dos reglas determinan quién revisa las facturas del centro de coste 4711.

| Regla | Centro de coste | Importe total | Usuario devuelto |
| ---- | ----------- | ------------ | ----------------- |
| 1 | 4711 | hasta 1000,00 inclusive | Revisor A |
| 2 | 4711 | más de 1000,00 | Revisor B |

La factura de 1000,01 se asignará al **revisor B** si utiliza la tarjeta que asigna el documento al primer usuario. Compruebe que las reglas **no se solapen** y que ambos usuarios existan en su organización.

---

## Paso 1: Ejecutar la tabla de decisión (tarjeta AND)

En el constructor de flujos, añada la tarjeta **Y** que comprueba si la tabla de decisión devuelve resultados para el documento o la organización del proveedor.

| Ajuste | Selección |
| -------------- | -------------------------------------------------------- |
| Tabla de decisión | Elija la tabla que contiene las reglas. En el vídeo se llama *Approval by cost center*. |
| Almacenar datos | Seleccione **Almacenar** para que las tarjetas siguientes puedan leer los resultados. |

> Si elige **No almacenar**, las tarjetas ENTONCES que dependen de estos resultados no podrán asignar el documento.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-es.png" alt="La lista Almacenar datos de la tarjeta Y ofrece Almacenar y No almacenar." width="426"><figcaption><p>Seleccione Almacenar para utilizar los resultados en el siguiente paso.</p></figcaption></figure>

### Las tres rutas de resultado

| Ruta                          | Cuándo ocurre                                        | Qué conectar                              |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Éxito** | Al menos una regla coincide. | Conecte la tarjeta de asignación o de tarea del paso 2. |
| **Condición fallida** (naranja) | Ninguna regla coincide. | Asigne el documento a un grupo predeterminado. |
| **Error** (rojo) | No se ha seleccionado una tabla o no se ha podido ejecutar. | Defina una alternativa y avise al administrador. |

> Conecte también las rutas **Condición fallida** y **Error** para que el documento tenga responsable cuando la tabla no devuelva ningún resultado.

---

## Paso 2: Elegir qué ocurre con los resultados (tarjeta THEN)

Conecte la salida **Éxito** de la tarjeta Y con la tarjeta **ENTONCES** que corresponda a su objetivo.

| Su objetivo                                                 | Tarjeta                                                                                             | Qué hace                                                                                                                                                                                                                                                  |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Una persona revisa el documento y todas reciben un aviso** | Asignación al primer usuario y creación de tareas | El primer usuario recibe el documento. Cada usuario, incluido el primero, recibe una tarea o una notificación. La tarjeta ignora los grupos. |
| **La tabla determina el orden y la prioridad** | Asignación secuencial a usuarios o grupos | Esta tarjeta no tiene campos. Utiliza la prioridad de cada resultado o una predeterminada. Recibe el documento quien tenga el número de prioridad más bajo, salvo que otra tarjeta ya lo haya asignado directamente. |
| **Solo se necesitan tareas** | Creación de tareas a partir de los resultados | Cada usuario o grupo recibe una tarea o notificación. El documento queda sin asignar. |
| **Un usuario o grupo recibe el documento** | Asignación según la tabla de decisión | Si coinciden varias reglas, la tarjeta utiliza el último resultado. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-es.png" alt="La salida de la tabla de decisión conecta con la tarjeta ENTONCES del primer usuario." width="670"><figcaption><p>Conecte la salida de éxito con la tarjeta que asigna el documento y crea las tareas.</p></figcaption></figure>

### Ajustes de la tarea

| Ajuste              | Significado                                      |
| ------------------- | ------------------------------------------------ |
| Tarea o notificación | Una tarea requiere una acción. Una notificación solo informa. |
| Título y descripción | Indique qué debe hacer el usuario. Ambos textos aparecen en su lista de tareas. |
| Prioridad | Elija una prioridad baja, media o alta. |
| Enviar correo electrónico | Seleccione **Verdadero** para enviar también un aviso por correo. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-es.png" alt="Arriba se ven los ajustes de la tarea con prioridad alta y aviso por correo. Debajo aparece la tarjeta secuencial sin campos." width="360"><figcaption><p>La tarjeta superior permite configurar la tarea. La inferior toma los valores de la tabla.</p></figcaption></figure>

### Otras tarjetas de tabla de decisión

| Tarjeta                                                                                               | Uso                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Asignación secuencial con prioridad | Indique la prioridad en la propia tarjeta. |
| Asignación y creación de una tarea con prioridad | Combine la asignación secuencial y la creación de una tarea en una sola tarjeta. |
| Asignación del primer usuario al proveedor | Designe al primer usuario que devuelve la tabla como responsable del proveedor. |

---

## Cuando coinciden varias reglas

Qué persona recibe el documento depende de la tarjeta:

| Tarjeta                        | Quién recibe el documento                    |
| ------------------------------ | -------------------------------------------- |
| Asignación al primer usuario y creación de tareas | El **primer** usuario devuelto |
| Asignación según la tabla de decisión | El **último** usuario o grupo devuelto |
| Asignación secuencial | El usuario o grupo con el **número de prioridad más bajo** |

> ⚠️ Varias coincidencias **no** significan que todos esos usuarios deban aprobar. No confíe en el orden de las filas de la tabla. Si el orden importa, defina prioridades en la tabla y use la tarjeta secuencial.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-es.png" alt="La primera opción asigna el documento y crea tareas. La segunda utiliza las prioridades y la tercera solo crea tareas." width="800"><figcaption><p>Elija la tarjeta según quién deba recibir el documento y quién necesite una tarea.</p></figcaption></figure>

---

## Pruebe su configuración

Utilice documentos y usuarios de prueba. La tarjeta Y ejecuta la tabla de decisión incluso en el modo de prueba.

| #   | Prueba                                 | Resultado esperado                                  |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Centro de coste 4711, importe 1000,00 | Revisor A |
| 2 | Centro de coste 4711, importe 1000,01 | Revisor B |
| 3   | Centro de coste 9999 (ninguna regla coincide) | Ruta naranja → alternativa                          |
| 4   | Coinciden ambas reglas (importes solapados) | Depende de la tarjeta (véase "Cuando coinciden varias reglas") |
| 5 | Seleccione **No almacenar** en la tarjeta Y | La tarjeta siguiente no recibe los resultados y no asigna el documento. |
| 6   | El usuario devuelto se eliminó          | Error → alternativa                                 |

Compruebe el resultado en el propio documento (responsable y tareas) y en el registro del proceso.

[Seguir aprendiendo](./) · [Kit de formación](workflow-training-kit.md)

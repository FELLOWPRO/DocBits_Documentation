# Barra de herramientas y lienzo

## Vídeo: Constructor y lienzo

Conoce a Javier y sigue su explicación en la interfaz real de DocBits en español. Revisa el panel de workflows, la lista y la licencia antes de abrir un borrador sin guardar en el diseñador. Paso a paso, nombra el workflow, configura la comprobación del importe y dos acciones, organiza las tarjetas y conecta ambas rutas. Después muestra cómo preparar pruebas con un documento o datos personalizados. La cuenta de demostración no tiene una suscripción de Advanced Workflow y bloquea la validación; el borrador permanece sin guardar e inactivo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.vtt) · [Transcripción (texto)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.txt) · 3:04

| En este vídeo | Inicio |
| --- | --- |
| Conozca al administrador | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=0) |
| Comprobar el acceso | [0:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=4) |
| Nombrar el workflow | [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=25) |
| Configurar el importe | [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=37) |
| Añadir la acción Approval | [0:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=59) |
| Añadir la acción Standard | [1:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=78) |
| Organizar las tarjetas | [1:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=97) |
| Conectar las rutas | [1:52](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=112) |
| Preparar las pruebas | [2:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=135) |
| Validar, guardar y activar | [2:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/es.mp4#t=158) |

<details>
<summary>Transcripción</summary>

**Conozca al administrador**

Administro DocBits. Creamos un control de facturas.

**Comprobar el acceso**

Empiezo en el panel de workflows y abro la lista. Después compruebo la licencia. Workflow y Advanced Workflow necesitan acceso activo. Con ambos accesos habilitados, Nuevo workflow ofrece Advanced Workflow. Esta cuenta de documentación no tiene una licencia de workflow activa. Por eso continúo con una vista previa sin guardar en el diseñador.

**Nombrar el workflow**

Estoy en el diseñador real de DocBits. Primero doy un nombre claro al borrador. Comprobaremos el importe de una factura y usaremos dos acciones sencillas para mostrar las rutas posibles. Esta demostración queda sin guardar.

**Configurar el importe**

Abro el menú para añadir y elijo una tarjeta de condición. En Campo del documento selecciono la condición Docfield. Introduzco el campo total_amount. Después elijo la comparación mayor que. E introduzco mil. Utilice la clave de campo de su propio documento. Exactamente mil no cumple esta comparación.

**Añadir la acción Approval**

Ahora añado una tarjeta de acción de la categoría Campo del documento. La acción establece un campo del documento. Uso la clave de demostración approval_route. E introduzco el valor Approval. Esto identifica la ruta. Un proceso de aprobación real necesita sus propias acciones de negocio.

**Añadir la acción Standard**

Añado una segunda tarjeta con la misma acción. La acción establece un campo del documento. Uso la clave de demostración approval_route. Esta vez, el campo de demostración recibe el valor Standard. Las dos tarjetas están configuradas. Todavía necesitan conexiones para determinar qué acción se ejecuta.

**Organizar las tarjetas**

Arrastro las tarjetas hasta conseguir una disposición legible. Las dos acciones van a la derecha. La condición queda en el centro y Start a la izquierda. Mover una tarjeta cambia su posición. No crea una conexión.

**Conectar las rutas**

Arrastro desde la salida de Start hasta la entrada de la condición. La ruta de éxito lleva a Approval mediante una conexión azul. La ruta naranja de condición no cumplida lleva a Standard. La salida roja de error es una salida distinta para errores de evaluación. Aquí queda sin conectar. En un workflow de producción, decida cómo gestionar esos errores.

**Preparar las pruebas**

El botón de prueba de la barra abre la selección de un documento de prueba. Puedo elegir un documento de demostración o preparar datos personalizados completos. Pruebe importes superiores, inferiores e iguales a mil. Compruebe también un importe ausente. Esta cuenta no tiene licencia Advanced Workflow. Muestro la preparación de la prueba, no un resultado ejecutado.

**Validar, guardar y activar**

La validación comprueba conexiones y ajustes de las tarjetas. En esta cuenta, la falta de licencia bloquea la validación. Con una cuenta habilitada, guardaría explícitamente en el servidor. Después comprobaría la activación por separado. El interruptor está deshabilitado antes del primer guardado. El indicador de borrador automático se refiere a una copia local del navegador. No significa que el workflow esté guardado ni activado.

</details>

[Ver los cinco capítulos](videos.md)

La barra de herramientas del Advanced Workflow se extiende a lo largo de la parte inferior del lienzo y te ofrece todo lo que necesitas para construir, navegar y gestionar el flujo.

## Controles de la barra de herramientas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4" %}

**Vídeo:** Diseñador de Advanced Workflow: tarjetas y caminos · 2:08 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.vtt)

<details>

<summary>Transcripción</summary>

**Empezar un flujo nuevo** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=0.25)

Abra el Panel de flujo de trabajo y seleccione Nuevo flujo de trabajo.

**Elegir Flujo de trabajo avanzado** · [0:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=5.016)

Elija Flujo de trabajo avanzado. El diseñador se abre con un nodo de inicio, donde empieza cada flujo.

**Cuando, Y y Entonces** · [0:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=11.85)

Añada tarjetas con el menú Agregar o con un clic derecho en el lienzo. Las tres categorías de tarjetas son Cuando, Y y Entonces.

**Cuando: la condición de activación** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=23.916)

La tarjeta Cuando es la condición de activación. Decide cuándo empieza el flujo, por ejemplo para un tipo de documento concreto.

**Y: una condición más** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=37.35)

Las tarjetas Y añaden más condiciones. Comprueban el documento, por ejemplo su estado. El resultado es éxito o una condición fallida.

**Entonces: la tarjeta de acción** · [0:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=50.716)

Las tarjetas Entonces son las tarjetas de acción. Cambian el documento, por ejemplo rellenan un campo o aprueban el documento.

**Arrastrar para conectar** · [0:57](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=57.95)

Para conectar dos tarjetas, arrastre desde un punto a la derecha de una tarjeta hasta la entrada a la izquierda de la siguiente.

**Azul: éxito** · [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=65.516)

El azul es el camino del éxito. Todas las tarjetas lo tienen. El flujo lo toma cuando la tarjeta termina.

**Naranja: condición fallida** · [1:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=72.683)

El naranja es el camino de la condición fallida. Solo lo tienen las tarjetas Y. El flujo lo toma cuando la condición no se cumple.

**Rojo: error** · [1:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=81.45)

El rojo es el camino de error. Lo tienen las tarjetas Y y Entonces. El flujo lo toma cuando una tarjeta falla con un error.

**Si-si no con captura de errores** · [1:29](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=89.616)

Juntos, estos caminos forman un si-si no con captura de errores. El éxito ejecuta una acción, una condición fallida otra, y un error una alternativa, por ejemplo una tarea para una persona.

**Un camino por estado** · [1:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=101.416)

Para varios casos, enlace tarjetas de Estado del documento por sus caminos de condición fallida. Cada tarjeta comprueba un estado, así cada estado tiene su propio camino.

**El camino hacia una tarjeta y desde ella** · [1:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v2/es.mp4#t=111.85)

Haga clic en una tarjeta para resaltar su camino de ejecución: las tarjetas por las que pasa un documento para llegar a ella y las que pueden seguirla. Todo lo demás se atenúa. Aquí, a la tarea solo se llega desde la tarjeta Cuando, por el camino de error rojo de la tarjeta de estado.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4" %}

**Vídeo:** Descripciones y notas del Workflow · 1:00 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Explique su flujo** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=0.25)

Un flujo con varias ramas es más fácil de mantener cuando se explica solo. El diseñador tiene dos herramientas para ello: una descripción de todo el flujo y notas en el lienzo.

**Describir todo el flujo** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=10.45)

Seleccione Editar descripción en la barra de herramientas y diga en una o dos frases para qué sirve el flujo. La descripción se guarda al guardar el flujo.

**Añadir una nota** · [0:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=19.15)

Para explicar un solo paso, haga clic derecho en el lienzo, abra el menú de añadir y elija Nota. La nota aparece donde hizo clic.

**Doble clic para escribir** · [0:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=28.316)

Haga doble clic en la nota para escribir en ella, hasta quinientos caracteres. Haga clic al lado cuando termine.

**Mover y cambiar el tamaño** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=34.683)

Arrastre la nota junto a las tarjetas que explica y tire de su esquina inferior derecha para agrandarla.

**Dar color a las notas** · [0:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=41.55)

Haga clic derecho en una nota para cambiar su color. Los colores ayudan a agrupar notas, por ejemplo azul para explicaciones y rojo para preguntas abiertas.

**Las notas nunca se ejecutan** · [0:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/es.mp4#t=51.683)

Las notas son solo para las personas. No están conectadas a ninguna tarjeta y nunca se ejecutan, así que no cambian lo que hace el flujo.

</details>

- Pulsa **+ Agregar** para abrir el menú de [nodos](nodes.md).
- Usa las flechas para deshacer o rehacer cambios y los controles de zoom para acercar o alejar el lienzo.
- Escribe un nombre en **Nombre de flujo de trabajo**. Si quieres, añade una descripción.
- Abre el panel de [variables](variables.md) para definir los valores que usará el flujo.
- Abre la ayuda para consultar los atajos. Consulta [Validación y pruebas](validation-and-testing.md) para comprobar el flujo con un documento.
- Activa el ajuste a la cuadrícula para alinear los nodos. El minimapa te ayuda a orientarte en flujos grandes.
- Guarda el flujo y consulta el indicador de guardado automático para saber cuándo se guardó por última vez.

## Atajos de teclado

¿Has borrado un nodo por error? Recupéralo con **⌘ + Z** en Mac o **Ctrl + Z** en Windows y Linux. Si estás editando texto, haz clic primero en un espacio vacío del lienzo para aplicar el atajo al flujo.

En el vídeo verás cómo copiar, mover y recuperar nodos. Al final comprobarás la estructura del flujo y abrirás el selector de documentos de prueba.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/workflow-shortcuts/2268b8d9619e/es.mp4" %}

[Ver en la videoteca · 1:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/4296e67247c259d7/index.html?v=short-workflow-shortcuts) · [Subtítulos en español (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/workflow-shortcuts/2268b8d9619e/es.vtt)

Pulsa **?** para abrir **Métodos abreviados de teclado y ayuda**. Pulsa **Esc** para volver al lienzo.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-help-es-20261231.png" alt="Atajos del editor de flujos de trabajo en Mac." width="560"><figcaption><p>El símbolo ⌘ representa la tecla Comando en Mac. En Windows y Linux usa Ctrl.</p></figcaption></figure>

| Acción | Mac | Windows y Linux |
|---|---|---|
| Deshacer | ⌘ + Z | Ctrl + Z |
| Rehacer | ⌘ + Mayús + Z | Ctrl + Mayús + Z |
| Copiar la selección | ⌘ + C | Ctrl + C |
| Pegar | ⌘ + V | Ctrl + V |
| Duplicar la selección | ⌘ + D | Ctrl + D |
| Seleccionar todos los nodos | ⌘ + A | Ctrl + A |
| Añadir o quitar un nodo de la selección | ⌘ + clic izquierdo | Ctrl + clic izquierdo |
| Seleccionar un área | Mayús + arrastrar | Mayús + arrastrar |
| Eliminar la selección | Retroceso o Supr | Supr |
| Validar el flujo | ⌘ + Mayús + V | Ctrl + Mayús + V |
| Abrir el diálogo de prueba | ⌘ + Mayús + T | Ctrl + Mayús + T |
| Guardar el flujo | ⌘ + S | Ctrl + S |

Haz clic con el botón derecho en un espacio vacío del lienzo para añadir un nodo. Un clic con el botón izquierdo en ese espacio cancela la selección.

**¿Qué confirma la validación?** En el ejemplo, el primer nodo comprueba si el documento es una factura y el segundo lo aprueba. El mensaje verde confirma que la estructura del flujo es válida.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-validate-es-20261231.png" alt="Confirmación en verde «El flujo de trabajo es válido»." width="356"><figcaption><p>Para comprobar el resultado, abre el diálogo Seleccionar documento de prueba y elige un documento.</p></figcaption></figure>

Si aparece **Se requiere el nombre del flujo de trabajo**, escribe al menos tres caracteres en **Nombre de flujo de trabajo** y vuelve a guardar.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-save-es-20261231.png" alt="Aviso sobre la longitud mínima de tres caracteres para el nombre del flujo." width="356"><figcaption><p>El borrador del vídeo quedó sin guardar porque faltaba el nombre.</p></figcaption></figure>

## Próximos pasos

- Construye el flujo con [Nodos](nodes.md) y [Variables](variables.md).

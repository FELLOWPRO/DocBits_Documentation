---
description: "Vea cinco capítulos narrados sobre Advanced Workflows y Workflow Logs en español, con archivos de subtítulos y transcripciones."
---

# Vídeos de Advanced Workflow

Aprenda a crear, probar y diagnosticar un Advanced Workflow. Todos los capítulos tienen narración en español; las duraciones se indican a continuación.

El primer capítulo presenta a Javier y después muestra sus acciones en el diseñador real de DocBits en español. Los dos capítulos siguientes también usan borradores de demostración reales de DocBits. La vista previa de búsqueda de ejecuciones muestra el procesamiento real de documentos y los controles de registro con resultados vacíos. El capítulo de diagnóstico sigue usando diagramas didácticos etiquetados. Para ver la descripción completa de los controles, consulte la [guía de Advanced Workflows](README.md), [Barra de herramientas y lienzo](toolbar-and-canvas.md), [Nodos](nodes.md), [Variables](variables.md) y [Validación y pruebas](validation-and-testing.md).

Los archivos de subtítulos están disponibles en formato WebVTT debajo de cada vídeo. Abra la transcripción desplegable para leer la explicación sin reproducir el vídeo.

| Capítulo | Duración |
| --- | --- |
| [1. Constructor y lienzo](#builder-and-canvas) | 3:04 |
| [2. Nodos y rutas](#nodes-and-routes) | 2:00 |
| [3. Variables, pruebas y activación](#variables-tests-and-activation) | 1:57 |
| [4. Encontrar la ejecución relevante](#find-the-relevant-execution) | 1:49 |
| [5. Seguir nodos y diagnosticar](#trace-nodes-and-diagnose) | 1:51 |

## Constructor y lienzo {#builder-and-canvas}

Conoce a Javier y sigue su explicación directamente en la interfaz real de DocBits en español. Sigue Workflow Dashboard, Workflow List y License antes de que abra una vista previa sin guardar en el diseñador. Observa cómo nombra un borrador, configura la comprobación del importe de una factura y dos acciones, organiza las tarjetas, conecta ambas rutas e inspecciona las opciones de prueba de documento y Custom Data. La cuenta de demostración bloquea la validación porque no tiene suscripción de Advanced Workflow; el workflow permanece sin guardar e inactivo.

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

Aquí me encargo de DocBits. Le mostraré cómo construyo una comprobación de factura y conecto sus dos rutas.

**Comprobar el acceso**

Empiezo en Workflow Dashboard y abro Workflow List. Después compruebo License. Workflow y Advanced Workflow necesitan acceso activo. Con ambos habilitados, New Workflow ofrece Advanced Workflow. Esta cuenta de documentación no tiene una suscripción de workflow activa, así que este vídeo continúa con una vista previa sin guardar en el diseñador.

**Nombrar el workflow**

Estoy trabajando en el diseñador real de DocBits. Primero doy a este borrador un nombre claro. Comprobaremos el importe de una factura y después usaremos dos acciones sencillas para mostrar las rutas posibles. Esta demostración permanece sin guardar.

**Configurar el importe**

Abro Add y elijo And. En Document Field selecciono la condición Docfield. Establezco el campo en total amount. Después elijo Greater Than. E introduzco mil. Utilice la clave de campo de su propio documento. Exactamente mil no supera esta comparación.

**Añadir la acción Approval**

Ahora añado una tarjeta Then de Document Field. La acción establece un campo del documento. Uso la clave de demostración approval route e introduzco Approval. Esto etiqueta la ruta. Un proceso de aprobación real necesita sus propias acciones de negocio.

**Añadir la acción Standard**

Añado una segunda tarjeta Then con la misma acción. La acción establece un campo del documento. Uso la clave de demostración approval route. Esta vez, el campo de demostración recibe el valor Standard. Ambas tarjetas están configuradas. Todavía necesitan conexiones para definir qué acción se ejecuta.

**Organizar las tarjetas**

Arrastro las tarjetas hasta conseguir una disposición legible. Las dos acciones van a la derecha. La condición queda en el centro y Start a la izquierda. Mover una tarjeta cambia su posición. No crea una conexión.

**Conectar las rutas**

Arrastro desde la salida de Start hasta la entrada de la condición. La ruta Success va a Approval con una conexión azul. La ruta naranja Failed Condition va a Standard. La salida roja Error es una salida independiente para fallos de evaluación. Aquí permanece sin conectar. En un workflow de producción, decida cómo gestionará esos fallos.

**Preparar las pruebas**

El botón Test de la barra de herramientas abre Select Test Document. Puedo seleccionar un documento de demostración o preparar Custom Data completo. Pruebe importes superiores, inferiores y exactamente en mil. Compruebe también un importe ausente. Esta cuenta no tiene suscripción de Advanced Workflow. Muestro la preparación de la prueba, no un resultado ejecutado.

**Validar, guardar y activar**

Localizo Validate para comprobar conexiones y ajustes de las tarjetas. Esta cuenta bloquea la validación porque la suscripción no está disponible. En una cuenta habilitada, guardaría explícitamente en el servidor. Después comprobaría la activación por separado. El interruptor está deshabilitado antes del primer guardado. El indicador de borrador automático se refiere a una copia local del navegador. No significa que este workflow esté guardado ni habilitado.

</details>

## Nodos y rutas {#nodes-and-routes}

Siga un borrador de demostración conectado en el diseñador real de DocBits. Vea las rutas de éxito, condición falsa y error, y después conecte dos nodos de origen a Wait ALL, Wait ANY y OR. Las acciones del ejemplo escriben valores de demostración para identificar las rutas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/es.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/es.vtt) · 2:00

<details>
<summary>Transcripción (español)</summary>

Start es la entrada manual. When define un activador de evento. Ninguno acepta conexiones entrantes. And comprueba una condición. Then realiza una acción. Ambos constructores comparten el catálogo de tarjetas. Las notas explican el diseño sin ejecutarlo.

Arrastre una salida a la siguiente entrada. En el diseñador, azul significa éxito, naranja condición falsa y rojo error. And tiene tres resultados. Then tiene éxito y error. Las vistas de ejecución muestran el éxito en verde.

Compruebe si una factura supera un umbral. Conecte azul con la aprobación, naranja con el procesamiento normal y rojo con la gestión de errores. Una condición falsa puede continuar por su ruta conectada. No detiene todas las ramas.

Wait ALL une ramas. Todos los orígenes deben haber tomado una ruta conectada a la unión. Conecte ambas comprobaciones requeridas y la siguiente acción. Una ruta no seleccionada no puede aportar un resultado requerido.

Wait ANY y OR unen ramas cuando al menos un origen tomó una ruta conectada. OR requiere dos nodos de origen distintos. Estas uniones no crean opciones exclusivas ni cancelan otras acciones. Pruebe el grafo completo.

Mantenga los nodos de procesamiento accesibles desde una entrada. Evite ciclos y conexiones entrantes a los nodos de entrada. Incluya una acción Then. Valide las rutas modificadas. Los nodos Delay importados necesitan una duración positiva. El menú Add actual no ofrece Delay.

</details>

## Variables, pruebas y activación {#variables-tests-and-activation}

Siga el workflow de facturas conectado en el diseñador real de DocBits. Abra Variables, compare los tipos y el formulario de referencia de documento, localice Validate, prepare pruebas con documento o Custom Data e identifique Save y la activación. Las escenas de prueba muestran la configuración de datos de ejemplo; no muestran un resultado ejecutado.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/es.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/es.vtt) · 1:57

<details>
<summary>Transcripción (español)</summary>

Abra Variables con el icono de llaves. Elija Text, Number, Yes o No, o Document. La búsqueda encuentra nombres de variables. Una variable Document almacena una referencia establecida por una acción específica del workflow. Este formulario no acepta valores de documento.

Elija un nombre único, un tipo y un valor inicial. Crear, editar y eliminar variables se conserva inmediatamente para la organización. Otros workflows pueden compartir estos valores. Guardar o descartar el lienzo no puede deshacer los cambios en las variables.

Seleccione Validate. Revise errores y advertencias encima del lienzo. Haga clic en un mensaje para enfocar su nodo. Compruebe acciones, conexiones de entrada, puntos de conexión, ciclos y uniones. La validación estructural no demuestra que los datos en tiempo de ejecución sean correctos.

El botón de reproducción de la barra de herramientas abre Select Test Document. Elija un documento, Custom Data o Test Without Document para tarjetas independientes. Start ejecuta directamente. Las pruebas usan el lienzo actual, incluidos los cambios sin guardar, y simulan acciones destructivas.

Prepare pruebas separadas por encima, por debajo y exactamente en mil, además de datos ausentes. Después de ejecutar, revise mensajes y duraciones de los nodos: verde indica éxito, naranja falso, rojo error y gris omitido. Vuelva a probar las correcciones; use Test Manager para escenarios repetibles.

El guardado automático conserva un borrador local del navegador aproximadamente cada treinta segundos después de cambios. Guarde explícitamente en el servidor. El interruptor de activación no está disponible antes del primer guardado. Compruebe el estado de habilitación en Workflow List antes de esperar una ejecución automática.

</details>

## Encontrar la ejecución relevante {#find-the-relevant-execution}

{% hint style="info" %}
Vista previa para pruebas: acciones reales de documentos de DocBits, Document Flow, tiempos de los pasos, Workflow Logs vacíos y filtros de estado y fecha. El documento de demostración no tiene ninguna ejecución guardada de Advanced Workflow. Las filas de ejecución, la paginación y el diagnóstico de nodos no se incluyen en esta vista previa.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/es.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/es.vtt) · 1:49

<details>
<summary>Transcripción (español)</summary>

**Empezar por el documento**

En el Dashboard del documento, abra el menú Actions y elija Document flow. El historial real de procesamiento muestra la importación y el OCR. Abra un paso para revisar el tiempo de espera y de procesamiento. Estos pasos de procesamiento son distintos de los nodos de Advanced Workflow.

**Leer los contadores reales**

Aquí están los Workflow Logs del mismo documento. Azul es el total, rojo los errores, amarillo las condiciones fallidas y verde los éxitos. Este documento de demostración no tiene ejecuciones de workflow registradas. Por eso los cuatro contadores muestran cero.

**Revisar las columnas de ejecución**

La tabla tiene columnas para el nombre del workflow, la hora de creación, el tiempo de ejecución y el resultado. Use la marca de tiempo para distinguir ejecuciones repetidas. Esta vista previa no tiene ninguna fila de ejecución que abrir. Una lista vacía por sí sola no demuestra un error de ejecución.

**Abrir los filtros de estado**

El icono de ajuste abre el menú de filtros real. Elija ordenar por nombre o por hora de creación y seleccione orden ascendente o descendente. Status ofrece éxito, condición fallida y error. La interfaz que se muestra aquí es la pantalla real de DocBits.

**Elegir fechas y restablecer filtros**

Use los campos de inicio y fin o el calendario para elegir un periodo. Las fechas usan año, mes y día. Apply solicita los resultados. Clear filters restablece las selecciones. Borre la búsqueda por separado. El calendario muestra los nombres de los meses en español en esta versión.

**Vista previa: falta una ejecución guardada**

Esta vista previa permite comprobar la navegación por el documento, los detalles de procesamiento y los controles de registro. Todavía se necesita una ejecución guardada de Advanced Workflow para mostrar filas reales, paginación, rutas y mensajes de nodos. Esos resultados no se simulan en este vídeo.

</details>

## Seguir nodos y diagnosticar {#trace-nodes-and-diagnose}

Expanda una ejecución avanzada, seleccione nodos, distinga condiciones falsas, errores y nodos omitidos, revise los resultados de las uniones y después corrija, pruebe y verifique el workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/es.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/es.vtt) · 1:51

<details>
<summary>Transcripción (español)</summary>

Expanda la fila del workflow. Una ejecución avanzada muestra su grafo a la izquierda y los mensajes a la derecha. Los workflows Standard muestran una secuencia de tarjetas. Los datos de ejecución disponibles describen esa ejecución, que puede diferir del diseñador actual.

Desplace o amplíe y después haga clic en un nodo. Card Logs muestra sus mensajes. Los nodos de control, incluidos Wait ALL y Wait ANY, pueden mostrar mensajes a nivel de nodo. Lea el mensaje con el nodo seleccionado y la marca de tiempo de la ejecución.

Verde significa éxito, naranja condición falsa, rojo error y gris omitido. Un nodo omitido no se ejecutó. Compruebe si se seleccionó otra rama o si faltaba una entrada requerida de la unión antes de cambiar ese nodo.

Siga la ruta real desde la entrada. Para una comprobación de importe falsa, revise naranja. Para un error, lea el mensaje y revise rojo. Un gestor de errores puede tener éxito mientras la ejecución general sigue informando del error original.

Para Wait ALL, compruebe cada origen y resultado conectado. Para ANY u OR, busque un origen coincidente. Dos puntos de conexión del mismo origen no son aprobaciones independientes. Un resultado naranja de condición puede ser intencionado.

Anote el nombre del workflow, la referencia del documento, la marca de tiempo, el nodo y el mensaje exacto. Corrija la configuración o los datos y después pruebe un escenario repetible. Guarde y compruebe la activación. Compare una ejecución nueva con la ejecución anterior. Los registros anteriores siguen describiendo el comportamiento anterior.

</details>

Continúe con la [guía de Advanced Workflows](README.md) o con los [Workflow Logs](../workflow-logs.md).

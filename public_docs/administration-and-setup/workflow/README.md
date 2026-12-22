---
description: DocBits Workflow Engine
---

# Workflow

<figure><img src="../../.gitbook/assets/workflow-list-search-detail-es.png" alt="Vista parcial de la búsqueda y de las columnas Nombre y Tipo de la lista de Workflows. Los valores privados están ocultos."><figcaption><p>Vista parcial de la búsqueda y de las columnas Nombre y Tipo de la lista de Workflows. Los valores privados están ocultos.</p></figcaption></figure>

## DocBits Workflow Engine: Simplificación de la automatización de procesos

### Entender y preparar los Workflows <a href="#workflow-orientation" id="workflow-orientation"></a>

Recorra la cuenta de prueba real de DocBits: ocho ejecuciones en el Dashboard, dos Workflows guardados con un orden de ejecución de 100/200 y tres escenarios de prueba superados. El tutorial también explica los Workflows Standard y Advanced, las licencias, las plantillas y el Card SDK.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4" %}

[Ver con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.html) · [Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4) · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.vtt) · [Transcripción](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.txt) · 2:59

<details>

<summary>Capítulos y transcripción</summary>

| Capítulo | Inicio |
| --- | --- |
| Conocer al administrador | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=0.000) |
| Organización y acceso | [0:01](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=1.750) |
| Dashboard y filtros | [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=14.333) |
| Lista de Workflows | [0:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=51.542) |
| Orden de ejecución | [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=65.458) |
| Standard Workflow | [1:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=82.208) |
| Advanced Workflow | [1:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=94.458) |
| Licencias | [1:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=110.583) |
| Plantillas | [2:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=125.875) |
| Test Manager | [2:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=138.250) |
| Card SDK | [2:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=151.167) |
| Comprobar la preparación | [2:44](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/es.mp4#t=164.583) |

**Conocer al administrador**

Administro DocBits.

**Organización y acceso**

Bueno, primero compruebo la organización que aparece arriba. Estos ajustes de Workflow pertenecen a la organización seleccionada. En esta demostración uso nuestra cuenta de pruebas de documentación.

**Dashboard y filtros**

El Dashboard de Workflows me da la visión general. Para esta vista, he ejecutado manualmente dos Workflows de formación ocho veces con una factura de ejemplo. Aquí veo ocho ejecuciones en total y seis ejecuciones correctas. En dos ejecuciones no se cumplió la condición del importe. La tasa de éxito también incluye estas comprobaciones finalizadas correctamente. Filtro por nombre de Workflow y compruebo el intervalo de fechas. Los contadores y el gráfico cambian con la selección. A la derecha alterno entre Workflows guardados y escenarios de prueba. Las ejecuciones del Test Manager se cuentan por separado.

**Lista de Workflows**

En la Workflow List administro cada Workflow individual. Reviso el nombre, el tipo Standard o Advanced, el orden de ejecución, el desencadenante y las acciones disponibles. La búsqueda me ayuda a encontrar un Workflow existente antes de crear otro.

**Orden de ejecución**

El orden de ejecución importa cuando varios Workflows modifican el mismo documento. Compruebo cuál debe ejecutarse primero y qué datos necesita el siguiente. Aquí la revisión de factura tiene el orden cien y la siguiente comprobación doscientos. Los valores menores se ejecutan primero.

**Standard Workflow**

Para una regla lineal elijo Standard Workflow. **When** define el desencadenante, **And** añade condiciones y **Then** ejecuta las acciones. La biblioteca de tarjetas contiene los componentes disponibles.

**Advanced Workflow**

Para rutas alternativas uso Advanced Workflow. Esta vista previa del diseñador muestra Start y conexiones explícitas. El éxito, una condición no cumplida y un error pueden seguir rutas diferentes. La posición de las tarjetas no define el orden de ejecución.

**Licencias**

En License reviso por separado el módulo básico Workflow y Advanced Workflow. Aquí ambos están inactivos. El diálogo del plan muestra las suscripciones disponibles. Cierro esta consulta sin cambiar la suscripción. Una vista previa del diseñador no es un motor de Workflow activo.

**Plantillas**

Las plantillas me ayudan a reutilizar un punto de partida. Inspecciono la biblioteca de plantillas y su opción de plantilla predeterminada. Aun así, reviso cada campo, destinatario y acción antes de usar una plantilla para mi propio proceso.

**Test Manager**

Test Manager guarda escenarios de prueba para Workflows Standard y Advanced. Tras configurar un Workflow, añado entradas representativas y resultados esperados. Run All Tests me ayuda a comprobar los cambios frente a esos escenarios.

**Card SDK**

Card SDK sirve para extensiones personalizadas. Aquí los desarrolladores pueden usar una plantilla, subir un paquete o importar desde GitHub. La administración habitual de Workflows comienza con la biblioteca de tarjetas existente.

**Comprobar la preparación**

Antes de crear, confirmo la organización, el acceso, la licencia necesaria, los campos del documento y el resultado previsto. Decido si basta una regla lineal. La siguiente lección muestra cómo crear un Standard Workflow paso a paso.

</details>

### Introducción

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4" %}

**Vídeo:** Términos de Workflow: qué es qué · 1:19 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Las palabras de los vídeos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=0.25)

Los vídeos usan algunas palabras una y otra vez. Esto es lo que significa cada una.

**Standard y Advanced** · [0:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=4.783)

Un Workflow es un conjunto de reglas para documentos. Hay dos tipos.

**Standard: una lista fija** · [0:09](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=9.783)

Un Workflow Standard es una lista fija: tarjetas When, And y Then, de arriba abajo.

**Advanced: un lienzo** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=16.483)

Un Advanced Workflow es un lienzo donde coloca tarjetas libremente y las conecta.

**When, And, Then** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=23.716)

Las tarjetas hacen el trabajo. Una tarjeta When decide para qué documentos existe el Workflow. Las tarjetas And comprueban condiciones. Las tarjetas Then actúan: asignan o exportan.

**Toda tarjeta es un nodo, no todo nodo es una tarjeta** · [0:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=36.316)

Todo en el lienzo es un nodo. Cada tarjeta es un nodo, pero no todo nodo es una tarjeta: OR, Wait ANY y Wait ALL unen caminos, y las notas solo contienen texto.

**Una entrada, tres salidas** · [0:47](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=47.416)

Una tarjeta tiene una entrada y hasta tres salidas: éxito, condición no cumplida en naranja y error en rojo.

**Las conexiones forman el camino** · [0:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=55.116)

Una conexión va de una salida a la entrada del nodo siguiente. Las conexiones que sigue un documento son su camino.

**Variables** · [1:01](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=61.883)

Variables: los valores de los campos de una tarjeta. Las variables de Workflow guardan valores que las tarjetas posteriores pueden leer.

**Ejecución y prueba** · [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/es.mp4#t=68.583)

Una ejecución es el Workflow trabajando con un documento real; su registro muestra el camino. Una prueba ejecuta el lienzo sobre un documento que usted elige, y las acciones solo se simulan.

</details>

En el ámbito de la automatización de procesos, DocBits Workflow Engine destaca por su enfoque sencillo e intuitivo. Este motor simplifica la creación y gestión de Workflows mediante una estructura clara y sencilla basada en reglas. El principio fundamental de su diseño es la regla "Easy When-And-Then", que descompone el proceso de automatización en tres componentes fundamentales: Disparador, Condición y Acción. Esta guía explica cómo funciona cada componente dentro del sistema y cómo se combinan para facilitar una automatización fluida.

### La regla "Easy When-And-Then" explicada

DocBits Workflow Engine funciona según un principio básico pero potente que hace accesible la automatización de Workflows a usuarios de todos los niveles. Este principio se resume en la regla "Easy When-And-Then", que se desglosa así:

#### [When](.#when-trigger) (Disparador)

* **Definición**: El componente "When" representa el _Disparador_ del Workflow. Es el evento o la condición que inicia la ejecución del Workflow. Los disparadores pueden ser sucesos muy diversos, como la llegada de un nuevo correo electrónico, una fecha y hora concretas o la creación de un nuevo documento.
* **Ejemplo**: "Cuando se envía un nuevo formulario de cliente..."

#### [And](.#and-condition) (Condición)

* **Definición**: El componente "And" introduce la _Condición_ que debe cumplirse para que la acción continúe. Las condiciones actúan como filtros o criterios que refinan el disparador y garantizan que el Workflow se ejecute solo en determinadas circunstancias.
* **Ejemplo**: "...y el cliente pertenece al segmento 'Enterprise'..."

#### [Then](.#then-action) (Acción)

* **Definición**: Por último, la parte "Then" especifica la _Acción_ que debe ejecutarse una vez producido el disparador y cumplida la condición. Las acciones son las tareas u operaciones que ejecuta el Workflow, como enviar un correo electrónico, actualizar una base de datos o crear una tarea en una herramienta de gestión de proyectos.
* **Ejemplo**: "...y entonces asigne el lead al equipo de ventas empresariales y envíe un correo electrónico de bienvenida."

### Combinar componentes para automatizaciones potentes

Al ensamblar estos tres componentes —Disparador, Condición y Acción—, DocBits Workflow Engine permite a los usuarios crear Workflows muy personalizados y eficientes. Este enfoque modular no solo simplifica el proceso de configuración de automatizaciones, sino que también ofrece la flexibilidad necesaria para crear Workflows complejos capaces de gestionar una amplia variedad de tareas y procesos.

## Ruta de aprendizaje de principiante a experto

[Ruta de aprendizaje de principiante a experto](workflow-learning-path/README.md). Recorra los niveles en orden. Leer solo no basta: complete cada nivel con una configuración propia, una expectativa verificable y evidencia. P0 evita errores básicos de ejecución; P1 desarrolla el manejo de datos, las decisiones de negocio y las integraciones.

**¿Cuándo se inicia el Workflow?** · [Aprobación y Workflow](../../practice/50-cases.md#set-5) · [Validar un Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/7899ff8f93d664b0/index.html?v=short-workflow-validate)

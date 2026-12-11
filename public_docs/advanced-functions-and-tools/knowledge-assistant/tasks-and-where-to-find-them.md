# Tareas y dónde encontrarlas

Todo empieza en el cliente de DocBits, en **Company Brain**. Las pestañas de la parte superior muestran **Chat**, **Knowledge Base**, **Agents**, **Automations**, **Toolbox**, **Shared Space** y **Settings** (en la interfaz en español: **Chat**, **Base de conocimientos**, **Agentes**, **Automatizaciones**, **Herramientas**, **Espacio compartido** y **Ajustes**). Haces preguntas en **Chat**, gestionas los documentos en **Knowledge Base** y un administrador activa las plantillas sectoriales en **Settings**. **Toolbox** y **Shared Space** no se tratan en esta documentación.

Las pantallas siguen el idioma de tu usuario de DocBits. Comprobamos inglés y alemán; los nombres que figuran a continuación son los ingleses, exactamente como aparecen en pantalla. Los nombres de las bases de conocimiento y de los agentes de una plantilla sectorial se crean en el idioma de la persona que activa la plantilla (alemán o inglés) y después se conservan en ese idioma.

<figure><img src="../../.gitbook/assets/cb-chat-start-es.png" alt="Pestañas de Company Brain con Chat, Base de conocimientos, Agentes, Automatizaciones, Herramientas, Espacio compartido y Ajustes, y el chat vacío con el campo de entrada y la selección de agente Standard"><figcaption><p>Las pestañas de Company Brain y un chat vacío. La captura muestra la interfaz en español.</p></figcaption></figure>

Columna de estado: **Disponible** funciona en nuestras pruebas. **Limitado** funciona con la limitación indicada. **No disponible** está desactivado deliberadamente o no se ofrece.

## Tarea y ruta de clics

| Tarea | Ruta de clics | Qué ocurre | Estado |
| --- | --- | --- | --- |
| Activar Company Brain | Settings → Module → Document Integration → tarjeta **Company Brain** (administrador) | La entrada **Company Brain** aparece en el menú de la izquierda. | Disponible |
| Activar la búsqueda web (opcional) | Company Brain → Ajustes → **Organisation** → **Functions** → **Web search** (administrador) | El asistente puede buscar en internet público; de forma predeterminada, cada texto de búsqueda necesita tu confirmación. Consulta [Activar y controlar la búsqueda web](web-search-admin.md). | Limitado: mejor esfuerzo |
| Usar la búsqueda web en una pregunta | Company Brain → Chat → agente **Smart Reasoning** → haz una pregunta que requiera información pública | El asistente propone un texto de búsqueda; lo confirmas con **Send**, salvo que tu administrador haya desactivado la confirmación. Consulta [Usar la búsqueda web en el asistente](web-search-use.md). | Limitado: mejor esfuerzo |
| Activar una plantilla sectorial | Company Brain → Ajustes → **Organisation** → **Plantillas de la industria** (administrador) | Se crean tres bases de conocimiento y tres agentes. | Disponible |
| Activar la conciliación de unidades de medida (opcional) | Company Brain → Ajustes → **Organisation** → **Functions** → **Unit of measure reconcile** (administrador) | El asistente puede explicar las diferencias de unidad, tamaño de envase, cantidad y precio de una sola factura frente al pedido, la recepción de mercancías y el conocimiento de embarque. Consulta [Configurar la conciliación de unidades de medida](uom-reconcile-setup.md). | Limitado: una factura por pregunta, solo lectura |
| Activar los tiempos de procesamiento de facturas (opcional) | Company Brain → Ajustes → **Organisation** → **Functions** → **Invoice processing times** (administrador) | El asistente puede explicar paso a paso el tiempo de procesamiento de una sola factura. Consulta [Configurar los tiempos de procesamiento de facturas](invoice-processing-times-setup.md). | Limitado: una factura por pregunta |
| Preguntar por qué una factura se pagó tarde | Company Brain → Chat → agente **Smart Reasoning** → pregunta con el número de factura o el ID de documento | Obtienes los días de cada paso. Consulta [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](invoice-processing-times.md). | Limitado: sin importes, sin evaluación de muchas facturas |
| Preguntar por qué no coinciden las cantidades o unidades de una factura | Company Brain → Chat → agente **Smart Reasoning** → pregunta con el número de factura, el nombre de archivo o el ID de documento | Obtienes los documentos por línea, el factor de conversión con su fuente y la tolerancia. Consulta [Solicitar en el chat una explicación de las diferencias en unidades de medida](uom-reconcile.md). | Limitado: una factura por pregunta, sin cambios en los factores |
| Hacer una pregunta | Company Brain → Chat → elige un agente debajo del campo de entrada → escribe la pregunta | Obtienes una respuesta con una referencia de fuente. | Disponible |
| Abrir una fuente | Chat → haz clic en la referencia de fuente debajo de la respuesta | El documento se abre a la derecha, con la página donde se encontró la respuesta. | Disponible; limitado para Excel e imágenes |
| Iniciar una nueva conversación | **New chat** (el botón **+** junto a la lista de chats) | Una conversación vacía sin el historial anterior. | Disponible |
| Crear una base de conocimiento | Knowledge Base → **Create Knowledge Base** | Eliges el tipo y la indexación e introduces un nombre. | Disponible |
| Cargar documentos | Knowledge Base → abre una base de conocimiento → **Add Document** → **Upload Document** | Los archivos se leen y se hacen consultables. | Disponible; fotos sin volver a comprobar |
| Cargar una carpeta completa | **Add Document** → **Upload Folder** | Se conserva la estructura de carpetas. | Limitado: se probó la estructura, no el cuadro de selección |
| Escribir texto directamente | **Add Document** → **Online Edit** | Escribes un documento Markdown y lo liberas con **Publish**. | Disponible |
| Añadir documentos de DocBits | Abre una base de conocimiento → **From DocBits** | Seleccionas documentos de DocBits y los añades a la base de conocimiento. | Limitado: véase más abajo |
| Leer el estado de procesamiento | Base de conocimiento → lista de documentos, columna **Status** | Completed, Failed o May be stuck; un clic en el documento muestra sus detalles y su canal de procesamiento. | Disponible |
| Procesar de nuevo un documento | Selecciona un documento → **Rebuild Document** | El documento se lee de nuevo. | Disponible |
| Carpetas y etiquetas | Base de conocimiento → árbol de carpetas a la izquierda; **Add tags** en la fila del documento | Los documentos se pueden ordenar y filtrar. | Disponible |
| Mover documentos entre carpetas | Selecciona documentos → **Move to folder** | El documento cambia de carpeta sin leerse de nuevo. | Disponible |
| Descargar varios documentos | Selecciona documentos → **Download selected** | Obtienes un archivo ZIP con los originales. | Disponible |
| Editar secciones de texto | Abre un documento → **View Chunks** → lápiz en la sección | El texto modificado se usa de inmediato para las respuestas. | Disponible |
| Mantener los metadatos | Abre un documento → **Custom metadata** → lápiz | Hasta 20 campos propios por documento. | Disponible |
| Seguir los cambios | Base de conocimiento → símbolo de engranaje → **Management & Audit** → **Activity** | Una lista de creaciones, cargas y cambios con hora y persona. | Disponible |
| Ver imágenes de documentos | Base de conocimiento → pestaña **Gallery** | Muestra las imágenes incrustadas en documentos. | Limitado |
| Resumen semanal | Company Brain → **Automations** | Un asistente recopila un resumen de los documentos que van a caducar. | Limitado |
| Copiar una base de conocimiento | Función **Copy** de la base de conocimiento | La copia se crea en segundo plano, incluidas las carpetas. | Limitado: la ruta en pantalla no se comprobó por separado |
| Mover documentos entre bases de conocimiento | – | No se ofrece en la selección múltiple. | No disponible |
| Obtener un documento por dirección web | – | La importación por dirección web está desactivada. | No disponible |

<a href="#switch-on-company-brain-administrator" id="switch-on-company-brain-administrator"></a>

## Activar Company Brain (administrador)

1. Abre **Settings** → **Module** → **Document Integration**.
2. Busca la tarjeta **Company Brain** y actívala. La tarjeta dice: «Chat with your documents. Answers cite their sources. Includes knowledge bases, agents and automations.» y «After you switch this on, Company Brain appears in the left menu.»

<figure><img src="../../.gitbook/assets/ka-module-card-en.png" alt="Settings, Module, Document Integration: la tarjeta Company Brain con su descripción y un interruptor activado"><figcaption><p>La tarjeta Company Brain en Document Integration. La captura muestra la interfaz en inglés.</p></figcaption></figure>

{% hint style="info" %}
Si falta la entrada **Company Brain** en el menú de la izquierda, el módulo no está activado para tu organización. Pregunta a tu administrador.
{% endhint %}

<a href="#switch-on-an-industry-template-administrator" id="switch-on-an-industry-template-administrator"></a>

## Activar una plantilla sectorial (administrador)

Abre **Company Brain** → **Ajustes** → **Organisation** → **Plantillas de la industria**. Existen plantillas para Construcción, Productos químicos, Eléctrico, Comercio, Alimento, Ciencias de la vida, Ingeniería mecánica, Jurídico y contratos (Legal and contracts) y Transporte. Consulta [Plantillas sectoriales](industry-templates/README.md) para saber qué ofrece cada una.

<figure><img src="../../.gitbook/assets/cb-templates-es.png" alt="Company Brain Ajustes, sección Plantillas de la industria: nueve tarjetas con 3 agentes y 3 bases de conocimiento y un botón Encender"><figcaption><p>La sección Plantillas de la industria con las nueve plantillas. En la captura todas están todavía apagadas.</p></figcaption></figure>

1. Abre la tarjeta de tu sector y actívala. La tarjeta muestra entonces «On» y «3 agents · 3 knowledge bases».
2. Carga documentos en las bases de conocimiento.
3. Para desactivarla, elige **Switch off**. Los agentes desaparecen; las bases de conocimiento y los documentos se conservan. Al volver a activarla no se crean duplicados.

Solo los administradores ven la pestaña **Organisation** con **Plantillas de la industria**. Los miembros sin derechos de administrador usan el Chat y los agentes existentes. **Settings** contiene además las pestañas **Assistant**, **Chat history**, **Memory** y **Models**; no se tratan aquí.

<a href="#ask-a-question-and-open-the-source" id="ask-a-question-and-open-the-source"></a>

## Hacer una pregunta y abrir la fuente

Abre **Chat**. Debajo del campo de entrada, el botón muestra el agente seleccionado; **Quick Answer** es el predeterminado. Elige un agente en **Custom Agents** para usar un asistente de una plantilla sectorial. Las bases de conocimiento de ese asistente aparecen entonces como chips encima del campo de entrada. Escribe tu pregunta y envíala. [Elegir el agente adecuado](choose-the-right-agent.md) explica en qué se diferencian los agentes integrados.

<figure><img src="../../.gitbook/assets/cb-agent-picker-es.png" alt="La selección de agente debajo de la entrada del chat con el encabezado Seleccionar agente y la lista de agentes integrados y personalizados"><figcaption><p>Elige un agente: primero los agentes integrados y después los agentes personalizados de tus plantillas. La captura muestra la interfaz en español.</p></figcaption></figure>

Cada respuesta con un lugar de origen muestra una referencia de fuente debajo del texto. Un clic abre la vista previa a la derecha. Muestra el documento, su base de conocimiento y la página donde se encontró la respuesta. PDF, PDF escaneados, Word, Markdown y texto mostraron en nuestras pruebas el lugar donde se encontró la respuesta.

<figure><img src="../../.gitbook/assets/cb-chat-answer-es.png" alt="Respuesta del chat a una pregunta sobre una orden de cambio con la cantidad adicional y el precio unitario, y una referencia de fuente debajo del texto"><figcaption><p>Una respuesta con su referencia de fuente. La captura muestra la interfaz en español.</p></figcaption></figure>

* **Excel:** el archivo se abre, pero la fila no aparece resaltada. La vista previa dice «Could not pinpoint the cited passage; the original is open».
* **Imágenes y fotos:** la vista previa muestra la imagen. El texto que contiene no se confirma («exact text not confirmed»).
* Las referencias de fuente también pueden aparecer junto a «no está en los documentos». Enumeran documentos que el asistente comprobó; no son una prueba de un valor.
* **Sé preciso**, por ejemplo usando el número de documento. Si preguntas por un número que no existe, el asistente responde «no está en los documentos» en lugar de dar el valor de un número parecido.

## Cargar documentos y leer el estado

La base de conocimiento muestra sus documentos en una lista con nombre, etiquetas y estado. **Add Document** abre un menú con **Upload Document**, **Upload Folder** y **Online Edit**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-es.png" alt="Lista de bases de conocimiento con una descripción y un recuento de documentos en cada tarjeta"><figcaption><p>Las bases de conocimiento de tu organización. La captura muestra la interfaz en español.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-add-document-menu-en.png" alt="Lista de documentos de una base de conocimiento con el menú Add Document abierto que muestra Upload Document, Upload Folder y Online Edit"><figcaption><p>El menú Add Document. La captura muestra la interfaz en inglés.</p></figcaption></figure>

1. Knowledge Base → abre una base de conocimiento → **Add Document** → **Upload Document**.
2. Elige los archivos. En la página de confirmación puedes establecer etiquetas y opciones, por ejemplo si se crea un resumen. Después elige **Upload and parse**.
3. El panel de carga muestra contadores («Parsing 0 of 7») y estados intermedios («Waiting to parse», «Generating summary...», «Searchable, still optimizing», «Done»). Puedes salir de la página; el procesamiento continúa.

Notas sobre los archivos:

* La pantalla indica un máximo de **50 MB por archivo** para PDF, formatos de ofimática, texto y Markdown. No hemos probado archivos de ese tamaño.
* En nuestras pruebas se leyeron PDF, PDF escaneados, Word, Excel, Markdown, texto y fotos. Los archivos de correo electrónico (.eml) y los archivos XML se rechazan, igual que los archivos vacíos.
* Cargar de nuevo el mismo archivo se rechaza; el existente permanece sin cambios.
* **Fotos:** leer una foto como texto funcionó en nuestras pruebas. Cargar una foto en pantalla estaba bloqueado en versiones de prueba anteriores hasta que se activaba el procesamiento de imágenes («Multimodal») y se elegía un modelo. No lo hemos vuelto a comprobar en la versión actual.

### Estado

| Indicación | Significado | Qué hacer |
| --- | --- | --- |
| Completed | Leído y consultable. | Nada. |
| Failed | El procesamiento falló; el mensaje se muestra en la tarjeta. | Selecciona el documento → **Rebuild Document**. Si vuelve a fallar, consulta [Solución de problemas](troubleshooting.md). |
| May be stuck | Sin progreso desde hace un tiempo. | Abre el canal de procesamiento, elige **Stop parsing** y después **Rebuild Document**. Sin ninguna acción, el documento se pone en Failed automáticamente pasado un tiempo. |

Haz clic en un documento para ver sus detalles: **Basic info**, **Custom metadata**, **Summary** y **File Content** con **Preview** y **View Chunks**. El símbolo de canal en la parte superior de los detalles abre el **Processing pipeline**. Muestra la duración, las etapas principales y las etapas en una cronología: **Document parsing**, **Chunking**, **Vectorization**, **Multimodal recognition** y **Post-processing**. El símbolo de información muestra qué configuración de lectura utilizó la ejecución, por ejemplo «Using knowledge base defaults».

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-en.png" alt="Canal de procesamiento de un documento con estado Done, duración, etapas principales, una cronología de las etapas y la información Parse config for this run: Using knowledge base defaults"><figcaption><p>El canal de procesamiento de un documento completado. La captura muestra la interfaz en inglés.</p></figcaption></figure>

Cuando se detecta un bloqueo, aparece un aviso: «No progress for N minutes; this may be stuck». Cuando un bloqueo termina automáticamente, el mensaje de error dice «task stuck in processing…». Usa **Rebuild Document** para intentarlo de nuevo. Vimos estos mensajes en versiones de prueba anteriores.

## Añadir documentos de DocBits

Usa **From DocBits**, junto a **Add Document**, para añadir documentos que DocBits ya tiene, como facturas, sin volver a cargarlos. El panel «Add documents from DocBits» enumera tus documentos de DocBits con un campo de búsqueda, un contador («0 of 20 selected») y el botón **Add N documents**. Debajo, «Copies from DocBits in this knowledge base» enumera lo que añadiste antes.

{% hint style="warning" %}
Todas las personas que pueden abrir esta base de conocimiento pueden leer el contenido de los documentos que añadas, aunque no puedan abrirlos en DocBits. Añade solo documentos que puedan ver todos los lectores de la base de conocimiento.
{% endhint %}

Estado: verificamos la transferencia de documentos de DocBits a través de la interfaz para desarrolladores (API) y vimos el panel de selección en pantalla. En nuestras comprobaciones no añadimos documentos mediante el panel.

## Crear una base de conocimiento

Knowledge Base → **Create Knowledge Base**. Eliges:

* **Tipo de contenido:** Documents o FAQ.
* **Indexación (Indexing Strategy):** «RAG Search» para buscar en documentos, «Wiki» para páginas wiki enlazadas. El grafo de conocimiento es un ajuste aparte (**Knowledge Graph**).
* **Imágenes:** **Image Processing** controla cómo se procesan las imágenes dentro de los documentos.

Para abrir los ajustes de una base de conocimiento existente, usa el símbolo de engranaje junto a las pestañas **Documents** y **Gallery**. Los ajustes están agrupados como **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) y **Management & Audit** (Activity).

Los modelos de embeddings, resumen y procesamiento de imágenes están predefinidos; no eliges un modelo de embeddings. Puedes cambiar la indexación mientras la base de conocimiento está vacía, pero no después («The indexing strategy cannot be changed once the knowledge base contains content»).

{% hint style="warning" %}
**Guardar el tamaño de sección:** en nuestras pruebas, guardar el tamaño de sección (**Chunking Settings**) con **Save and Close** no funcionó de forma fiable: el cambio no surtió efecto y los ajustes existentes podían restablecerse. No lo hemos vuelto a comprobar en la versión actual. Comprueba los valores después de guardar y no los cambies sin necesidad.
{% endhint %}

## Carpetas y etiquetas

* El **árbol de carpetas** está a la izquierda en la base de conocimiento. Mueve documentos con **Move to folder**; no se vuelven a leer.
* Mover una carpeta a su propia subcarpeta se rechaza. Probamos renombrar, mover y combinar carpetas a través de la interfaz para desarrolladores (API), no por separado en pantalla.
* **Etiquetas:** usa **Add tags** en la fila del documento, o selecciona varios documentos y elige **Batch Tag**. Atención: **Batch Tag sustituye las etiquetas existentes** de los documentos seleccionados.
* Filtrar por varias etiquetas muestra los documentos que tienen cualquiera de ellas (OR).
* Las etiquetas automáticas (Auto-Tag, como máximo 3 por documento) son opcionales, están desactivadas de forma predeterminada y solo afectan a los documentos procesados después de activarlas.

## Seleccionar varios documentos

Selecciona documentos con las casillas. Una barra en la parte inferior muestra cuántos están seleccionados y las acciones **Download selected**, **Rebuild Document**, **Batch Tag**, **Move to folder** y **Delete selected**.

<figure><img src="../../.gitbook/assets/ka-multi-select-en.png" alt="Lista de documentos con dos documentos seleccionados y la barra de acciones con Download selected, Rebuild Document, Batch Tag, Move to folder y Delete selected"><figcaption><p>La barra de acciones para los documentos seleccionados. La captura muestra la interfaz en inglés.</p></figcaption></figure>

{% hint style="warning" %}
**Delete selected** elimina los documentos seleccionados. Comprueba la selección antes de confirmar.
{% endhint %}

## Editar secciones de texto

En un documento, **View Chunks** muestra las secciones de texto. Cada sección tiene un lápiz, el historial y un interruptor. Tras guardar, la sección se indexa de nuevo y las respuestas usan el nuevo texto. Las versiones anteriores permanecen en el historial y se pueden restaurar. Si dos personas editan la misma sección al mismo tiempo, la segunda recibe un mensaje de conflicto («Chunk was modified by another user») y tiene que recargar. Tras un cambio puedes regenerar el resumen del documento o introducirlo a mano.

## Metadatos

Cada documento puede tener hasta 20 campos propios (se muestra como «20/20»). Un campo 21 se rechaza.

## Copiar, mover y descargar

* **Copiar una base de conocimiento** se ejecuta en segundo plano y conserva documentos y carpetas. La copia tiene el mismo nombre que el original; cámbiale el nombre para distinguirlas.
* **Descarga masiva:** solo los roles con derechos de edición (Contributor y superiores) pueden descargar; los Viewer no. El archivo ZIP conserva los nombres de archivo originales.
* No probamos la descarga de más de 200 documentos ni de volúmenes muy grandes.

## Wiki, grafo de conocimiento y galería

* **Gallery** (pestaña junto a **Documents**): muestra imágenes **incrustadas en documentos** (por ejemplo en PDF o Word), siempre que el procesamiento de imágenes esté activado. Las fotos cargadas por sí solas no aparecen allí; se leen mediante reconocimiento de texto y están disponibles para preguntas. Las descripciones de las imágenes estaban vacías en nuestras pruebas («No caption»).
* **Wiki y grafo de conocimiento:** el agente **Knowledge Graph Expert** nombra los documentos relacionados con sus fuentes, por ejemplo qué informes se refieren a una carta de porte. La plantilla sectorial Jurídico y contratos construye un grafo para su base de conocimiento **Contratos y adendas**. Consulta [Grafo de conocimiento](knowledge-graph.md).

<a href="#weekly-overview-automations" id="weekly-overview-automations"></a>

## Resumen semanal (Automations)

**Automations** enumera una programación semanal por plantilla sectorial («Every Mon at 07:00»). Cada programación comienza como **Paused**. El asistente que hay detrás recopila lo que está a punto de caducar según tus documentos, con el lugar de origen y una nota cuando falta una fecha. En nuestras pruebas, el resumen se ejecutó correctamente con inicio manual en ocho de las nueve plantillas sectoriales.

<figure><img src="../../.gitbook/assets/cb-automations-es.png" alt="Lista de Automatizaciones con programaciones semanales, cada una Cada lun a las 07:00 y marcada como Pausa"><figcaption><p>Las programaciones semanales de las plantillas sectoriales, todas en pausa. La captura muestra la interfaz en español.</p></figcaption></figure>

Limitaciones: el resultado aparece en el historial del asistente; no hay entrega por correo electrónico. No probamos por separado el inicio desde la pantalla **Automations**. Comprobamos el resultado en cuanto a éxito y forma, no la corrección de cada línea.

## Roles

* **Administrator:** activa y desactiva el módulo y las plantillas sectoriales.
* **Contributor (rol predeterminado de los miembros):** carga, edita y elimina sus propias bases de conocimiento y crea otras nuevas.
* **Viewer:** lee y pregunta. Cargar, editar, eliminar, crear y descargar están bloqueados para los Viewer y no se ofrecen en pantalla.

Estas reglas de roles proceden de nuestras pruebas en una instalación de pruebas aparte; no las volvimos a probar en el entorno de desarrollo actual.

Consulta también: [Solución de problemas](troubleshooting.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).

# Knowledge Assistant

Knowledge Assistant responde a preguntas a partir de **tus propios documentos**, dentro del cliente DocBits. Cada respuesta indica el documento del que procede y un clic abre ese documento junto a la respuesta, en el lugar donde se encontró la información. No tienes que confiar ciegamente en la respuesta: abre la fuente y compruébala.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demostración con datos inventados · Inglés · 1:23 min · Full HD_

[Vídeo en inglés con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Descargar el vídeo en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/es.mp4" %}

_Company Brain: del conocimiento compartido a la automatización con agentes · Español · 2:11 min_

[Descargar el vídeo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/es.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-es.png" alt="Respuesta española en el chat con la fuente abierta a la derecha y la indicación Encontrado en la página 1"><figcaption><p>Una respuesta con su fuente: el documento se abre junto al chat.</p></figcaption></figure>

{% hint style="info" %}
Todos los ejemplos de esta sección utilizan **datos de demostración inventados**: empresas ficticias, números de documentos, importes y valores. Solo muestran cómo funciona el asistente. No son datos de clientes ni una promesa de resultados con tus documentos.
{% endhint %}

## Qué puedes hacer

* **Preguntar con frases completas.** Por ejemplo: «¿Qué plazo de pago y qué período de preaviso se aplican al contrato de suministro LV-2607-9239?» Obtienes el valor y el documento del que se leyó.
* **Trabajar con la versión vigente.** Si un documento existe en dos versiones, el asistente proporciona el valor de la más reciente e indica qué versión sustituye. Si dos documentos se contradicen, muestra ambos valores con sus fuentes en lugar de elegir uno.
* **Recibir «no está en los documentos» en lugar de una cifra inventada.** Si la información no está en los documentos cargados, el asistente lo indica. Es una respuesta útil: falta el documento.
* **Leer escaneos y fotos de documentos.** Los PDF escaneados se leen mediante reconocimiento de texto y después se pueden buscar y consultar.
* **Preguntar en tu idioma.** En nuestras pruebas, la respuesta siguió el idioma de la pregunta (se probaron alemán, inglés y francés), incluso cuando el documento estaba escrito en otro idioma.
* **Empezar con una plantilla sectorial.** Un administrador activa una plantilla para ocho sectores y obtiene bases de conocimiento y asistentes listos para usar. Consulta [Plantillas sectoriales](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates).

## Cómo funciona en cuatro pasos

1. **Un administrador activa Knowledge Assistant** para tu organización y, si se desea, una plantilla sectorial. Consulta [Tareas y dónde encontrarlas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them#switch-on-the-knowledge-assistant-administrator).
2. **Cargas documentos** en una base de conocimiento (PDF, PDF escaneados, Word, Excel, Markdown, texto, fotos).
3. **Haces una pregunta en el chat** y eliges un agente. Consulta [Elegir el agente adecuado](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent).
4. **Abres la fuente** debajo de la respuesta y confirmas el valor en el documento.

## Qué no es

Knowledge Assistant es una **herramienta de investigación con fuentes**. No sustituye la comprobación del original ni decide por ti.

* No ofrece **asesoramiento jurídico** ni toma decisiones de aprobación, pago o cumplimiento.
* No es **un archivo**. Tu archivo o sistema de gestión documental sigue siendo el lugar de los originales.
* No **sustituye los informes y paneles de DocBits**. Los totales, listas y filtros de muchos documentos («todas las facturas abiertas por encima de 10.000 EUR») proceden del panel de DocBits y de los campos extraídos.
* No es **un sistema validado**. En ámbitos regulados, como las ciencias de la vida, utilízalo solo como ayuda de consulta.

Lee [Qué puede y qué no puede hacer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) antes de confiar en él para decisiones importantes.

## En esta sección

| Página | Para qué sirve |
| --- | --- |
| [Tareas y dónde encontrarlas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them) | Saber dónde hacer clic para cada tarea: configurar, cargar, preguntar, comprobar fuentes y gestionar bases de conocimiento |
| [Elegir el agente adecuado](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent) | Comprender los agentes integrados y elegir el adecuado para tu pregunta |
| [Revisar los tipos de conexión](review-connection-types.md) | Aprobar, modificar o rechazar los tipos de conexión que el asistente propone para el grafo de conocimiento, y deshacer cada decisión |
| [Elegir de dónde procede una conexión](set-connection-source.md) | Permitir un tipo de conexión o un tipo de elemento solo desde determinadas fuentes, por ejemplo pedidos solo desde la tabla |
| [Solicitar en el chat una explicación de las diferencias en unidades de medida](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile) | Preguntar por qué la cantidad, la unidad o el precio de una factura difieren del pedido, la recepción y el conocimiento de embarque, y leer la respuesta |
| [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times) | Preguntar por qué una factura se pagó tarde y leer la respuesta con los días de cada etapa |
| [Configurar los tiempos de procesamiento de facturas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times-setup) | Administradores: activar la función por organización y comprobarla |
| [Configurar la conciliación de unidades de medida](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile-setup) | Administradores: activar la función por organización y comprobar los datos maestros y las tolerancias |
| [Solución de problemas](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/troubleshooting) | Buscar un síntoma y la acción que ayuda a resolverlo |
| [Qué puede y qué no puede hacer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) | Comprender los límites y lo que se ha probado |
| [Modelos, límites y glosario](models-limits-glossary.md) | Ver qué tipos de modelos se utilizan, dónde se almacena el grafo de conocimiento, sus límites y los términos empleados |
| [Usar la búsqueda web en el asistente](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-use) | Usuarios: hacer preguntas que requieran información pública, leer las fuentes y conocer los límites |
| [Activar y controlar la búsqueda web](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-admin) | Administradores: activar la búsqueda web opcional, configurar la confirmación y comprender la protección de datos y los límites |
| [Plantillas sectoriales](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates) | Ver qué ofrece la plantilla de tu sector, con preguntas de ejemplo |

{% hint style="warning" %}
Los documentos de demostración con los que realizamos las pruebas son breves y están limpios. Solo una prueba piloto con tus propios documentos mostrará cómo funciona el asistente, por ejemplo con contratos largos, escritura a mano o copias de mala calidad.
{% endhint %}

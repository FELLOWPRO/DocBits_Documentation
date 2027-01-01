# Company Brain

[Instalar Company Brain en macOS y Windows](install-company-brain.md)

[12 casos prácticos con varios agentes](multi-agent-use-cases.md)

[Cómo trabajar con varios agentes](multi-agent.md)

**Cuando se va la compañera con más experiencia**

El viernes la jefa de servicio se jubila. El lunes un cliente pregunta cuándo puede esperar una respuesta sobre la «Siete Azul». La nueva compañera no conoce ni el apodo ni la excepción del contrato de servicio.

[Ruta de aprendizaje · Transmitir el conocimiento](knowledge-transfer.md) · [Despacho y revisión de contratos](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-es.zip" %}
Descargar el paquete de ejercicios · doce PDF ficticios en cuatro carpetas
{% endfile %}

**¿Tendremos los dos certificados de la bomba 7 en mayo?**

Compras encuentra un certificado que caduca el 30 de abril. Buscar solo fechas de caducidad pasaría por alto un segundo requisito. La ficha del producto también enumera un certificado de material, y ese certificado no tiene fecha de fin. El comprador tiene que **solicitar una renovación y aclarar una fecha que falta**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/c70b075941a5/es.mp4" %}

[Ver en la videoteca en español](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/4296e67247c259d7/index.html?v=company-brain-certificate-review) · [Explorar nueve vídeos del sector](industry-templates/README.md)

## Pruébalo con tres documentos

Usa el **1 de abril de 2027** como fecha de prueba. Descarga estos documentos ficticios y carga los tres en la misma base de conocimiento.

* [Ficha del producto P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) indica Demo Nord como proveedor y enumera los dos certificados necesarios.
* [Certificado de inspección Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) incluye una fecha de caducidad.
* [Certificado de material Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) indica el material y no da ninguna fecha de caducidad.

### Cómo te ayuda la base de conocimiento a responder la pregunta

En **Knowledge Base**, [crea una base de conocimiento basada en documentos](set-up-a-knowledge-base.md) llamada «Proveedores». En **Advanced**, elige **RAG Search** y **Wiki** juntos mientras la base de conocimiento aún está vacía. Para este ejemplo, activa también el [grafo de conocimiento](knowledge-graph.md) para tu organización y la extracción de relaciones para esta base de conocimiento. Carga los archivos y espera al procesamiento.

| Pregunta del equipo | Cómo ayuda Company Brain | Qué comprobar |
| --- | --- | --- |
| «¿Cuándo caduca el Z17?» | **RAG** significa *retrieval-augmented generation*. La búsqueda recupera pasajes relevantes y se los entrega al modelo de lenguaje para responder a tu pregunta en el [chat](chat-with-sources.md). | Abre el Z17 en la página 1 y lee «Valid through». |
| «¿Qué suministra Demo Nord?» | El **wiki** crea páginas de temas enlazadas entre sí. Un nuevo compañero puede informarse sobre el proveedor y el producto y seguir los enlaces a los documentos. | Confirma los detalles en las fuentes originales. |
| «¿Qué más necesitamos para esta bomba?» | El **graph** puede enlazar Demo Nord con el P7 y el P7 con el Z17 y el Z18. Puedes descubrir el segundo certificado aunque solo conocieras el Z17. | Compara las conexiones con la ficha del producto. Es posible que el grafo pase por alto un enlace. |

### Guarda la comprobación para que todo el equipo pueda repetirla

El chat resuelve una sola pregunta. Para asegurarte de que todo el mundo comprueba las fechas que faltan en la próxima bomba, selecciona **Agents → Create Agent**. Pon al [agente](agents.md) el nombre «Certificate reviewer», selecciona la base de conocimiento Suppliers y guarda esta instrucción en **Prompts**.

> Usa solo la base de conocimiento Suppliers. Encuentra todos los certificados que la ficha del producto exige para el producto solicitado. Comprueba cada certificado a la fecha indicada. Enumera las caducidades de los próximos 30 días por separado de las fechas que faltan. Indica producto, ID del certificado, hallazgo, archivo de origen y página. Marca los documentos que faltan. No inventes nunca una fecha.

Elige **Certificate reviewer** en el chat y pregunta «Comprueba el P7 a 1 de abril de 2027.» Compara la respuesta con esta **lista de comprobación esperada**.

| Hallazgo | Prueba | Siguiente paso |
| --- | --- | --- |
| El Z17 caduca en un plazo de 30 días | Z17.pdf, página 1, válido hasta el 30 de abril de 2027 | Solicitar una renovación para mayo |
| El Z18 no tiene fecha de fin | Z18.pdf, página 1, sin período de validez | Confirmar la validez con el proveedor. Una fecha que falta no acredita una caducidad. |

### Ejecuta la misma revisión todos los lunes

Selecciona **Automations → New automation**. Introduce «Cada lunes a las 7 de la mañana, pide al Certificate reviewer que compruebe el P7 a la fecha de la ejecución. Muestra los asuntos pendientes con sus fuentes.» Elige la zona horaria del equipo y **Read only**. Usa **Run now** para probar y revisar el resultado en el historial antes de activar la [programación](automations.md).

Compras puede empezar cada semana con los asuntos pendientes. Cuando llega un certificado nuevo, el equipo actualiza la base de conocimiento. El agente mantiene las mismas reglas de revisión. El equipo decide quién contacta con el proveedor y si la bomba puede aprobarse.

## Más vídeos introductorios

**¿Cómo se convierte una pregunta en una revisión semanal?**

Haga la pregunta en el chat y compruebe la respuesta en la fuente de la base de conocimientos. Consulte la wiki para entender el contexto y el grafo para ver las relaciones entre documentos. Pruebe la misma revisión con un agente personalizado antes de programarla.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/es.mp4" %}

_Company Brain · Español · 2:11_

[Ver en la videoteca en español](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/4296e67247c259d7/index.html?v=company-brain-overview) · [Descargar el vídeo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/es.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demostración con datos inventados · Inglés · 1:23 min · Full HD_

[Vídeo en inglés con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Descargar el vídeo en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain en 78 segundos: de documentos dispersos a respuestas con fuentes · Demostración con datos inventados · Inglés · 1:18 min · Full HD_

[Descargar el vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-es.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain en el cliente DocBits: las pestañas arriba y un chat vacío debajo.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-es.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>Una respuesta con su fuente: el documento se abre junto al chat.</p></figcaption></figure>

{% hint style="info" %}
Todos los ejemplos de esta sección utilizan **datos de demostración inventados**: empresas ficticias, números de documentos, importes y valores. Solo muestran cómo funciona el asistente. No son datos de clientes ni una promesa de resultados con tus documentos.
{% endhint %}

## Los componentes

| Componente | Qué es | Dónde lo encuentras |
| --- | --- | --- |
| **Knowledge base** | Una estantería para tus documentos. DocBits los lee, también escaneos y fotos, y los hace consultables. | Pestaña **Knowledge Base**, consulta [Configurar una base de conocimiento](set-up-a-knowledge-base.md) |
| **Chat** | La conversación. Preguntas, el agente consulta y muestra la fuente de cada respuesta. | Pestaña **Chat**, consulta [Chat con fuentes](chat-with-sources.md) |
| **Agent** | Un especialista con instrucciones fijas y bases de conocimiento fijas. Hay agentes integrados y puedes crear los tuyos, incluso a partir de una frase. | Pestaña **Agents**, consulta [Agentes](agents.md) |
| **Automation** | Una tarea que vuelve por sí sola, por ejemplo un informe cada lunes a las 07:00. | Pestaña **Automations**, consulta [Automatizaciones](automations.md) |
| **Approval** | El asistente pregunta antes de cambiar nada. Tú eliges hasta dónde puede actuar. | **Settings** → **Assistant**, consulta [Aprobaciones y niveles de acceso](approvals.md) |
| **Knowledge graph** | Un mapa de las partes, contratos y fechas que se relacionan entre documentos. Opcional. | Pestaña **Graph** de una base de conocimiento, consulta [Grafo de conocimiento](knowledge-graph.md) |
| **Industry template** | Tres bases de conocimiento y tres agentes listos para tu sector. Hay nueve sectores disponibles. | **Settings** → **Organisation**, consulta [Plantillas sectoriales](industry-templates/README.md) |

## Qué puedes hacer con él

* **Preguntar con frases completas.** Por ejemplo: «¿Qué plazo de pago y qué período de preaviso se aplican al contrato de suministro LV-2607-9239?» Obtienes el valor y el documento del que se leyó.
* **Trabajar con la versión vigente.** Si un documento existe en dos versiones, el asistente proporciona el valor de la más reciente e indica qué versión sustituye. Si dos documentos se contradicen, muestra ambos valores con sus fuentes en lugar de elegir uno.
* **Recibir «no está en los documentos» en lugar de una cifra inventada.** Si la información no está en los documentos cargados, el asistente lo indica. Es una respuesta útil: falta el documento.
* **Leer escaneos y fotos de documentos.** Los PDF escaneados se leen mediante reconocimiento de texto y después se pueden buscar y consultar.
* **Preguntar en tu idioma.** En nuestras pruebas, la respuesta siguió el idioma de la pregunta (se probaron alemán, inglés y francés), incluso cuando el documento estaba escrito en otro idioma.
* **Describir un agente en una frase.** Company Brain propone las bases de conocimiento y las instrucciones. Consulta [Agentes](agents.md).
* **Dejar que una pregunta se ejecute según un calendario.** Consulta [Automatizaciones](automations.md).
* **Empezar con una plantilla sectorial.** Un administrador activa una plantilla para uno de nueve sectores y obtiene bases de conocimiento y agentes listos para usar. Consulta [Plantillas sectoriales](industry-templates/README.md).

## Cómo funciona en cuatro pasos

1. **Un administrador activa Company Brain** para tu organización y, si se desea, una plantilla sectorial. Consulta [Administración](administration.md).
2. **Cargas documentos** en una base de conocimiento (PDF, PDF escaneados, Word, Excel, Markdown, texto, fotos).
3. **Haces una pregunta en el chat** y eliges un agente. Consulta [Chat con fuentes](chat-with-sources.md).
4. **Abres la fuente** debajo de la respuesta y confirmas el valor en el documento.

Cuando una pregunta merece repetirse, crea un agente para ella y una automatización que la ejecute según un calendario.

## Qué no es

Company Brain es una **herramienta de investigación con fuentes**. No sustituye la comprobación del original ni decide por ti.

* No ofrece **asesoramiento jurídico** ni toma decisiones de aprobación, pago o cumplimiento.
* No es **un archivo**. Tu archivo o sistema de gestión documental sigue siendo el lugar de los originales.
* No **sustituye los informes y paneles de DocBits**. Los totales, listas y filtros de muchos documentos («todas las facturas abiertas por encima de 10.000 EUR») proceden del panel de DocBits y de los campos extraídos.
* No es **un sistema validado**. En ámbitos regulados, como las ciencias de la vida, utilízalo solo como ayuda de consulta.

Lee [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md) antes de confiar en él para decisiones importantes.

## En esta sección

| Página | Para qué sirve |
| --- | --- |
| [¿Qué es la base de conocimiento de DocBits?](what-is-the-knowledge-base.md) | Entender la base de conocimiento como una estantería para tus documentos |
| [Configurar una base de conocimiento](set-up-a-knowledge-base.md) | Elegir tipo, indexación, descripción y tipo de documento al crear una base de conocimiento |
| [Chat con fuentes](chat-with-sources.md) | Hacer una pregunta, elegir un agente, abrir la fuente y leer lo que muestra cada respuesta |
| [Agentes](agents.md) | Elegir un agente integrado, describir un agente nuevo en una frase o dejar que varios agentes compartan una tarea |
| [Automatizaciones](automations.md) | Ejecutar una pregunta según un calendario y leer el resultado |
| [Aprobaciones y niveles de acceso](approvals.md) | Decidir hasta dónde puede actuar el asistente y aprobar o rechazar sus cambios |
| [Grafo de conocimiento](knowledge-graph.md) | Activar el mapa de partes, contratos y fechas y hacer preguntas entre documentos |
| [Plantillas sectoriales](industry-templates/README.md) | Ver qué ofrece la plantilla de tu sector, con preguntas de ejemplo |
| [Créditos y facturación](credits-and-billing.md) | Ver cómo consume créditos la importación de documentos |
| [Administración](administration.md) | Administradores: activar Company Brain, plantillas, funciones y suborganizaciones |
| [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) | Saber dónde hacer clic para cada tarea |
| [Elegir el agente adecuado](choose-the-right-agent.md) | Comprender los agentes integrados y elegir el adecuado para tu pregunta |
| [Revisar los tipos de conexión](review-connection-types.md) | Aprobar, modificar o rechazar los tipos de conexión que el asistente propone para el grafo de conocimiento, y deshacer cada decisión |
| [Elegir de dónde procede una conexión](set-connection-source.md) | Permitir un tipo de conexión o un tipo de elemento solo desde determinadas fuentes |
| [Solicitar en el chat una explicación de las diferencias en unidades de medida](uom-reconcile.md) | Preguntar por qué la cantidad, la unidad o el precio de una factura difieren del pedido, la recepción y el conocimiento de embarque |
| [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](invoice-processing-times.md) | Preguntar por qué una factura se pagó tarde y leer la respuesta con los días de cada etapa |
| [Configurar los tiempos de procesamiento de facturas](invoice-processing-times-setup.md) | Administradores: activar la función por organización y comprobarla |
| [Configurar la conciliación de unidades de medida](uom-reconcile-setup.md) | Administradores: activar la función por organización y comprobar los datos maestros y las tolerancias |
| [Bases de conocimiento: qué se lee y cómo preguntar](knowledge-bases-and-search.md) | Saber qué lee DocBits de un documento y cómo pedir un número exacto |
| [Solución de problemas](troubleshooting.md) | Buscar un síntoma y la acción que ayuda a resolverlo |
| [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md) | Comprender los límites y lo que se ha probado |
| [Modelos, límites y glosario](models-limits-glossary.md) | Ver qué tipos de modelos se utilizan, dónde se almacena el grafo de conocimiento, sus límites y los términos empleados |
| [Usar la búsqueda web en el asistente](web-search-use.md) | Usuarios: hacer preguntas que requieran información pública y conocer los límites |
| [Activar y controlar la búsqueda web](web-search-admin.md) | Administradores: activar la búsqueda web opcional y comprender la protección de datos y los límites |

{% hint style="warning" %}
Los documentos de demostración con los que realizamos las pruebas son breves y están limpios. Prueba un piloto con algunos de tus propios documentos, sobre todo contratos largos, notas manuscritas o copias de mala calidad. Contrasta las respuestas con los originales.
{% endhint %}

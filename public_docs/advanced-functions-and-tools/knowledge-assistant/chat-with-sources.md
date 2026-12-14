# Chat con fuentes

[¿Qué agente se adapta a mi pregunta?](choose-the-right-agent.md)

En **Chat** haces una pregunta con tus propias palabras y Company Brain responde a partir de los documentos de tus bases de conocimiento. Cada respuesta que procede de un documento muestra una referencia de fuente. Un clic abre el documento junto a la respuesta.

{% hint style="info" %}
Todos los ejemplos de esta página utilizan **datos de demostración inventados**: empresas, números de documento y valores ficticios.
{% endhint %}

## Hacer una pregunta

1. Abre **Company Brain** → **Chat**.
2. Elige un agente con el botón situado debajo del campo de entrada. **Standard** es el predeterminado.
3. Escribe la pregunta en **Haz una pregunta o describe una tarea...** y envíala.

<figure><img src="../../.gitbook/assets/cb-agent-picker-es.png" alt="Entrada del chat con la selección de agente abierta: los agentes integrados Standard, Thorough, Preguntas al wiki y Analista de datos DocBits, y después los agentes personalizados"><figcaption><p>La selección de agente debajo del campo de entrada. Primero van los agentes integrados y después tus agentes personalizados.</p></figcaption></figure>

Debajo del campo de entrada encuentras además:

* **Clip:** adjunta un archivo a la pregunta.
* **@:** elige una o varias bases de conocimiento para esta pregunta. Aparecen como chips encima del campo de entrada. Sin elección se aplica la configuración del agente seleccionado.
* **Modelo:** muestra el modelo que usa el agente, por ejemplo **DocBits Fast**.

Sé preciso. Usa el número de documento si lo tienes. Si preguntas por un número que no existe, el asistente responde «no está en los documentos» en lugar de dar el valor de un número parecido.

## Standard o Thorough

| Modo | Qué hace | Úsalo para |
| --- | --- | --- |
| **Standard** | Una respuesta rápida a partir de tus documentos. | Valores sueltos y preguntas claras. |
| **Thorough** | Busca en varios pasos y comprueba las fuentes. | Comparaciones, contradicciones y preguntas que necesitan varios documentos. |

Los demás agentes integrados y los agentes de tus plantillas sectoriales se describen en [Elegir el agente adecuado](choose-the-right-agent.md) y en [Agentes](agents.md).

## Leer la respuesta y abrir la fuente

Una respuesta indica cuántas llamadas a herramientas necesitó el agente y cuánto tardó, por ejemplo «2 llamada(s) a la herramienta · 5s». El texto nombra el documento y el lugar donde figura el valor. Debajo, un chip de fuente lleva el nombre del archivo.

<figure><img src="../../.gitbook/assets/cb-chat-answer-es.png" alt="Respuesta del chat sobre el peso bruto de un envío con un chip de fuente debajo del texto y la base de conocimiento elegida encima de la pregunta"><figcaption><p>Una respuesta con su chip de fuente. Encima se muestra la base de conocimiento de la pregunta.</p></figcaption></figure>

Haz clic en el chip de fuente. La vista previa se abre a la derecha y muestra el documento con la página donde se encontró la respuesta. En [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md#ask-a-question-and-open-the-source) verás cómo se comporta cada tipo de archivo en la vista previa.

* Si falta un valor en tus documentos, la respuesta dice «no está en los documentos». Las referencias de fuente que aparecen junto a ella enumeran documentos que el agente comprobó. No son una prueba de un valor.
* Si un documento existe en dos versiones, la respuesta da el valor más reciente y nombra la versión que sustituye.
* Si dos documentos se contradicen, la respuesta nombra ambos valores con sus fuentes.

## Historial de chats

La lista de la izquierda conserva tus conversaciones. Usa **Nuevo chat** para una conversación vacía y **Buscar chats** para encontrar una anterior. Abre una conversación para volver a leer las respuestas y las fuentes. Los ajustes **Chat history** y **Memory**, en **Ajustes**, controlan qué se conserva.

## Pedir al asistente que cambie algo

El asistente no solo responde: también puede crear un agente, configurar una automatización o rellenar un formulario. Antes de cambiar nada te pregunta, salvo que hayas elegido otro nivel de acceso. Consulta [Aprobaciones y niveles de acceso](approvals.md).

## Límites

* La respuesta es una ayuda de investigación. Abre la fuente antes de actuar con un valor.
* Un agente responde solo a partir de las bases de conocimiento que puede usar. Una pregunta sobre un tema que no está en ellas recibe «no está en los documentos».
* Los totales y filtros de muchos documentos («todas las facturas abiertas por encima de 10.000 EUR») proceden del panel de DocBits, no del Chat.

Consulta [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md) y [Solución de problemas](troubleshooting.md).

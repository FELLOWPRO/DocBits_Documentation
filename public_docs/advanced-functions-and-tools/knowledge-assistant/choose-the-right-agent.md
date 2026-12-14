# Elegir el agente adecuado

En **Chat** eliges un **agente** debajo del campo de entrada. El agente decide cómo se responde tu pregunta: con una consulta rápida a tus documentos o en varios pasos con herramientas. Esta página explica los cinco agentes integrados y cuándo usar cada uno. Al final se tratan los agentes de las plantillas sectoriales.

{% hint style="info" %}
Hemos probado en detalle los asistentes de las plantillas sectoriales. No hemos probado de forma sistemática los cinco agentes integrados. Sus descripciones siguen cómo están configurados. Comprueba la respuesta con su fuente, uses el agente que uses.
{% endhint %}

## Los cinco agentes integrados

| Agente | Úsalo para | Cómo funciona | Velocidad y coste (aprox.) | Requiere | Límites |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (predeterminado) | Una pregunta sobre uno o varios documentos: un valor, una cláusula, una fecha. | Busca los mejores pasajes en tus bases de conocimiento y responde a partir de ellos en una sola pasada. Reformula antes la pregunta para encontrar más. | Normalmente el agente más rápido. | Documentos en una base de conocimiento. | Una sola pasada: no planifica ni compara paso a paso. Abre la fuente para comprobar el valor. |
| **Smart Reasoning** | Una pregunta que requiere varios pasos: comparar documentos, continuar a partir de un primer resultado, leer un documento completo. | Trabaja en bucle: piensa, busca, lee documentos y repite hasta poder responder. También puede consultar el grafo de conocimiento y hacerte una pregunta. | Por lo general más lento que Quick Answer, porque trabaja en varios pasos y llama al modelo más de una vez. | Documentos en una base de conocimiento. | Puede tardar más y usar más pasos de los que la pregunta necesita. Para una consulta sencilla usa Quick Answer. |
| **Wiki Questioner** | Preguntas sobre una base de conocimiento que tiene un **Wiki**: páginas de resumen generadas y enlazadas de tus documentos. | Busca y lee las páginas del Wiki y sigue los enlaces. Para citas exactas abre el documento original. | En varios pasos, como Smart Reasoning. | Una base de conocimiento con la indexación «Wiki». | En una base de conocimiento sin Wiki no tiene nada que buscar, como ocurre en las plantillas sectoriales. |
| **DocBits Data Analyst** | Cifras de una hoja de cálculo: totales, promedios, proporciones, recuentos en un documento **CSV o Excel**. | Lee la estructura de la tabla y después calcula con consultas SQL de solo lectura en lugar de estimar. Indica sus supuestos y comprueba que los totales cuadran. | En varios pasos; el cálculo lo hace una consulta, no el modelo. | Un documento CSV o Excel en una base de conocimiento. | Solo funciona con archivos CSV y Excel. No sustituye al panel de DocBits. |
| **Knowledge Graph Expert** | Preguntas sobre **relaciones entre documentos**: qué contratos tiene una parte, quién es avalista, qué filiales intervienen. | Busca la entidad en el grafo de conocimiento y después comprueba cada nombre, número y fecha con los pasajes de origen. Si el grafo no da nada, recurre a una búsqueda de texto. | En varios pasos. | Una base de conocimiento con un **grafo de conocimiento**. | Solo es tan bueno como el grafo. Sin grafo es una búsqueda de texto. No ofrece asesoramiento jurídico. |

## ¿Qué agente debo usar?

1. **¿Es una pregunta sobre un valor, una cláusula o una fecha de tus documentos?** Usa **Quick Answer**.
2. **¿La respuesta requiere varios pasos, por ejemplo comparar dos versiones o seguir una referencia?** Usa **Smart Reasoning** o un asistente de la plantilla de tu sector.
3. **¿Los datos son una tabla CSV o Excel y necesitas cifras calculadas?** Usa **DocBits Data Analyst**.
4. **¿Tu base de conocimiento tiene un Wiki y quieres una visión general o contexto enlazado?** Usa **Wiki Questioner**.
5. **¿Preguntas cómo se relacionan personas, empresas y contratos entre documentos, y la base de conocimiento tiene un grafo de conocimiento?** Usa **Knowledge Graph Expert**.

Si no estás seguro, empieza con **Quick Answer** o con el asistente de tu plantilla, y abre la fuente.

## Agentes de las plantillas sectoriales

Los **Custom Agents** de la lista son los agentes de tus plantillas sectoriales (consulta [Plantillas sectoriales](industry-templates/README.md)). Están preparados para los documentos de un sector: cada uno tiene instrucciones fijas y trabaja con las bases de conocimiento de su plantilla. Todos trabajan en varios pasos y usan la búsqueda, la lectura de documentos y el listado de documentos; algunos también pueden hacerte una pregunta. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Al elegir uno, sus bases de conocimiento aparecen como chips encima del campo de entrada. Para preguntas sobre los documentos de tu sector, elige el agente correspondiente en lugar de un agente integrado.

## Elegir las bases de conocimiento

Los agentes integrados están configurados para buscar en todas las bases de conocimiento que puedes leer. Los chips encima del campo de entrada muestran qué bases de conocimiento se usan; puedes quitar una con su **×** para acotar la búsqueda. Menos bases de conocimiento, pero adecuadas, dan respuestas más precisas.

## Wiki y grafo de conocimiento: qué esperar

Los dos agentes especializados solo ayudan en bases de conocimiento que tienen el índice correspondiente. Ocho de las nueve plantillas sectoriales usan la búsqueda de documentos estándar («RAG Search») y no tienen ni Wiki ni grafo de conocimiento. La plantilla **Jurídico y contratos** construye un grafo de conocimiento en su base de conocimiento **Contratos y adendas** (consulta [Jurídico y contratos](industry-templates/legal-and-contracts.md)). La opción Wiki y el ajuste del grafo de conocimiento se ofrecen en los ajustes de la base de conocimiento, y ambos agentes aparecen en la lista de agentes. Hemos probado el Wiki y el grafo de conocimiento en bases de conocimiento de demostración aparte, no de extremo a extremo en las plantillas sectoriales. <!-- docbitsEmbed.ts 187-243: wiki not hidden; graph shown only when the backend reports the graph capability -->
## ¿Qué está habilitado en su entorno?

En Ajustes, Organización, Funciones ve el estado. Activo significa que la organización permite la función. Con Desactivado, revise los requisitos previos. Aún no disponible significa que no puede activar la función aquí por ahora.

En nuestro entorno de prueba, los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales aún no estaban disponibles. La visualización de un interruptor por sí sola no prueba una conexión utilizable.

[Administración](administration.md) · [Cómo trabajar con varios agentes](multi-agent.md)

## Cómo reconocer un agente en la lista

Guíate por el **nombre**; es el mismo en la lista y debajo del campo de entrada. Los iconos ayudan solo un poco: Wiki Questioner, DocBits Data Analyst y Knowledge Graph Expert muestran una pequeña imagen (libros, gráfico de barras, red). Quick Answer y Smart Reasoning muestran un símbolo sencillo. Los agentes personalizados de las plantillas sectoriales muestran un icono de color con la primera letra de su nombre.

Consulta también: [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md#ask-a-question-and-open-the-source) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).

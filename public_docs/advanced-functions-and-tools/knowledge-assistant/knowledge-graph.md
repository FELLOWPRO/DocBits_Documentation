# Grafo de conocimiento: qué hace y cuándo activarlo

[Activar el grafo de conocimiento](choose-the-right-agent/knowledge-graph-expert.md)

Un **grafo de conocimiento** es un mapa de las cosas que aparecen en tus documentos y de cómo se conectan. Mientras lee un documento, Company Brain puede identificar **entidades** (empresas, personas, contratos, pedidos, productos) y las **conexiones** entre ellas, por ejemplo «el proveedor emite una factura» o «la empresa es avalista del contrato». Cuando haces una pregunta, el asistente puede seguir estas conexiones para encontrar pasajes relacionados en otros documentos a los que una simple búsqueda de texto no llegaría.

El interruptor se llama **Enable Entity-Relationship Extraction** en los ajustes de una base de conocimiento. Esta página explica qué hace, qué cuesta y cómo usar el resultado.

{% hint style="info" %}
Todos los ejemplos de esta página utilizan **datos de demostración inventados**: empresas, números de contrato y personas ficticios. No son datos de clientes.
{% endhint %}

## Cuándo ayuda

Conviene activar el grafo cuando tus preguntas tratan de **relaciones entre documentos**:

* ¿Qué contratos tiene una parte y quién es avalista de ellos?
* ¿Qué filiales intervienen en un acuerdo?
* ¿Qué informes se refieren a esta carta de porte?

Ayuda poco en preguntas que piden un solo valor de un solo documento («¿Cuál es el plazo de preaviso del contrato LV-2607-9239?»). La búsqueda normal las responde sin grafo, más rápido y con menos esfuerzo. Tampoco es un informe: los totales y filtros de muchos documentos («todas las facturas abiertas por encima de 10.000 EUR») siguen procediendo del panel de DocBits.

{% hint style="warning" %}
**El grafo cuesta tiempo y capacidad del modelo.** Con el grafo activado, Company Brain hace una llamada adicional al modelo por cada pasaje de texto que lee. Importar documentos tarda más y consume más de tu cuota de modelo. Actívalo en las bases de conocimiento donde importan las conexiones, no en todas.
{% endhint %}

## Dos interruptores, dos personas

Dos ajustes tienen que estar activados para que una base de conocimiento construya un grafo:

| Ajuste | Quién | Dónde |
| --- | --- | --- |
| **Knowledge graph** (función para toda la organización) | Administrador | **Company Brain** → **Ajustes** → **Organisation** → **Functions**. Desactivado de forma predeterminada. Consulta [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md#switch-on-company-brain-administrator). |
| **Enable Entity-Relationship Extraction** (por base de conocimiento) | Cualquier persona que pueda editar la base de conocimiento | Base de conocimiento > **ajustes** (símbolo de engranaje) > **Knowledge Graph** |

Si falta la sección **Knowledge Graph** en los ajustes de una base de conocimiento, la función está desactivada para tu organización o no hay almacenamiento de grafos disponible. Pregunta a tu administrador.

## Activarlo para una base de conocimiento

1. Abre la base de conocimiento y elige sus **ajustes** (símbolo de engranaje junto a las pestañas **Documents** y **Graph**).
2. Abre **Knowledge Graph**.
3. Activa **Enable Entity-Relationship Extraction**.
4. Guarda.

Cuando está activado aparecen más ajustes:

| Ajuste | Qué hace |
| --- | --- |
| **Find new connection types automatically** | El asistente propone también tipos de conexión que nadie había enumerado antes. Las propuestas quedan ocultas hasta que las apruebes. Consulta [Revisar los tipos de conexión](review-connection-types.md). |
| **Additional Extraction Instructions** | Dile al asistente qué buscar, con tus propias palabras, hasta 4000 caracteres. Por ejemplo: «Céntrate en las partes del contrato, los importes, las fechas de prestación y las responsabilidades.» El asistente sigue devolviendo su resultado en el formato fijo, así que tu texto no puede romper la extracción. |
| **Relationship Types** | Los tipos de conexión que buscar, por ejemplo `works_at` o `issues`. Introdúcelos tú o deja que el asistente sugiera algunos. |
| **Sample Text** | Un texto breve tuyo para probar los ajustes. **Start Extraction** muestra las entidades y conexiones que el asistente encuentra en él. Úsalo para comprobar tus instrucciones antes de leer muchos documentos. |

Al **desactivar** la extracción se borran el texto de muestra y la lista de tipos de relación. Tus instrucciones adicionales se conservan para la próxima vez.

## Qué pasa con los documentos que ya existen

El ajuste se aplica a los documentos que se leen **a partir de ahora**. Cuando lo cambias en una base de conocimiento que ya contiene documentos, DocBits pregunta si debe **reconstruir el índice**: vuelve a leer todos los documentos existentes con el nuevo ajuste. Elige **Confirm** para empezar o **Cancel** para dejar los documentos como están. Si cancelas, puedes iniciar la reconstrucción más tarde desde **Data Sources**.

Una reconstrucción vuelve a leer cada documento. Con muchos documentos tarda un poco y consume capacidad del modelo igual que la primera importación.

{% hint style="info" %}
La **Estrategia de indexación** con sus opciones **Búsqueda RAG** y **Base de conocimientos Wiki** no se puede cambiar cuando una base de conocimiento ya contiene documentos, porque habría que indexarlos todos de nuevo. El grafo de conocimiento es un ajuste aparte y ofrece la reconstrucción descrita arriba.
{% endhint %}

## Usar el resultado

* **Pestaña Graph.** Abre la pestaña **Graph** de la base de conocimiento para ver las entidades y sus conexiones como una imagen.
* **Chat.** La búsqueda sigue las conexiones automáticamente. Para preguntas sobre relaciones, elige el agente **Experto en grafo de conocimiento**. Busca la entidad en el grafo y después comprueba cada nombre, número y fecha con los pasajes originales. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).
* **Revisión.** Comprueba los tipos de conexión propuestos y las fuentes de las conexiones como se describe en [Revisar los tipos de conexión](review-connection-types.md) y [Elegir de dónde procede una conexión](set-connection-source.md).

## No lo confundas con el grafo del Wiki

El **Wiki** de una base de conocimiento tiene su propia imagen que muestra qué páginas del Wiki se refieren entre sí. Es un mapa de enlaces entre páginas. El grafo de conocimiento de esta página muestra entidades y conexiones que el asistente **encontró en tus documentos**. Ambos no dependen el uno del otro.

## Límites

* El grafo solo es tan bueno como la extracción. El asistente puede pasar por alto una conexión o nombrar una entidad de forma distinta en dos documentos. Comprueba siempre el pasaje de origen antes de fiarte de una conexión.
* Sin grafo, **Experto en grafo de conocimiento** recurre a una búsqueda de texto y lo indica.
* El grafo no ofrece asesoramiento jurídico ni toma decisiones de aprobación, pago o cumplimiento.

## Preguntas típicas

| Pregunta | Respuesta |
| --- | --- |
| No veo **Knowledge Graph** en los ajustes. | La función **Knowledge graph** está desactivada para tu organización o no hay almacenamiento de grafos disponible. Pregunta a tu administrador. |
| Lo activé, pero la pestaña Graph está vacía. | El ajuste se aplica a los documentos que se leen a partir de ahora. Carga documentos nuevos o acepta la reconstrucción de los existentes. Espera a que el estado de los documentos sea **Completed**. |
| ¿Por qué ahora la importación es más lenta? | El asistente hace una llamada adicional al modelo por cada pasaje de texto. Desactiva la extracción en las bases de conocimiento en las que no necesites conexiones. |
| ¿Puedo cambiar después **Búsqueda RAG** o **Base de conocimientos Wiki**? | No cuando la base de conocimiento ya contiene documentos. Crea una base de conocimiento nueva o vacía antes la existente. |
| ¿Sustituye el grafo al panel? | No. Los totales y filtros de muchos documentos proceden del panel de DocBits. |

Consulta también [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Modelos, límites y glosario](models-limits-glossary.md).

# Grafo de conocimiento: qué hace y cuándo activarlo

Un **grafo de conocimiento** es un mapa de los elementos que aparecen en tus documentos y de cómo están conectados. Mientras Company Brain lee un documento, puede identificar **entidades** (empresas, personas, contratos, pedidos, productos) y las **conexiones** entre ellas, por ejemplo «el proveedor emite la factura» o «la empresa es avalista del contrato». Cuando haces una pregunta, el asistente puede seguir estas conexiones para encontrar pasajes relacionados en otros documentos a los que una búsqueda de texto simple no llegaría.

El interruptor se llama **Habilitar la extracción de entidades y relaciones** (en inglés, **Enable Entity-Relationship Extraction**) y se encuentra en los ajustes de una base de conocimiento. Esta página explica qué hace, qué cuesta y cómo usar el resultado.

{% hint style="info" %}
Todos los ejemplos de esta página utilizan **datos de demostración inventados**: empresas, números de contrato y personas ficticios. No son datos de clientes.
{% endhint %}

## Cuándo ayuda

Conviene activar el grafo cuando tus preguntas tratan de **relaciones entre documentos**:

* ¿Qué contratos tiene una parte y quién es avalista de ellos?
* ¿Qué filiales intervienen en un acuerdo?
* ¿Qué informes se refieren a esta carta de porte?

Ayuda poco en preguntas que piden un solo valor de un solo documento («¿Cuál es el plazo de preaviso del contrato LV-2607-9239?»). La búsqueda normal las responde sin grafo, más rápido y con menos esfuerzo. Tampoco es un informe: los totales y los filtros sobre muchos documentos («todas las facturas abiertas por encima de EUR 10.000») siguen procediendo del panel de DocBits.

{% hint style="warning" %}
**El grafo cuesta tiempo y capacidad del modelo.** Con el grafo activado, Company Brain realiza una llamada adicional al modelo por cada pasaje de texto que lee. La importación de documentos tarda más y consume más de tu cuota del modelo. Actívalo en las bases de conocimiento en las que las conexiones importan, no en todas.
{% endhint %}

## Dos interruptores, dos personas

Dos ajustes deben estar activados antes de que una base de conocimiento construya un grafo:

| Ajuste | Quién | Dónde |
| --- | --- | --- |
| **Knowledge graph** (función para toda la organización) | Administrador | **Settings** → **Module** → **Document Integration**, tarjeta **Company Brain**, **Functions**. Desactivado de forma predeterminada. Consulta [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md#switch-on-company-brain-administrator). |
| **Habilitar la extracción de entidades y relaciones** (por base de conocimiento) | Cualquier persona que pueda editar la base de conocimiento | Base de conocimiento > **configuración** (símbolo de engranaje) > **Knowledge Graph** |

Si falta la sección **Knowledge Graph** en los ajustes de una base de conocimiento, la función está desactivada para tu organización o no hay almacenamiento de grafos disponible. Consulta a tu administrador.

## Activarlo en una base de conocimiento

1. Abre la base de conocimiento y elige su **configuración** (símbolo de engranaje junto a las pestañas **Documents** y **Graph**).
2. Abre **Knowledge Graph**.
3. Activa **Habilitar la extracción de entidades y relaciones**.
4. Guarda.

Cuando está activado, aparecen más ajustes:

| Ajuste | Qué hace |
| --- | --- |
| **Find new connection types automatically** | El asistente propone también tipos de conexión que nadie había indicado de antemano. Las propuestas permanecen ocultas hasta que las apruebes. Consulta [Revisar los tipos de conexión](review-connection-types.md). |
| **Instrucciones de extracción adicionales** | Indica al asistente qué debe buscar, con tus propias palabras, hasta 4000 caracteres. Por ejemplo: «Céntrate en las partes contratantes, los importes, las fechas de ejecución y las responsabilidades». El asistente sigue devolviendo su resultado en el formato fijo, de modo que tu texto no puede romper la extracción. |
| **Tipos de relaciones** | Las clases de conexiones que se buscan, por ejemplo `works_at` o `issues`. Introdúcelas tú mismo o deja que el asistente sugiera algunas. |
| **Texto de ejemplo** | Un texto breve propio para probar los ajustes. **Iniciar extracción** muestra las entidades y las conexiones que el asistente encuentra en él. Úsalo para comprobar tus instrucciones antes de leer muchos documentos. |

Al **desactivar** la extracción se borran el texto de ejemplo y la lista de tipos de relaciones. Tus instrucciones adicionales se conservan para la próxima vez.

## Qué ocurre con los documentos que ya existen

El ajuste se aplica a los documentos que se lean **a partir de ahora**. Cuando lo cambias en una base de conocimiento que ya contiene documentos, DocBits pregunta si se debe **reconstruir el índice** (**Reconstruir índice**): lee de nuevo todos los documentos existentes con el nuevo ajuste. Elige **Confirm** para iniciarlo o **Cancel** para dejar los documentos como están. Si cancelas, puedes iniciar la reconstrucción más tarde desde **Fuentes de datos**.

Una reconstrucción lee de nuevo cada documento. Con muchos documentos tarda un tiempo y consume capacidad del modelo igual que la primera importación.

{% hint style="info" %}
La **Estrategia de indexación** con sus opciones **Búsqueda RAG** y **Base de conocimientos Wiki** no se puede cambiar una vez que la base de conocimiento contiene documentos, porque habría que indexar de nuevo todos los documentos. El grafo de conocimiento es un ajuste aparte y ofrece la reconstrucción descrita arriba.
{% endhint %}

## Usar el resultado

* **Pestaña Graph.** Abre la pestaña **Graph** de la base de conocimiento para ver las entidades y sus conexiones en una imagen.
* **Chat.** La búsqueda sigue las conexiones automáticamente. Para preguntas sobre relaciones, elige el agente **Knowledge Graph Expert**. Busca la entidad en el grafo y después comprueba cada nombre, número y fecha con los pasajes de origen. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).
* **Revisión.** Comprueba los tipos de conexión propuestos y las fuentes de las conexiones como se describe en [Revisar los tipos de conexión](review-connection-types.md) y [Elegir de dónde procede una conexión](set-connection-source.md).

## No lo confundas con el grafo de la Wiki

La **Wiki** de una base de conocimiento tiene su propia imagen, que muestra qué páginas de la Wiki se refieren entre sí. Es un mapa de enlaces entre páginas. El grafo de conocimiento de esta página muestra entidades y conexiones que el asistente **ha encontrado en tus documentos**. Ambos no dependen el uno del otro.

## Límites

* El grafo solo es tan bueno como la extracción. El asistente puede pasar por alto una conexión o nombrar una entidad de forma distinta en dos documentos. Comprueba siempre el pasaje de origen antes de fiarte de una conexión.
* Sin grafo, **Knowledge Graph Expert** recurre a una búsqueda de texto y lo indica.
* El grafo no ofrece asesoramiento jurídico y no toma decisiones de aprobación, pago ni cumplimiento normativo.

## Preguntas frecuentes

| Pregunta | Respuesta |
| --- | --- |
| No veo **Knowledge Graph** en los ajustes. | La función **Knowledge graph** está desactivada para tu organización o no hay almacenamiento de grafos disponible. Consulta a tu administrador. |
| Lo he activado, pero la pestaña Graph está vacía. | El ajuste se aplica a los documentos que se lean a partir de ahora. Carga documentos nuevos o acepta la reconstrucción de los existentes. Espera a que el estado de los documentos sea **Completed**. |
| ¿Por qué la importación es ahora más lenta? | El asistente realiza una llamada adicional al modelo por cada pasaje de texto. Desactiva la extracción en las bases de conocimiento en las que no necesites conexiones. |
| ¿Puedo cambiar más tarde **Búsqueda RAG** o **Base de conocimientos Wiki**? | No, una vez que la base de conocimiento contiene documentos. Crea una base de conocimiento nueva o vacía primero la existente. |
| ¿Sustituye el grafo al panel? | No. Los totales y los filtros sobre muchos documentos proceden del panel de DocBits. |

Consulta también [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Modelos, límites y glosario](models-limits-glossary.md).

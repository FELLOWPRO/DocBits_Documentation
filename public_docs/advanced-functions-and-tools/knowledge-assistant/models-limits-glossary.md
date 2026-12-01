# Modelos, límites y glosario

Esta página explica qué utiliza Knowledge Assistant para leer, buscar y responder, qué no puede hacer el grafo de conocimiento y cuáles son los términos que se usan en esta sección.

## Qué utiliza

Knowledge Assistant trabaja con modelos de distintos cometidos. La plataforma los proporciona.

| Cometido | Qué hace |
| --- | --- |
| **Modelo de embeddings** | Convierte el texto en números para que se puedan encontrar pasajes similares. Se usa al leer los documentos y al hacer una pregunta |
| **Modelo de reranking** | Ordena los pasajes encontrados según lo bien que responden a la pregunta |
| **Modelo de chat** | Redacta la respuesta. También lee documentos para proponer los tipos de conexión del grafo de conocimiento |
| **Modelo de visión** | Lee fotos e imágenes en los documentos |

Las preguntas sobre el lugar de procesamiento, el modelo de lenguaje utilizado y los contratos de encargo de tratamiento de datos se responden para tu entorno, de forma vinculante, en tu oferta. Esta documentación no hace ninguna afirmación al respecto.

## Dónde se almacena el grafo de conocimiento

Las conexiones del grafo de conocimiento se almacenan en el mismo sistema de búsqueda que tus documentos (OpenSearch). La revisión de los tipos de conexión ([Revisar los tipos de conexión](review-connection-types.md)) y las fuentes ([Elegir de dónde procede una conexión](set-connection-source.md)) funcionan con este almacenamiento. Si una base de conocimiento utiliza otro almacenamiento de grafos, no se ofrece la revisión.

## Límites

* **Ocultos hasta su aprobación.** Con **Find new connection types automatically** activado, los nuevos tipos de conexión no aparecen en la búsqueda ni en el chat hasta que alguien los apruebe.
* **Solo documentos nuevos.** Activar el ajuste y guardar una regla de fuente se aplican a los documentos que se lean después. Las conexiones existentes no cambian.
* **Una fuente por documento.** Un documento cuenta como documento, documento de DocBits, tabla o página wiki, nunca como dos a la vez.
* **Las propuestas dependen del modelo.** Qué tipos de conexión se proponen depende del modelo de lenguaje y de tus documentos. Los nombres pueden variar de un documento a otro («emite», «emitió»). Usa **It is the same as …** para fusionarlos.
* **Las reglas por tipo de elemento** dependen del tipo que nombra el modelo. Son menos exactas que las reglas sobre tipos de conexión.
* **Tamaño.** La revisión muestra como máximo los 100 tipos más frecuentes por lista. La lista de tipos aprobados admite como máximo 50 tipos.
* **Quién puede decidir.** Solo las personas que pueden editar la base de conocimiento pueden revisar y decidir.

## Glosario

| Término | Significado |
| --- | --- |
| **Base de conocimiento** | Una colección de documentos sobre la que puedes hacer preguntas |
| **Grafo de conocimiento** | Las cosas encontradas en los documentos (elementos) y las conexiones entre ellas |
| **Elemento** | Una cosa del grafo, por ejemplo una empresa, una factura o un pedido |
| **Tipo de elemento** | Lo que es un elemento, por ejemplo «Pedido» o «Proveedor». Se puede usar para una regla de fuente |
| **Conexión** | Un vínculo entre dos elementos, por ejemplo «Mueller GmbH emite la factura RE-2291» |
| **Tipo de conexión** | La clase de una conexión, por ejemplo «emite» |
| **Aprobado, rechazado** | Tu decisión sobre un tipo de conexión propuesto. Los tipos rechazados están ocultos y no se vuelven a proponer |
| **Fuente** | Dónde se encontró una conexión: documento, documento de DocBits, tabla o wiki |
| **Suborganización** | Una parte de tu organización en DocBits. Las bases de conocimiento y los documentos pertenecen a suborganizaciones. Consulta [Qué puede y qué no puede hacer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | La vista de todas las suborganizaciones. Es de solo lectura y los chats siguen siendo privados. Para crear una base de conocimiento o cargar documentos, elige primero una suborganización |

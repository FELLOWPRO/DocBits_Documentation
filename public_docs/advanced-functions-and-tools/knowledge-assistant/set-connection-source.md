# Elegir de dónde procede una conexión

Un grafo de conocimiento puede obtener sus conexiones de distintos tipos de fuentes. A veces un tipo debe ser la única verdad. Ejemplo: los **pedidos** deben proceder solo de la tabla de pedidos que exporta tu departamento de compras, no de una frase de un correo electrónico ni de una factura que menciona un número de pedido. Puedes indicárselo al asistente por tipo de conexión o por tipo de elemento.

{% hint style="info" %}
Todos los ejemplos de esta página utilizan **datos de demostración inventados**. No son datos de clientes ni una promesa de resultados con tus documentos.
{% endhint %}

## Las cuatro fuentes

| Fuente | Qué es |
| --- | --- |
| **Documents** | Archivos que has cargado: PDF, Word, texto, Markdown, fotos leídas como texto |
| **DocBits documents** | Documentos que se copiaron a la base de conocimiento desde DocBits (importación o importación automática) |
| **Tables** | Archivos de Excel y CSV (xlsx, xls, csv) |
| **Wiki** | Páginas de una base de conocimiento wiki |

## Definir una regla para un tipo de conexión

1. Abre la pestaña **Graph** y después la revisión (**N suggestions to review** o **Manage connection types**).
2. Haz clic en un tipo de conexión en **To review** o **Approved**.
3. Bajo **Where may this connection come from?** haz clic en las fuentes de las que puede tomarse este tipo. Una fuente elegida aparece resaltada.
4. Haz clic en **Save source**.

Si se eligen las cuatro fuentes, el tipo **no tiene restricción**. Para guardar se necesita al menos una fuente. Una línea bajo el nombre del tipo, por ejemplo **Only Tables**, indica que hay una regla definida. Tras guardar, una línea verde nombra el tipo y ofrece **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Un tipo de conexión con la indicación Only Tables y conexiones de ejemplo, cada una con una insignia Document o Table y el nombre del archivo"><figcaption><p>Cada conexión de ejemplo muestra dónde se encontró: una insignia Document o Table y el nombre del archivo. El tipo lleva la indicación Only Tables. La captura muestra la interfaz en inglés.</p></figcaption></figure>

## La regla se aplica a las conexiones nuevas

{% hint style="warning" %}
Una regla se aplica a las conexiones encontradas **después** de guardarla. Las conexiones que ya existen se quedan como están. En la captura, el primer ejemplo, encontrado en un documento, es anterior a la regla. Para aplicar una regla a los documentos existentes, procésalos de nuevo.
{% endhint %}

Las conexiones encontradas en una fuente que la regla no permite **no se almacenan**. Los elementos que solo utilizaba una conexión de ese tipo también se omiten. Una regla se conserva cuando cambias la configuración de la base de conocimiento y la acompaña si renombras el tipo.

## Una regla para un tipo de elemento

A veces es más fácil decirlo para todo un **tipo de elemento**, por ejemplo «Pedido», que para cada tipo de conexión.

1. En la revisión, abre la sección **Source by kind of entry** (botón **Show**).
2. Escribe el tipo, por ejemplo **Pedido**.
3. Elige las fuentes y haz clic en **Save rule**.

A partir de entonces se pide al asistente que nombre el tipo de cada elemento que encuentre. Los elementos de ese tipo que proceden de una fuente que la regla no permite, y las conexiones que los afectan, se descartan. Para cambiar una regla, haz clic en su nombre en la lista, modifica las fuentes y guarda de nuevo. **Remove** elimina la regla. Se pueden guardar hasta 30 reglas por tipo de elemento.

{% hint style="warning" %}
El tipo lo nombra el modelo de lenguaje. Puede omitir un tipo o nombrarlo de otra forma, por lo que la regla no detecta todos los elementos. Comprueba el resultado después de leer documentos nuevos. Una regla sobre un tipo de conexión es más fiable que una regla sobre un tipo de elemento.
{% endhint %}

## Ejemplo práctico: pedidos solo desde la tabla

Compras exporta **Orders.csv** con las columnas número de pedido, proveedor, artículo y cantidad. Las facturas y los correos mencionan pedidos en frases como «El pedido PO-7781 se hace a Mueller GmbH».

1. Abre la revisión y el tipo de conexión **placed with**. En un documento en alemán, el asistente puede llamarlo «bestellt bei».
2. Elige solo **Tables** y haz clic en **Save source**.
3. Lee los documentos (los nuevos, o procesa de nuevo los existentes).

En nuestra prueba con datos inventados, las tres conexiones de este tipo que se encontraron después procedían de la tabla **Orders.csv**. La misma frase en las facturas y en los correos no produjo ninguna conexión de este tipo. Cada conexión de ejemplo muestra la insignia **Table** y el nombre del archivo, así que puedes comprobarlo.

## Preguntas frecuentes

| Pregunta | Respuesta |
| --- | --- |
| He guardado una regla, pero las conexiones antiguas siguen ahí. | Una regla se aplica a las conexiones nuevas. Procesa de nuevo los documentos para aplicarla. |
| Quiero quitar una restricción. | Elige todas las fuentes y guarda. |
| ¿Dónde veo de dónde procede una conexión? | En la revisión. Cada conexión de ejemplo muestra su fuente como una insignia, con el nombre del archivo. |
| ¿Faltan elementos en la imagen del grafo después de una regla? | Los elementos que solo se encontraron a través de conexiones que la regla descartó no se almacenan. Todos los demás se mantienen. |

Consulta también [Revisar los tipos de conexión](review-connection-types.md).

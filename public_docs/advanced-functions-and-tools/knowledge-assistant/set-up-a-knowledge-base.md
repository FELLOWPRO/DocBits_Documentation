# Configurar una base de conocimiento

Al crear una base de conocimiento decides cómo lee DocBits tus documentos. Esta página explica cada elección con un ejemplo, para que aciertes a la primera. Algunas elecciones no se pueden cambiar cuando la base de conocimiento ya contiene documentos.

{% hint style="info" %}
En el cuadro de diálogo **Crear base de conocimientos** ves al principio solo el nombre. Abre la fila **Advanced** para ver el tipo, la indexación, la descripción, la segmentación y los demás ajustes que siguen. Los ajustes de una base de conocimiento existente se abren con el símbolo de engranaje junto a la pestaña **Documents**.
{% endhint %}

## Paso 1: elegir el tipo

| Tipo | Elígelo cuando | Ejemplo |
| --- | --- | --- |
| **Basado en documentos** | Tienes archivos que las personas leen: contratos, políticas, manuales, albaranes. | Una carpeta de contratos de proveedores. Preguntas «¿Cuál es el plazo de preaviso del contrato con el proveedor X?» y la respuesta nombra el contrato. |
| **Preguntas frecuentes y respuestas** | Ya tienes una lista de preguntas con respuestas fijas. | La lista de tu equipo de soporte «¿Cómo restablezco mi contraseña?» con la respuesta aprobada. |

* **Basado en documentos** lee archivos completos y los divide en pasajes. Es la elección adecuada para la mayoría de las bases de conocimiento.
* **Preguntas frecuentes y respuestas** sirve para listas estructuradas de preguntas y respuestas, no para documentos normales. Una base de conocimiento de preguntas frecuentes tiene sus propios **FAQ Settings** y no ofrece los ajustes de indexación, segmentación, avanzados y de grafo que siguen.

{% hint style="warning" %}
El tipo no se puede cambiar cuando la base de conocimiento ya contiene contenido.
{% endhint %}

## Paso 2: elegir cómo se indexan los documentos

| Indexación | Qué hace | Elígela cuando |
| --- | --- | --- |
| **Búsqueda RAG** | Corta cada documento en pasajes y los hace buscables por significado y por palabra clave. | Quieres respuestas precisas a partir de pasajes concretos: «¿Qué dice la cláusula 7?» |
| **Base de conocimientos Wiki** | Construye páginas de resumen enlazadas a partir de tus documentos con ayuda del modelo de lenguaje. | Quieres una visión general y las conexiones entre temas: «¿Qué productos suministra este proveedor?» |

Puedes activar ambas.

{% hint style="warning" %}
Solo puedes cambiar la indexación mientras la base de conocimiento está vacía. Si añades documentos primero, tendrás que vaciar la base de conocimiento para cambiarla.
{% endhint %}

## Paso 3: describir la base de conocimiento

La **Descripción de la base de conocimientos** (hasta 200 caracteres) dice a las personas y a los agentes qué hay dentro. Los agentes la leen para decidir si una pregunta pertenece a esta base de conocimiento, así que una buena descripción envía cada pregunta al lugar correcto.

Una buena descripción nombra:

* el tema («Contratos de proveedores 2023 a 2026»),
* el tipo de documentos («contratos y adendas en PDF firmados»),
* para qué no sirve («sin facturas, están en la base de conocimiento Facturas»).

**Descripción generada por IA:** carga documentos, espera a que terminen sus resúmenes y usa **Generate AI description**. DocBits escribe la descripción a partir de los documentos. Nunca sobrescribe tu propio texto: con **Use as description** la copias al campo de descripción (se recorta a 200 caracteres) y guardas. La tarjeta enumera además temas y preguntas típicas, e indica cuándo se generó y a partir de cuántos documentos.

{% hint style="info" %}
Generarla requiere una suborganización. Si trabajas en la organización principal, elige primero una suborganización. En la organización principal no se puede crear ni cargar nada.
{% endhint %}

## Paso 4: elegir el tipo de documento (segmentación)

DocBits corta cada documento en pasajes (chunks). Los pasajes demasiado pequeños pierden contexto; los demasiado grandes vuelven vagas las respuestas. Los botones **Document kind** rellenan valores razonables para los casos más habituales. Después puedes seguir cambiando cada valor.

| Tipo de documento | Cómo divide | Elígelo para |
| --- | --- | --- |
| **Standard** | Elige una estrategia por documento. Los pasajes pequeños devuelven la sección que los rodea. | Documentos variados. Empieza aquí si dudas. |
| **Scans** | Divide por frases con más solapamiento, porque el texto leído de escaneos no tiene encabezados. | Cartas escaneadas, faxes, páginas fotografiadas. |
| **Long reports** | Divide en los encabezados en pasajes más grandes y devuelve la sección que los rodea. | Informes anuales, informes de auditoría, manuales con capítulos. |
| **Tables / Excel** | Mantiene juntas las tablas sin solapamiento. Los resúmenes nombran la hoja y cada columna. | Listas de precios, listas de existencias, hojas de cálculo. |
| **Contracts** | Divide en cláusulas y encabezados con solapamiento, de modo que una cláusula conserva su contexto. Alemán e inglés. | Contratos, condiciones generales, contratos marco. |
| **Custom** | Se muestra automáticamente cuando tus valores no coinciden con ningún ajuste preestablecido. DocBits nombra el más cercano. | Todo lo que hayas ajustado tú. |

En **Chunking Settings** también puedes fijar el tamaño del pasaje, el solapamiento entre pasajes, la segmentación padre-hijo y las indicaciones de idioma. **Preview chunking** te permite pegar un texto de muestra y ver cómo se dividiría, sin cargar un documento.

{% hint style="warning" %}
Comprueba tus valores después de guardar los ajustes de segmentación. En pruebas anteriores, guardar el tamaño de sección no siempre surtió efecto.
{% endhint %}

## Paso 5: ajustes avanzados

Todos son opcionales. Cambian cuánto tarda en procesarse un documento.

| Ajuste | Qué hace | Ejemplo |
| --- | --- | --- |
| **AI Question Generation** | Escribe preguntas relacionadas para cada pasaje mientras se lee el documento. Ayuda a la búsqueda a encontrar un pasaje cuando alguien pregunta con otras palabras. El procesamiento tarda más. Puedes fijar el modelo, el número de preguntas (de 1 a 10) y las instrucciones. | Instrucción: «Escribe las preguntas como las haría un comprador del departamento de compras.» |
| **Automatic Tagging** | Después de leer, elige etiquetas adecuadas entre las que ya creaste. Nunca crea ni elimina etiquetas y cuesta una llamada adicional al modelo. Puedes limitar las etiquetas por documento y omitir los documentos que ya tienen etiquetas. | Las etiquetas «Contrato», «Factura», «Oferta» se asignan automáticamente. |
| **Auto-generate knowledge base description** | Mantiene la descripción al día después de añadir, quitar o volver a resumir documentos. | Una base de conocimiento que crece cada semana. |
| **Table Metadata Instructions** | Añade contexto de negocio a los resúmenes de archivos CSV y Excel. | «Esto es una lista de precios. Los importes están en EUR y por cada 100 unidades.» |

## Paso 6: grafo de conocimiento

El **Knowledge Graph** es un ajuste aparte. Aparece en **Indexación y análisis sintáctico** solo cuando tu administrador ha activado la función **Knowledge graph** para la organización y trabajas en una suborganización. Activa **Enable Entity-Relationship Extraction** y DocBits lee el texto y encuentra las cosas que contiene (entidades, como empresas, personas o productos) y cómo se conectan (relaciones).

Ejemplo: de la frase «Müller GmbH entrega la bomba P-200 a la planta de Hamburgo», el grafo conserva *Müller GmbH*, *bomba P-200* y *Hamburgo* como entidades, con las relaciones «entrega» y «está ubicada en».

Puedes introducir los tipos de relación que buscar, añadir instrucciones como «céntrate en las partes del contrato, los importes y las fechas» y probar la extracción con un texto de muestra antes de usarla.

{% hint style="info" %}
No es lo mismo que el grafo de enlaces dentro de un Wiki. El grafo del Wiki muestra las referencias entre páginas del Wiki. El Knowledge Graph muestra entidades y relaciones extraídas de tu texto. El resultado se muestra en el [Knowledge Graph Explorer](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-es.png" alt="Pestaña Base de conocimientos con el botón Crear base de conocimientos, un aviso sobre bases de conocimiento de toda la organización y tarjetas de bases de conocimiento con su número de documentos"><figcaption><p>La pestaña Base de conocimientos.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-es.png" alt="Cuadro de diálogo Crear base de conocimientos, Información básica, con nombre, tipo Basado en documentos o Preguntas frecuentes y respuestas, estrategia de indexación Búsqueda RAG o Base de conocimientos Wiki y descripción"><figcaption><p>El cuadro de diálogo «Crear base de conocimientos».</p></figcaption></figure>

## Siguientes pasos

* [¿Qué es la base de conocimiento de DocBits?](what-is-the-knowledge-base.md)
* [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md)
* [Elegir el agente adecuado](choose-the-right-agent.md)

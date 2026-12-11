# Bases de conocimiento: qué se lee y cómo preguntar

Cuando creas una base de conocimiento **no** defines qué debe extraer el asistente. No hay lista de campos ni plantilla de extracción por base de conocimiento. El asistente lee el **texto completo** de cada documento que cargas y responde a partir de él. Esta página explica qué significa eso al crear una base de conocimiento y al hacer preguntas.

## Qué se lee automáticamente

| Contenido | Cómo se lee |
| --- | --- |
| Texto de archivos PDF, Word, Markdown y de texto | Se lee por completo y se divide en pasajes. |
| Tablas de PDF y Excel | Se leen **fila por fila**. |
| PDF escaneados y fotos | Se leen con reconocimiento de texto y después se pueden buscar como cualquier otro texto. |
| Un resumen breve por documento | Se escribe automáticamente después de leer el texto. |

Se puede preguntar por todo lo que contiene el documento, por ejemplo un número de albarán, una orden de producción o una dirección de entrega. No tienes que nombrar estos valores de antemano.

{% hint style="info" %}
Extraer **campos** como número de factura, importe o proveedor es otra función: el procesamiento de documentos de DocBits. Los totales, listas y filtros de muchos documentos proceden del panel de DocBits, no del asistente de conocimiento.
{% endhint %}

## Nombre y descripción al crear una base de conocimiento

| Campo | Qué hace |
| --- | --- |
| **Nombre** | Se muestra en la lista y en el campo de pregunta cuando seleccionas la base de conocimiento. |
| **Descripción** | Opcional. El asistente ve los primeros 240 caracteres cuando tiene que elegir entre varias bases de conocimiento. **No** cambia lo que se lee ni lo que se encuentra. |

Una descripción vacía no es un problema mientras selecciones tú mismo la base de conocimiento (véase abajo). Si tu organización tiene varias bases de conocimiento, escribe una línea que diga qué documentos contiene, por ejemplo «Albaranes y confirmaciones de pedido de Pfaudler, 2025».

## Preguntar por un número o un nombre concreto

1. **Selecciona la base de conocimiento** en el campo de pregunta (el botón **@**) para que el asistente busque solo en ella.
2. **Escribe el valor exactamente como aparece en el documento**, junto con el tipo de documento y, si lo conoces, la etiqueta. Por ejemplo: «En el albarán de Pfaudler, ¿qué orden de producción y qué número de entrega figuran? ¿Es 9353939 el número de entrega?»
3. **Abre la fuente** debajo de la respuesta y confirma el valor en el documento.

Las etiquetas de la pregunta y del documento no tienen que coincidir. Un albarán puede imprimir «Lieferungsnr.» donde tú escribes «número de entrega» o «número de documento»; nombrar el propio número es lo que más ayuda.

## Si el asistente no encuentra un valor que está en el documento

* Comprueba que el documento muestre **Completed** en la base de conocimiento. Un documento que aún se procesa todavía no se busca.
* Selecciona con **@** la base de conocimiento del documento en lugar de buscar en todas.
* Elige **Rebuild Document** para el documento, espera a que muestre **Completed** y vuelve a preguntar. Así se lee e indexa de nuevo.
* Si la respuesta sigue diciendo que no puede verificar el valor, comunica a soporte el **nombre del documento y el valor**.

Consulta también [Solución de problemas](troubleshooting.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).

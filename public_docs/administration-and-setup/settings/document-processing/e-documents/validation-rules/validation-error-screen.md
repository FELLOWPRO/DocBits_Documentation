# La pantalla de error de una factura electrónica rechazada

Busque el código en el informe y abra la línea indicada del XML. Resuelva primero los errores de lectura, ya que pueden impedir otras comprobaciones. [Códigos del informe de validación](validation-findings.md)

Una factura electrónica que el validador ha rechazado lleva su propio estado de validación de facturas electrónicas en lugar de un simple **Error**. La insignia de estado del panel añade una información emergente que indica por qué se detuvo el documento, de modo que puede distinguir una factura rechazada de otros errores mientras filtra la lista de documentos. La pantalla de error y el informe que se describen a continuación son iguales en ambos casos.

## Ejemplo 1: el archivo XML está dañado

Un proveedor envía un archivo XML en el que una etiqueta de cierre no coincide con su etiqueta de apertura. El archivo no se puede leer, por lo que DocBits se detiene en la primera comprobación, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-es.png" alt="La pantalla de error de un archivo XML dañado. La línea defectuosa está marcada en el XML."><figcaption><p>La pantalla de error de un archivo XML dañado. La línea defectuosa está marcada en el XML.</p></figcaption></figure>

La pantalla tiene dos lados:

* **Izquierda: el archivo XML.** DocBits muestra el archivo con números de línea. La línea con el problema está marcada en rojo. Use los botones situados sobre el archivo para copiar el XML o abrirlo en una pestaña nueva.
* `XML-PARSE`. Revise la línea y la columna. Si una etiqueta es incorrecta, pida que corrijan el XML.

Seleccione **View validation details** para abrir el [informe de validación](validation-report.md) completo.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-es.png" alt="El informe del archivo dañado: un error en el nivel 1 Sintaxis, con el mensaje técnico y la posición"><figcaption><p>El informe del archivo dañado: un error en el nivel 1 Sintaxis, con el mensaje técnico y la posición</p></figcaption></figure>

El informe indica la posición exacta (aquí la línea 5, la columna 4081) y el mensaje técnico del analizador XML. Seleccione **Show in XML** para saltar a esa línea. La indicación **How to fix** le dice que solicite al remitente un archivo corregido.

## Ejemplo 2: la factura infringe una regla de negocio

El XML es correcto, pero falta un campo obligatorio. Por ejemplo, no se puede identificar al vendedor porque la factura no contiene ningún identificador del vendedor, ningún identificador de registro ni ningún NIF-IVA (regla `BR-CO-26`). La solución es pedir al proveedor una factura que incluya al menos uno de ellos.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-es.png" alt="La pantalla de error de un error de regla de negocio: la capa L3 · Business Rules, el código de la regla y un siguiente paso"><figcaption><p>La pantalla de error de un error de regla de negocio: la capa L3 · Business Rules, el código de la regla y un siguiente paso</p></figcaption></figure>

La tarjeta indica la capa **L3 · Business Rules** y el código `BR-CO-26`. El informe enumera todos los hallazgos de la factura, consulte [Informe de validación](validation-report.md).

## Cuando DocBits no pudo comprobar el documento

No todo error es un rechazo. Si el validador no puede leer el archivo en absoluto, el mensaje comienza con _could not check this document_ y nombra la comprobación que lo detuvo, por ejemplo `XML-PARSE` para un archivo XML dañado o `PDF-UNREADABLE` para un PDF que no se puede abrir. DocBits muestra la misma tarjeta de explicación que para una factura rechazada, con el nombre de la comprobación, el código y el mensaje técnico.

Se trata de un fallo técnico, no de un veredicto sobre la factura:

* DocBits no marca el documento como rechazado.
* Reinicie el procesamiento si sospecha un problema temporal. Un archivo dañado requiere una copia corregida.

## El cuadro Next step y los botones

En una factura electrónica no válida la página empieza con un cuadro **Next step** con la acción que ayuda en este caso. **Reject**, las descargas y la impresión se describen en [Siguiente paso y rechazar un documento](validation-next-step-and-reject.md).

Debajo del cuadro están estos botones:

| Botón | Qué hace |
| --- | --- |
| **Restart Processing** | Ejecuta de nuevo el procesamiento del documento, por ejemplo después de cambiar un ajuste; la comprobación usa los ajustes actuales. Un reinicio de un archivo sin cambios falla de la misma manera. |
| **View DocFlow** | Muestra el flujo de trabajo del documento. |
| **Copy Details** | Copia los detalles del error, por ejemplo para un mensaje a su administrador. |
| **Create ticket** | Abre un ticket de soporte con los detalles del error. |

Seleccione **Show technical details** en la tarjeta para ver la información técnica sin procesar.

## Qué hacer a continuación

* Si cambia un ajuste, reinicie el procesamiento. Si el proveedor corrige la factura, tramite el nuevo archivo como un documento aparte.
* Si DocBits no pudo terminar la comprobación, consulte el código antes de pedir una corrección. Un aviso puede indicar que faltan reglas.

## Páginas relacionadas

* [Informe de validación](validation-report.md): todos los hallazgos, nivel por nivel.
* [Siguiente paso y rechazar un documento](validation-next-step-and-reject.md)
* [Validación para cada tipo de documento](validation-per-document-type.md): active la validación y defina el bloqueo.

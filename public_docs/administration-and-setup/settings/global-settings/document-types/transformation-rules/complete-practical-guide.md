# Reglas de transformación: ejemplos prácticos

Esta página complementa [Reglas de transformación](README.md). La descripción general explica qué son las reglas, cómo crearlas y cuándo se ejecutan. Aquí encontrará, paso a paso, qué hace cada transformación con un valor concreto, qué contraejemplos conviene probar y dónde un resultado puede sorprenderle. Nueve vídeos breves recorren los mismos temas en el editor.

**Una vista previa es solo una primera comprobación.** No demuestra que un documento se guardara correctamente, que un pedido de compra coincidiera ni que un ERP recibiera una exportación. Pruebe siempre también el resultado guardado, con un valor que coincida, un valor que no coincida, un valor vacío y un valor ya procesado.

## Probar una regla de forma segura

1. Defina el resultado que necesita, el campo de destino y el formato que espera su sistema de destino.
2. Construya la regla en la vista previa en vivo y compruebe cada valor intermedio.
3. Guarde la regla, vuelva a abrirla y verifique la fuente, el destino, las condiciones y los pasos.
4. Pruebe con una copia de un documento o con un tipo de documento que no se use en producción. Guarde el documento, vuelva a cargarlo y compare el valor almacenado con el valor mostrado. En las tablas, compruebe también el número de filas y las columnas.
5. Guarde de nuevo. Los valores no deben seguir cambiando y las filas no deben multiplicarse.
6. Si el proceso depende de ello, verifique por separado la coincidencia del pedido y la recepción en el ERP. Un registro de transformación no demuestra ninguna de las dos.

**Run only once per document** cuenta una regla como aplicada solo después de que se ejecute realmente; una pasada en la que la condición no coincide no la consume. Pruebe tanto la fuente como el pipeline, porque la ejecución única no protege frente a una fuente o un paso erróneos.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-es-20261028.png" alt="Un documento tras guardar: el valor original se conserva en el campo de origen y el valor transformado INV-4711 se almacena en el campo de salida"><figcaption><p>Tras guardar y volver a cargar, el campo de origen conserva el valor original y el campo de salida contiene el valor transformado.</p></figcaption></figure>

## Ejemplos y contraejemplos por paso

Las entradas y los resultados siguientes se verificaron con la prueba en el servidor del editor de reglas. Una prueba de este tipo no modifica los documentos guardados.

### Change case, Trim y Sanitise

| Paso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Una entrada que ya está en mayúsculas no cambia. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Las abreviaturas y los nombres propios cambian más de lo esperado. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | El resto de las letras pasa a minúsculas. |
| Trim, ambos lados | `··4711··` | `4711` | Los espacios dentro de un valor permanecen: `47 11` sigue siendo `47 11`. |
| Trim, izquierda, carácter `0` | `004711` | `4711` | Los caracteres forman un conjunto, no un prefijo: `000` queda vacío. |
| Sanitise: conservar letras y dígitos | `DE 123.456.789` | `DE123456789` | La puntuación puede tener significado; elimínela solo si el sistema de destino lo espera. |
| Sanitise: conservar letras | `DE-123` | `DE` | |
| Sanitise: conservar dígitos | `DE-123` | `123` | |
| Sanitise: conservar letras, dígitos y espacios | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: eliminar los caracteres indicados | `ab-12/3.` | `ab123` | La entrada es una clase de caracteres; ponga el guion al final de la clase para que siga siendo literal, por ejemplo `.-`. |

`·` marca un espacio. Introduzca espacios reales en DocBits.

Vídeo: Limpiar texto

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/es.mp4" %}
Case, Trim y Sanitise con ejemplos prácticos y contraejemplos.
{% endembed %}

### Pad, Truncate, Prefix y Suffix

| Paso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| Pad: longitud 10, `0`, izquierda | `4711` | `0000004711` | |
| Pad: longitud 10, `0`, izquierda | `12345678901` | `12345678901` | El relleno nunca acorta un valor. |
| Pad: longitud 6, `_`, derecha | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | La parte eliminada se pierde; referencias distintas pueden volverse idénticas. |
| Affix: añadir prefijo `INV-` | `4711` | `INV-4711` | |
| Affix: añadir prefijo `INV-` | `INV-4711` | `INV-4711` | Un prefijo exacto que ya está presente no se añade dos veces. |
| Affix: añadir sufijo `-DE` | `4711` | `4711-DE` | |
| Affix: quitar prefijo `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | La coincidencia distingue mayúsculas de minúsculas: `ART.-NR. 4711` no cambia. |
| Affix: quitar prefijo `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Se elimina una aparición por ejecución, así que guardados repetidos pueden seguir acortando un valor. Pruebe una segunda ejecución. |
| Affix: quitar sufijo ` EUR` | `123 EUR` | `123` | Solo actúa en el extremo coincidente: `123 EUR netto` no cambia. |

Vídeo: Pad, Truncate, Prefix y Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/es.mp4" %}
Pad, Truncate, Prefix y Suffix con ejemplos prácticos y contraejemplos.
{% endembed %}

### Take a slice, Extract y Find & replace

Estos tres pasos deben leer de **otro campo** distinto de aquel en el que escriben. El editor exige una fuente separada, y **Run only once per document** no elimina este requisito.

| Paso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| Take a slice: inicio 0, longitud 4 | `2026-10-28` | `2026` | El recuento empieza en 0; un valor más corto que el fragmento se queda como está. |
| Take a slice: inicio 3, fin 7 | `DE-4711-X` | `4711` | La posición final queda excluida. |
| Take a slice: inicio -4 | `INV-4711` | `4711` | Las posiciones negativas cuentan desde el final. |
| Extract: patrón `PO[- ]?(\d+)`, grupo 1 | `Order PO-45001234` | `45001234` | El grupo 0 devuelve la coincidencia completa. |
| Extract: mismo patrón | `Invoice 4711` | vacío | Sin coincidencia se obtiene un valor vacío; solo se usa la primera coincidencia. |
| Find & replace: `\s+` por un espacio | `ACME····GmbH` | `ACME·GmbH` | Sin coincidencia, la entrada no cambia. |
| Find & replace: `-` por `/`, recuento 1 | `AB-CD-EF` | `AB/CD-EF` | Un recuento de 0 sustituye todas las coincidencias. |

Vídeo: Subcadenas y patrones

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/es.mp4" %}
Cortar, extraer y sustituir con ejemplos prácticos y contraejemplos.
{% endembed %}

### Map values (por fila de tabla)

| Caso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| `STK → PCE`, ignorar mayúsculas | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Un valor que ya está normalizado no cambia. |
| `STK → PCE`, sin valor de reserva | `BOX` | `BOX` | Con un valor de «sin coincidencia» en blanco se conserva la entrada. |
| `STK → PCE`, valor de reserva `C62` | `BOX` | `C62` | Un valor de reserva sobrescribe cada valor que no tenga par. |
| Quitar prefijo, conservar alfanuméricos, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Úselo solo si sus pedidos de compra usan exactamente esta forma. |

Los espacios no se recortan automáticamente; añada primero **Trim** si hace falta. Pares como `A → B` y `B → C` pueden convertir `A` en `C` a lo largo de dos ejecuciones. Pruebe de nuevo cada código de salida como entrada.

Vídeo: Asignaciones de valores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/es.mp4" %}
Asignaciones de valores y reglas por fila de tabla.
{% endembed %}

### Reformat date y Format number

| Paso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | La entrada debe estar en la forma almacenada `YYYY-MM-DD`. |
| Reformat date: `%d.%m.%Y` | texto sin fecha | sin cambios | El texto ilegible no cambia. |
| Format number: `de_DE`, 2 decimales | `1234.5` | `1234,50` | Sin separador de miles; esto es formato, no una conversión. |
| Format number: `en_US`, 2 decimales | `1234.5` | `1234.50` | |

En un campo de fecha, el valor almacenado puede seguir siendo ISO mientras cambia el formato mostrado. Verifique por separado los valores almacenados y los mostrados.

Vídeo: Fechas y números

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/es.mp4" %}
Dar formato correctamente a fechas y números.
{% endembed %}

### Copiar de otro campo, Fix value y Clear

| Paso | Entrada | Resultado | Tenga en cuenta |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | La fuente no cambia: es una copia con procesamiento, no un traslado. |
| Fix value `EUR` | `USD` | `EUR` | Sobrescribe el valor existente y no es una conversión de moneda. Restrínjalo con una condición. |
| Fix value `EUR` | vacío | `EUR` | |
| Clear | `Altwert` | vacío | Vacía el valor; el campo y el documento permanecen. |

Para rellenar solo destinos vacíos, añada la condición **target is empty** y use **Fix value**. En el menú de pasos del editor no existe un paso «default» independiente.

Vídeo: Copiar campos, valores fijos, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/es.mp4" %}
Trasladar campos, valores fijos, Clear y valores predeterminados.
{% endembed %}

### Reconstruir filas de tabla

**Clear all rows** elimina las filas de la tabla seleccionada; **Add a row** añade una fila antes de la primera o después de la última, con un valor fijo o un campo de cabecera para cada columna. No es una suma automática de las líneas existentes.

* El orden importa. **Clear all rows** y después **Add a row** da la fila nueva. El orden inverso elimina la fila que se acaba de añadir.
* Sin un **Clear all rows** previo, cada guardado añade otra fila.
* Reconstruir líneas puede cambiar la identidad de las filas y eliminar una asignación de pedido de compra existente. Para una factura que se concilia deliberadamente por el total, necesita además una [regla de conciliación de pedidos](../more-settings/purchase-order/purchase-order-matching-rules.md) adecuada.
* Una regla de columna se ejecuta después de las reglas de tabla, de modo que también limpia las filas recién añadidas.
* Compruebe de nuevo el número de filas, los valores de las columnas y el estado de la conciliación tras un segundo guardado.

Vídeo: Reconstruir filas de tabla

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/es.mp4" %}
Reconstruir filas de tabla con Clear all rows y Add a row.
{% endembed %}

### Routing, orden, datos maestros y repeticiones

**Routing** escribe la suborganización del documento, ya sea como selección fija o asignada a partir de un valor de origen. No concede permisos de usuario ni toma decisiones de aprobación. Use solo suborganizaciones existentes y pruebe también el caso contrario.

Los ámbitos se ejecutan en el orden campo de cabecera, routing, filas de tabla, columna de tabla. Por tanto, una regla de routing ya puede leer un valor de cabecera limpiado. **Also run after master data lookup** añade una pasada antes de la conciliación de pedidos para que una regla pueda usar valores rellenados desde los datos maestros; no traslada allí las demás pasadas. Junto con **Run only once per document**, la regla espera a esa pasada durante la primera extracción. Compruebe en el registro de ejecución la condición, el resultado y la fase, y vuelva a cargar el documento para confirmar el efecto almacenado.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-es-20261028.png" alt="Las opciones Run only once per document y Also run after master data lookup en el editor de reglas de transformación"><figcaption><p>Las opciones de ejecución única y de la pasada adicional tras el lookup de datos maestros (vista previa sin guardar).</p></figcaption></figure>

Vídeo: Routing y ejecución

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/es.mp4" %}
Routing, orden, datos maestros y repeticiones.
{% endembed %}

### Conceptos básicos y ámbitos

Vídeo: Conceptos básicos, ámbitos y pruebas seguras

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/es.mp4" %}
Elegir un ámbito, configurar la fuente y el destino y verificar el resultado.
{% endembed %}

## Límites

Las reglas de transformación no vuelven a ejecutar el OCR, no convierten matemáticamente unidades ni monedas, no agregan líneas de tabla arbitrarias y no completan una contabilización en el ERP. El routing se limita a la suborganización. Una vista previa, un valor guardado, una coincidencia de pedido y una recepción en el ERP son comprobaciones distintas.

## Documento de formación

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-es-20261028.pdf" %}
Descargar la factura de formación
{% endfile %}

La factura ficticia contiene dos líneas, distintas representaciones de unidades y una referencia de pedido de compra en texto libre. Úsela para probar los ejemplos anteriores.

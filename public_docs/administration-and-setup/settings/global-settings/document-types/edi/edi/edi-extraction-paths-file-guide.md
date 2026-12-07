# Guía del archivo de rutas de extracción EDI

La configuración **Extraction Paths** indica a DocBits dónde encontrar los valores del documento en un documento EDI/XML estructurado. Asigna campos del documento y columnas de tabla a expresiones XPath. Cambie esta configuración solo si gestiona formatos de documentos electrónicos para su organización.

## Abrir las rutas de extracción

1. Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. Abra **E-Doc** del tipo de documento que desea configurar. Las capturas siguientes muestran una **Orden de compra**; los pasos son los mismos para otros tipos de documento.
3. Expanda el formato **EDI** y seleccione la tarjeta **Extraction paths** (tipo JSON).

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-format-en.png" alt="Vista anterior de la lista EDI con Extraction Paths marcado como JSON"><figcaption>EDI tiene pasos independientes de Transformation, Preview y Extraction Paths (vista anterior).</figcaption></figure>

Si necesita cambiar otro componente EDI, utilice la guía correspondiente de [Transformation](edi-transformation-file-guide.md) o de [Preview](edi-preview-file-guide.md).

## Leer la asignación

La cabecera de la página de detalle muestra el formato y un desplegable de versiones; la insignia **Active** identifica la versión que está en uso. La asignación JSON está en el editor. **Format** ordena el JSON para facilitar su lectura; no activa ninguna versión.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-path-detail-en.png" alt="Detalle de Extraction Paths con la versión Active, el editor JSON y el botón Format"><figcaption>La asignación EDI activa de una orden de compra.</figcaption></figure>

El JSON tiene dos partes principales:

* `fields` asigna un campo de DocBits, como `invoice_id`, al XPath del valor en el XML.
* `tables` identifica una fila repetida con `row_path` y asigna cada columna de la tabla con su `name` y `path`.

Por ejemplo, la asignación de orden de compra mostrada incluye `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Su tabla `order_table` usa `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, y la ruta de cada columna (por ejemplo `ITEM_NUMBER/text()`) es relativa a una fila. Su estructura XML y los nombres de campo de DocBits pueden ser distintos; copie las rutas de su propio documento de ejemplo y no de este ejemplo.

## Crear y comprobar un cambio

**Edit** (o el lápiz del desplegable de versiones) crea un **borrador**. Realice sus cambios de JSON en ese borrador. **Save** está desactivado mientras el JSON no sea válido. Compruebe los nombres de campo y las rutas con su XML antes de activarlo. La marca de verificación del borrador en el desplegable activa esa versión; activar una versión nueva sustituye a la que estaba activa. Utilice el icono de la papelera solo para eliminar un borrador no deseado.

Seleccione un **Sample document** y haga clic en **Run all steps**. Compare los valores devueltos con el documento de origen.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="Vista anterior del panel de prueba de Extraction Paths con un campo de ID de documento y el botón Test"><figcaption>Pruebe la asignación seleccionada con un documento EDI de ejemplo real antes de activar un borrador (vista anterior).</figcaption></figure>

¿Su propio documento no está en la lista de ejemplos? Pegue su ID o URL de documento en **Sample document**; abra el documento cargado en DocBits para copiar su ID. Para más información sobre estos archivos, consulte los [ajustes de EDI](README.md) y la [guía de vídeos EDI](edi-videos.md).

## Reglas vigentes y activación

Si una nota de crédito electrónica aparece como Invoice, siga la [guía de resolución de problemas de clasificación](../credit-note-recognized-as-invoice.md). Cubre el origen predeterminado o personalizado vigente, los códigos de tipo, las Extraction Paths y la activación segura.

# Guía del archivo de transformación EDI

La configuración **TRANSFORMATION** convierte la entrada EDI en el XML estructurado que utiliza DocBits. Es una hoja de estilos **XSLT**. Esta guía es para las personas que mantienen un formato de documento electrónico; necesita un documento EDI representativo para verificar un cambio.

## Abrir la transformación

1. Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos** y abra **E-Doc** del tipo de documento que desea configurar.
2. Expanda el formato **EDI**. Sus pasos se muestran como tarjetas de pipeline. Seleccione la tarjeta **Transformation** (tipo XSLT). Las capturas muestran un tipo de documento **Orden de compra**; los pasos son los mismos para otros tipos de documento.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-list-en.png" alt="Vista anterior de la lista de formatos EDI con TRANSFORMATION XSLT encima de PREVIEW y EXTRACTION PATHS"><figcaption>Elija el paso Transformation del formato EDI (vista anterior).</figcaption></figure>

## Leer la hoja de estilos y la versión

La cabecera muestra el formato y un desplegable con sus versiones; **Active** marca la versión que está en uso. La hoja de estilos aparece en el editor. El ejemplo mostrado utiliza `xsl:value-of` para copiar valores como el número de pedido (`//BEG/BEG03`) y la fecha del pedido de la entrada EDI a una estructura XML `PURCHASE_ORDER`, con un `ORDER_LINE` por cada línea `PO1`. Una transformación de factura funciona igual, pero produce una estructura de factura. Su documento puede utilizar otras rutas EDI. **Format** ordena el código fuente para facilitar su lectura; no activa ninguna versión. Si edita un paso Default, DocBits crea primero la copia propia de su organización.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-detail-en.png" alt="Editor TRANSFORMATION XSLT con la versión activa y la asignación de la orden de compra"><figcaption>La transformación EDI activa de una orden de compra.</figcaption></figure>

**Edit** (o el lápiz del desplegable de versiones) crea un **borrador** para los cambios. Revise y pruebe el borrador antes de activarlo con su marca de verificación en el desplegable. Una versión activada sustituye a la versión que estaba activa. El icono de la papelera elimina un borrador no deseado; solo se ofrece para borradores inactivos cuando existe más de una versión.

## Probar antes de activar

Seleccione un **Sample document**, uno de los documentos más recientes de este formato o un ID o URL de documento pegado, y haga clic en **Run all steps**. Compruebe la salida devuelta con el documento original y los campos XML esperados.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="Vista anterior del panel de prueba de la transformación con un campo de ID de documento y el botón Test"><figcaption>Pruebe la transformación seleccionada con un documento EDI representativo (vista anterior).</figcaption></figure>

Tras la transformación, DocBits utiliza las [Extraction Paths](edi-extraction-paths-file-guide.md) para asignar los valores del XML a los campos. El [archivo Preview](edi-preview-file-guide.md) controla la presentación legible. Consulte la [guía de vídeos EDI](edi-videos.md) para ver un recorrido.

## Tipo de documento y activación

* Un archivo específico de la organización (Custom) tiene prioridad sobre el Default para el formato de documento electrónico detectado.
* Compruebe qué nodo del XML transformado proporciona el tipo de documento (`invoice_type`); la ruta depende del formato. Una Preview renderizada no demuestra el tipo de documento almacenado.
* **Save** guarda un borrador; actívelo con la marca de verificación después de probarlo. Save está desactivado mientras el XSLT no sea un XML bien formado.

Para las notas de crédito mostradas como facturas (códigos de tipo 381/261), consulte la [guía de resolución de problemas de clasificación](../credit-note-recognized-as-invoice.md).

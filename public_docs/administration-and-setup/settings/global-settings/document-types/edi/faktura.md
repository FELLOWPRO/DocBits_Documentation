# FatturaPA: mostrar un atributo en las líneas de factura

FatturaPA es el formato italiano de factura electrónica (consulte la [guía de Italia](supported-electronic-documents/italy.md) para ver los formatos admitidos). Esta página explica dónde comprobar un atributo de línea, como el número de pedido de compra, antes de modificar su mapeo o la vista previa de la factura. Utilícela cuando falte un valor del XML en la tabla de la factura de la pantalla de validación, o cuando se extraiga pero no aparezca en la vista previa de la factura. **No añada una segunda columna `PURCHASE_ORDER` sin comprobar antes el mapeo activo:** el mapeo estándar ya contiene una.

## Encontrar los tres archivos de FatturaPA

Abra **Ajustes → Procesamiento de documentos → Tipos de documentos → Invoice → E-Doc** y despliegue **FATTURAPA**. La lista actual contiene tres archivos diferentes:

* **TRANSFORMATION (XSLT)** lee el XML de origen de FatturaPA y produce los datos de factura normalizados.
* **PREVIEW (XSLT)** genera a partir de esos datos la vista previa visual de la factura, similar a HTML/PDF.
* **EXTRACTION PATHS (JSON)** mapea los valores normalizados a los campos y columnas de tabla de DocBits.

<figure><img src="../../../../../.gitbook/assets/dbdc-626-fatturapa-list-es-20261010.png" alt="Ajustes de E-Doc que muestran FATTURAPA con Transformation, Preview y Extraction Paths"><figcaption><p>La lista de archivos FATTURAPA en los ajustes de E-Doc.</p></figcaption></figure>

## Comprobar el valor de línea extraído

Abra **EXTRACTION PATHS (JSON)**. En la versión activa, busque el array `tables` y sus `columns`. La versión estándar ya incluye `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Compruebe el valor en una factura de prueba real antes de editarlo. Si necesita otro atributo, identifique su valor en los datos normalizados y, a continuación, añada un nombre de columna distinto y la ruta correspondiente en una versión de borrador.

<figure><img src="../../../../../.gitbook/assets/dbdc-626-fatturapa-json-es-20261010.png" alt="EXTRACTION PATHS JSON de FATTURAPA con la versión activa y una columna de tabla PURCHASE_ORDER existente"><figcaption><p>El mapeo de extracción JSON activo ya tiene una columna de pedido de compra.</p></figcaption></figure>

## Cambiar la transformación o la vista previa solo cuando sea necesario

Si falta el valor normalizado, examine **TRANSFORMATION (XSLT)** y la ruta XML de origen que debería producirlo. Un cambio aquí afecta a los datos que utilizan los pasos posteriores de mapeo y vista previa. Si el valor se extrae correctamente pero no aparece en la factura visual, examine **PREVIEW (XSLT)** y la fila de tabla correspondiente en esa plantilla. Los dos archivos XSLT tienen propósitos diferentes.

<figure><img src="../../../../../.gitbook/assets/dbdc-626-fatturapa-transformation-es-20261010.png" alt="Transformation XSLT activa de FATTURAPA que produce datos INVOICE normalizados"><figcaption><p>Transformation lee el XML de origen y genera los campos de factura normalizados.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-626-fatturapa-preview-es-20261010.png" alt="Preview XSLT activa de FATTURAPA con salida HTML y estilos de la tabla de factura"><figcaption><p>Preview controla la salida visual de la factura.</p></figcaption></figure>

Utilice el lápiz de una tarjeta de versión para preparar un cambio. Revise el borrador y use **Preview** con una factura FatturaPA representativa antes de activarlo. Activar un borrador cambia el resultado de todas las futuras facturas FatturaPA de su organización, así que pruebe primero.

No suponga un país de origen fijo para todos los documentos electrónicos. Compruebe el país, la moneda y el formato numérico de la factura con el documento de origen y la configuración de su organización.

# Guía del archivo de vista previa EDI

El archivo **PREVIEW** controla cómo se muestra un documento EDI estructurado para que una persona lo lea. En DocBits es una configuración **XSLT**, independiente de la asignación JSON de **EXTRACTION PATHS**. Utilice esta guía si mantiene formatos de documentos electrónicos para su organización.

## Encontrar el archivo Preview

1. Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos** y abra **E-Doc** del tipo de documento correspondiente.
2. Expanda el formato electrónico, por ejemplo **EDI**.
3. Seleccione la tarjeta **Preview** (tipo XSLT). Esta tarjeta es el archivo de hoja de estilos; para probarlo, utilice **Sample document** y **Run all steps** en la página de detalle (véase más abajo).

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-list-en.png" alt="Vista anterior de la lista EDI con las filas independientes PREVIEW XSLT y EXTRACTION PATHS JSON"><figcaption>Elija el paso Preview (XSLT) del formato EDI (vista anterior).</figcaption></figure>

## Entender el editor y las versiones

La cabecera de la página de detalle muestra el formato y un desplegable de versiones. **Active** marca la versión que está en uso. El editor contiene una hoja de estilos XSLT. Su HTML y CSS controlan el diseño y el aspecto; XSLT inserta los valores del documento estructurado. **Format** ordena el código fuente para facilitar su lectura y no activa ninguna versión.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-detail-en.png" alt="Detalle de PREVIEW XSLT con la versión activa, la hoja de estilos y el botón Format"><figcaption>La hoja de estilos PREVIEW y sus versiones.</figcaption></figure>

**Edit** (o el lápiz del desplegable de versiones) crea un **borrador** para las modificaciones. Tras comprobar sus cambios, active el borrador con su marca de verificación en el desplegable. Una versión activada sustituye a la que estaba activa. Elimine con el icono de la papelera solo un borrador no deseado. **Save** está desactivado mientras la hoja de estilos no sea un XML bien formado.

## Probar una vista previa

Seleccione un **Sample document** y haga clic en **Run all steps**. Inspeccione el documento mostrado para comprobar si las etiquetas, los valores y las filas de la tabla se leen bien.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="Vista anterior del panel de prueba de Preview XSLT con un campo de ID de documento y el botón Test"><figcaption>Pruebe la versión de Preview seleccionada con un documento de ejemplo real antes de activarla (vista anterior).</figcaption></figure>

Para la asignación de campos a XML, utilice la [guía de Extraction Paths](edi-extraction-paths-file-guide.md). Para el paso de conversión del origen, consulte la [guía de Transformation](edi-transformation-file-guide.md). La [guía de vídeos EDI](edi-videos.md) ofrece un recorrido.

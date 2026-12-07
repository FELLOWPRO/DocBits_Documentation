# Configuración de XRechnung

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Tutorial de Factura Electrónica: Procesar XRechnung / ZUGFeRD (Factur-X), validar datos y automatizar flujos de trabajo
{% endembed %}

XRechnung se configura igual que los demás formatos de documento electrónico. Modifique estos archivos solo si mantiene formatos de documento electrónico para su organización; necesita acceso de administrador.

## Dónde encontrarlo

**Configuración → Procesamiento de Documentos → Tipos de documento**, abra **E-Doc** en el tipo de documento (normalmente Factura) y despliegue el formato XRechnung. El formato muestra sus archivos de configuración con Status (Default o Custom), Type, Version y la fecha de la última modificación. La forma de abrir, editar y probar los archivos es la misma que en EDI; consulte la [configuración de EDI](../edi/README.md).

## Los tres archivos

| Archivo | Tipo | Qué hace |
| :--- | :--- | :--- |
| Transformation | XSLT | Convierte el XML de la XRechnung entrante en el XML estructurado con el que trabaja DocBits. Lee los valores con expresiones como `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Consulte la [guía de Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | Expresiones XPath que asignan valores de ese XML a campos y columnas de tabla de DocBits, por ejemplo `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Para añadir un campo, añada una ruta para él. Consulte la [guía de Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Controla la visualización legible del documento. Consulte la [guía de Preview](../edi/edi-preview-file-guide.md) y la [Vista previa estándar](standard-preview.md). |

Un valor debe ser proporcionado primero por la Transformation para que una Extraction Path pueda recogerlo: para extraer un valor adicional, como una referencia de cliente, añádalo en la Transformation y, a continuación, añada su ruta en las Extraction Paths.

## Modificar y probar

Las versiones activas no se pueden editar directamente. Cree un borrador con el icono del lápiz, modifíquelo, pruébelo con **Sample document** y **Run all steps** utilizando una XRechnung cargada y, a continuación, actívelo con la marca de verificación. Al activar una versión se sustituye la que estaba activa hasta ese momento, y las versiones anteriores permanecen en la lista de versiones.

## Tipo de documento y notas de crédito

Un archivo específico de la organización (Custom) tiene prioridad sobre el Default para el formato detectado. Compruebe qué nodo del XML transformado proporciona el tipo de documento (`invoice_type`). Para las notas de crédito (códigos 381/261) que se muestran como facturas, consulte [La nota de crédito electrónica se reconoce como factura](../credit-note-recognized-as-invoice.md). La asignación de campos se describe en la página [Asignación de campos CII](versions/xrechnung-3-0.md).

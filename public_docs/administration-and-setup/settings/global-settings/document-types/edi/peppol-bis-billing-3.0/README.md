# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 es el formato europeo de facturación electrónica utilizado en la red Peppol. Es una factura XML UBL que sigue la norma europea EN 16931. DocBits lee una factura de este tipo directamente a partir de su XML, extrae los datos de la factura a los campos de DocBits y genera una vista previa en PDF legible, de modo que no hay que introducir datos a mano ni reconocerlos a partir de un escaneo.

Utilice esta página para ver qué elementos Peppol lee DocBits y dónde puede ajustarlos.

{% hint style="info" %}
DocBits procesa el **archivo** de la factura Peppol. Recibir archivos de la red Peppol requiere un punto de acceso u otra forma de entregar el XML a DocBits (por ejemplo correo electrónico o carga); es una integración independiente. Consulte la [guía Internacional](../supported-electronic-documents/international.md).
{% endhint %}

## Dónde encontrarlo

**Ajustes → Procesamiento de documentos → Tipos de documentos → Invoice → E-Doc**; después abra el formato **PEPPOL BIS 3.0** (listado en Internacional). El formato tiene los tres pasos **Transformation**, **Extraction Paths** y **Preview**; consulte [Documentos electrónicos y configuración EDI](../README.md) para saber cómo funcionan en conjunto.

* La Transformation de este formato y su mapeo XML se documentan en [Archivo de Transformación y Mapeo](transformation-file-and-mapping.md), con una descarga del archivo de Transformation estándar.
* Para modificar un paso, cree un borrador con el icono de lápiz, pruébelo con un documento representativo y actívelo con la marca de verificación.

## Qué lee DocBits

La configuración estándar cubre estas áreas de la factura Peppol:

| Área | Elemento UBL | Contenido |
| --- | --- | --- |
| Proveedor | `cac:AccountingSupplierParty` | Dirección electrónica (`cbc:EndpointID`), nombre, número de registro legal (`cbc:CompanyID`), calle, ciudad y código postal |
| Comprador | `cac:AccountingCustomerParty` | Dirección electrónica, nombre, número de registro legal, calle, ciudad y código postal |
| Detalles de la factura | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Número de factura, fecha de emisión, fecha de vencimiento y tipo de factura |
| Líneas de factura | `cac:InvoiceLine` | Número de línea, cantidad facturada, importe de la línea, descripción, nombre del artículo, número de artículo del proveedor, precio por unidad y cantidad base |
| Instrucciones de pago | `cac:PaymentMeans` | Código del medio de pago (`cbc:PaymentMeansCode`) e identificador de pago (`cbc:PaymentID`) |
| Impuestos | `cac:TaxTotal` | Importe total de impuestos y los detalles por subtotal de impuestos (`cac:TaxSubtotal`) |

La Transformation asigna cada uno de estos elementos a un árbol XML estructurado, que las Extraction Paths asignan después a campos y columnas de tabla de DocBits. La lista completa de elementos está en [Archivo de Transformación y Mapeo](transformation-file-and-mapping.md).

## Vista previa

DocBits genera un PDF a partir de los campos importados con un diseño estándar, para que los usuarios dispongan de un documento legible como referencia. El diseño se define en el paso **Preview** del formato y se puede ajustar allí.

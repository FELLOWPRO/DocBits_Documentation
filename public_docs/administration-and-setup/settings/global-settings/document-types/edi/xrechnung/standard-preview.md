# Vista Previa Estándar

La vista previa estándar es la visualización legible predeterminada de una factura XRechnung. Permite comprobar el contenido de la factura XML, como las partes, las líneas, el desglose del IVA y el total, sin leer el XML. La visualización la genera el archivo **Preview** (XSLT) del formato XRechnung; consulte la [guía de Preview](../edi/edi-preview-file-guide.md) para saber cómo modificarla y [Configuración de XRechnung](configuration.md) para saber dónde encontrarla.

<figure><img src="../../../../../../.gitbook/assets/image (226).png" alt="Vista previa estándar de XRechnung de una factura de ejemplo de Vendor AG a Buyer GmbH con tres líneas, desglose del IVA y un total de 951,50 EUR"><figcaption>Vista previa estándar de una factura de ejemplo (nombres de empresa ficticios).</figcaption></figure>

Archivo de ejemplo para probar la vista previa:

{% file src="../../../../../../.gitbook/assets/Demo_Invoice_Preview.xml" %}

# Ajustes de EDI

El intercambio electrónico de datos (EDI) es el intercambio automatizado de documentos comerciales, como pedidos, confirmaciones de pedido, avisos de envío y facturas, entre empresas. En DocBits, los ajustes de EDI controlan cómo se lee un mensaje EDI entrante (por ejemplo una factura X12 810 o un pedido de compra 850), cómo se convierte en XML y cómo se asigna a los campos de DocBits, de modo que se procese como cualquier otro documento.

## Dónde encontrarlo

**Ajustes → Procesamiento de documentos → Tipos de documentos**; después abra **E-Doc** en el tipo de documento que desea configurar (por ejemplo Factura u Orden de compra) y expanda el formato **EDI**. Normalmente son los administradores quienes mantienen estos archivos. Cambie estos archivos solo si mantiene formatos de documentos electrónicos para su organización.

## Los cuatro archivos de configuración

Una plantilla EDI consta de hasta cuatro archivos por tipo de documento. DocBits los aplica en este orden:

| Paso | Archivo | Tipo | Qué hace | Guía |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Agrupa los segmentos EDI repetidos (por ejemplo de `N1` a `N4`) para que los segmentos relacionados se lean como una unidad. | [Guía del Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Convierte el mensaje EDI analizado en el XML estructurado que utiliza DocBits. | [Guía de la transformación](edi-transformation-file-guide.md) |
| 3 | Extraction Paths | JSON | Asigna expresiones XPath de ese XML a campos y columnas de tabla de DocBits. | [Guía de las rutas de extracción](edi-extraction-paths-file-guide.md) |
| 4 | Preview | XSLT | Controla la presentación legible del documento estructurado. | [Guía de la vista previa](edi-preview-file-guide.md) |

Para las tablas de referencia a nivel de campo por tipo de mensaje, consulte las [asignaciones EDI](edi-mappings/README.md). En la página de [vídeos EDI](edi-videos.md) hay breves tutoriales. Tenga en cuenta que una [nota de crédito puede reconocerse como factura](../credit-note-recognized-as-invoice.md) si el código de tipo no está asignado correctamente.

## Cómo funcionan las versiones

Cada archivo tiene un desplegable de versiones en la cabecera de su página de detalle, con el estado de cada versión (**Active**, **Approved** o **Draft**). La versión activa no se puede editar directamente: elija **Edit** para crear un borrador, modifíquelo y pruébelo, y después actívelo con la marca de verificación del desplegable. Activar una versión sustituye a la anterior versión activa para los documentos nuevos, así que pruebe antes de activar.

## Recomendaciones

* Pruebe cada borrador con **Run all steps** y un documento EDI representativo elegido en **Sample document** antes de activarlo.
* Si es posible, haga un solo cambio por borrador, para saber qué cambio causó una diferencia.
* Las versiones anteriores permanecen en el desplegable de versiones como referencia. Un archivo restablecido a los valores predeterminados, o eliminado, pierde todas sus versiones personalizadas.
* Registre por qué se hizo un cambio, por ejemplo en su propio registro de cambios.

Si algo no funciona como se espera, consulte [Resolución de problemas](troubleshooting-5.md).

# Mapeos EDI

Las páginas de mapeo EDI son tablas de referencia. Cada fila nombra un campo de DocBits, el elemento EDI (segmento y posición, por ejemplo `BIG02`) que normalmente proporciona su valor y una breve descripción. Las filas marcadas como «aún no mapeado» no tienen ningún elemento de origen en la referencia. Utilice las tablas cuando prepare o revise la transformación y las rutas de extracción de un tipo de documento EDI; consulte los [ajustes de EDI](../README.md) para saber cómo se configura EDI.

Para encontrar la jerarquía de mapeo en la aplicación actual:

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos** y busque el tipo de documento que utiliza para el documento electrónico, por ejemplo **Factura**.
2. Seleccione **E-Doc** en la tarjeta de ese tipo de documento. La vista siguiente agrupa las partes de mapeo disponibles por formato de documento electrónico.
3. Busque **EDI** en la lista de formatos y expanda el grupo. La jerarquía ilustrada contiene **Structure Descriptor**, **Transformation**, **Preview** y **Extraction Paths**. Las columnas muestran el nombre, el estado, el tipo, la versión y la fecha de la última modificación de cada parte.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Tarjeta del tipo de documento Factura con el enlace E-Doc en su pie"><figcaption><em>Imagen · inglés</em> — Seleccione E-Doc en la tarjeta del tipo de documento correspondiente. Este ejemplo utiliza Factura.</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Grupo de mapeo EDI expandido con Structure Descriptor, Transformation, Preview y Extraction Paths, con los tipos JSON y XSLT"><figcaption><em>Imagen · inglés</em> — El grupo EDI expandido. La columna Status muestra si un archivo es la versión Default o una versión Custom de su organización.</figcaption></figure>

Abra la página del tipo de mensaje con el que trabaja:

* [Mapeo EDI 810 (Factura)](edi-810-invoice-mapping.md)
* [Mapeo EDI 850 (Orden de compra)](edi-850-purchase-order-mapping.md)
* [Mapeo EDI 855 (Acuse de recibo de orden de compra)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapeo EDI 856 (Aviso anticipado de envío)](edi-856-advance-shipment-notice-mapping.md)

Las tablas son ilustrativas. Compruebe cada mapeo con la guía de implementación de su socio y pruébelo con un archivo representativo antes de utilizarlo.

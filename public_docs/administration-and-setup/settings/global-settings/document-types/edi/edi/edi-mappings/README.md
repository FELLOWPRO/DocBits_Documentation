# Mapeos EDI

Las páginas de mapeo EDI son tablas de referencia. Cada fila nombra un campo de DocBits, el elemento EDI (segmento y posición, por ejemplo `BIG02`) que normalmente proporciona su valor y una breve descripción. Las filas marcadas como «aún no mapeado» no tienen ningún elemento de origen en la referencia. Utilice las tablas cuando prepare o revise la transformación y las rutas de extracción de un tipo de documento EDI; consulte los [ajustes de EDI](../README.md) para saber cómo se configura EDI.

Para encontrar la jerarquía de mapeo en la aplicación actual:

1. Abra **Ajustes → Tipos de Documento** y busque el tipo de documento que utiliza para el documento electrónico, por ejemplo **Factura**.
2. En la parte inferior de la tarjeta **Factura**, seleccione **E-Doc** para ver las asignaciones por formato.
3. Busque **EDI** en la lista de formatos y expanda el grupo. La jerarquía ilustrada contiene **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** y **EXTRACTION PATHS**. Las columnas muestran el nombre, el estado, el tipo, la versión y la fecha de la última modificación de cada parte.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-es.png" alt="Tarjeta «Factura» con el enlace «E-Doc» al pie" width="800"><figcaption><p>Para ver las asignaciones EDI, seleccione «E-Doc» en el tipo de documento correspondiente.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-es.png" alt="Grupo EDI con la descripción de la estructura, la transformación, la vista previa y las rutas de extracción" width="800"><figcaption><p>En la columna «Estado», «Defecto» indica que se usa el archivo predeterminado. Para ver si hay una versión personalizada, consulte el estado de cada archivo.</p></figcaption></figure>

Abra la página del tipo de mensaje con el que trabaja:

* [Mapeo EDI 810 (Factura)](edi-810-invoice-mapping.md)
* [Mapeo EDI 850 (Orden de compra)](edi-850-purchase-order-mapping.md)
* [Mapeo EDI 855 (Acuse de recibo de orden de compra)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapeo EDI 856 (Aviso anticipado de envío)](edi-856-advance-shipment-notice-mapping.md)

Las tablas son ilustrativas. Compruebe cada mapeo con la guía de implementación de su socio y pruébelo con un archivo representativo antes de utilizarlo.

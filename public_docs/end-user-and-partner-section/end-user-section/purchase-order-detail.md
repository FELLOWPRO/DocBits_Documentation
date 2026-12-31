# Detalles de la orden de compra

¿Cuántas unidades de cada artículo quedan por recibir? Compare la cantidad pedida con la recibida en cada línea de la orden de compra. Si algún dato no coincide, consulte el documento original en la vista previa.

## Abrir una orden de compra

1. Abra el panel de órdenes de compra desde el menú principal.
2. Busque el número de la orden o acote los resultados con los filtros.
3. En la fila correspondiente, seleccione la opción para ver la orden. Busque el icono del ojo o la columna de acciones.

Antes de revisar las líneas, compruebe el número de la orden en el encabezado.

<figure><img src="../../.gitbook/assets/purchase-order-detail-es.png" alt="Detalles de la orden de compra con ocho campos y las columnas de cantidad, cantidad recibida y precios"><figcaption><p>Los datos de la orden aparecen encima de los encabezados de las líneas. Los valores están ocultos. La captura no incluye las líneas individuales ni el documento original.</p></figcaption></figure>

## Datos de la orden

| Campo | Descripción |
| --- | --- |
| **Estado del pedido** | Estado actual de la orden, por ejemplo, OPEN si sigue abierta. |
| **Número de Orden de Compra** | Número único que identifica la orden. |
| **Fecha de orden** | Fecha en que se realizó el pedido. |
| **Fecha de entrega solicitada** | Fecha en que se solicita recibir la mercancía. |
| **Importe total** | Valor de toda la orden de compra. |
| **Nombre del destinatario** | Persona o entidad que recibe la mercancía. |
| **Almacén** | Almacén al que se destina la mercancía. |
| **Geocódigo** | Código de ubicación del almacén. |

## Revisar las líneas

Cada fila corresponde a una línea de la orden. Una marca verde junto a la cantidad recibida indica que se ha recibido la cantidad completa de esa línea.

| Columna | Descripción |
| --- | --- |
| **Estado** | Estado de la línea, por ejemplo, OPEN. |
| **Número de línea** | Posición de la línea en la orden. |
| **ID del artículo** | Identificador interno del artículo. |
| **ID de artículo del proveedor** | Identificador que utiliza el proveedor. |
| **Descripción** | Nombre o descripción del artículo o servicio. |
| **Cantidad** | Número de unidades pedidas. |
| **Cantidad recibida** | Unidades recibidas hasta el momento. |
| **Precio unitario** | Precio de una unidad. |
| **Importe total** | Valor de la línea. |

### Cargos de una línea

Si a una línea se le asignan cargos adicionales, por ejemplo, de transporte o manipulación, aparece un icono en la primera columna. Selecciónelo para mostrar u ocultar la tabla de cargos. En ella figuran el identificador, el importe y el tipo de cargo, además del número de la orden de compra. Si la línea no tiene cargos, el icono no aparece.

DocBits extrae los cargos de la orden original. Para cotejarlos con los de la factura, consulte las [herramientas de conciliación de órdenes de compra](purchase-order-matching/purchase-order-matching-tools.md) y la guía para [comparar los cargos totales](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Vista previa del documento

Compare los datos extraídos con el PDF de la orden original. Si la vista previa no aparece junto a los datos del pedido, desplácese hasta debajo de las líneas.

## Orden de compra no encontrada

Si el número de la dirección de la página no corresponde a una orden de su organización, DocBits indica que no se han encontrado datos. Vuelva al [panel de órdenes de compra](purchase-order-dashboard.md) y abra una orden de la lista.

## Guías relacionadas

- [Panel de órdenes de compra](purchase-order-dashboard.md) para buscar y filtrar pedidos
- [Conciliación de órdenes de compra](purchase-order-matching/README.md) para comparar una factura con una orden de compra

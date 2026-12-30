# Pantalla de Coincidencia de Órdenes de Compra

[Revise una factura en 5 minutos](../../../practice/invoice-check.md) · [Diagnóstico por síntoma](../../../practice/diagnosis.md) · [Estado del documento](../dashboard/document-status.md)

**El pedido no coincide** · Compruebe número, proveedor y unidad. Si se concilian 50 EUR de 118 EUR, quedan 68 EUR. [Consultoría sénior · diferencias en un pedido](../../../practice/50-cases.md#chat-4)

Use **PO Matching** para comparar las líneas de orden de compra cargadas para un documento con sus líneas de factura extraídas. Los datos de la orden de compra pueden proceder de una integración con el ERP u otra importación configurada. La pantalla muestra el documento junto a las dos tablas para que pueda comprobar números, cantidades, precios y diferencias antes de guardar o exportar.

## Vincular líneas de factura con una orden de compra

El recorrido comienza con un número de orden de compra reconocido y tres líneas de factura coincidentes. Después muestra la búsqueda manual como excepción, una conexión incorrecta intencionada, una coincidencia parcial, la coincidencia automática y el guardado. Compruebe el resultado después de recargar; guardar una coincidencia no aprueba ni exporta la factura por sí solo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/es.mp4" %}

[Ver el vídeo con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/es.html)

{% hint style="info" %}
La grabación utiliza datos de prueba sintéticos con tres líneas de factura extraídas y su orden de compra. El papel, las cajas de archivo y el transporte suman 118 EUR netos. La coincidencia completa muestra 118 EUR conciliados y ningún importe pendiente.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-es.png" alt="Coincidencia completa: las tres líneas de factura están conectadas, con 118 EUR conciliados y 0 EUR pendientes."><figcaption><p>Coincidencia completa: las tres líneas de factura están conectadas, con 118 EUR conciliados y 0 EUR pendientes.</p></figcaption></figure>

## Buscar e inspeccionar una orden de compra

1. Abra la factura en **PO Matching**. Cuando se reconoce su número de orden de compra, DocBits carga la orden correspondiente. Use la búsqueda manual cuando falte el número o necesite inspeccionar otra orden.
2. Seleccione el icono de filtro junto al cuadro de búsqueda para **Keyword**, **Supplier**, **Status**, **Order Status**, fechas, rango de importes, ordenación y número de registros mostrados. Seleccione **More** para criterios adicionales. Seleccione **Apply** para buscar o **Clear** para restablecer los filtros.
3. Seleccione un número de orden de compra sobre la tabla para inspeccionar sus líneas. El icono de actualización junto al número vuelve a cargar los datos de esa orden. Una recarga puede depender de la integración configurada.
4. Compare cada línea de orden de compra con la factura y su tabla extraída. El **+** abre los detalles de coincidencia existentes; no conecta por sí solo la línea con la factura.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-es.png" alt="La búsqueda manual muestra las tres líneas de la orden de compra de prueba. Use los filtros cuando sea necesario; un número de orden reconocido no requiere una segunda búsqueda."><figcaption><p>La búsqueda manual muestra las tres líneas de la orden de compra de prueba. Use los filtros cuando sea necesario; un número de orden reconocido no requiere una segunda búsqueda.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-es.png" alt="Coincidencia parcial: el papel suministra 50 EUR conciliados; quedan 68 EUR pendientes. Una coincidencia parcial no significa un umbral fijo del cincuenta por ciento."><figcaption><p>Coincidencia parcial: el papel suministra 50 EUR conciliados; quedan 68 EUR pendientes. Una coincidencia parcial no significa un umbral fijo del cincuenta por ciento.</p></figcaption></figure>

## Vincular líneas y revisar el resultado

Cuando ambas tablas contengan líneas, conecte una línea de factura con la línea de orden de compra correspondiente arrastrándola, o use las acciones de coincidencia del menú contextual de la línea. **Auto Match** intenta conectar las líneas elegibles según las reglas de su organización. Compruebe el resultado antes de guardar: un número de artículo coincidente por sí solo no demuestra que la cantidad, el precio o las condiciones de entrega coincidan. Consulte [Herramientas de coincidencia de órdenes de compra](purchase-order-matching-tools.md) para la barra de herramientas, los controles de columna y las acciones manuales, y [Atajos de teclado](keyboard-shortcuts.md) para las acciones con teclado.

Si un documento no se ha conciliado, lea el motivo que aparece sobre el área de la orden de compra. Puede indicar que falta el número de orden de compra, que la orden no se encontró, que sus líneas no están disponibles o que la factura no tiene líneas extraídas. Corrija el documento o la configuración indicados por ese motivo. Un administrador puede inspeccionar las [reglas de coincidencia](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) y la [extracción de tablas](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) cuando no aparecen líneas de factura.

Mensajes habituales y pasos siguientes:

| Lo que ve | Qué comprobar |
| --- | --- |
| Sin número de orden de compra | Introduzca o corrija el número de la orden de compra en el documento y guarde. |
| No se encontró ninguna orden de compra | Compruebe el número y si la orden se importó a esta organización. |
| La orden se encontró pero no está conectada | Pruebe **Auto Match** o conecte las líneas manualmente tras comprobar ambas tablas. |
| Ninguna línea de la orden coincide | Compare los valores de la factura con la orden y revise el historial de coincidencias. |
| Sin líneas de factura | Compruebe la [extracción de tablas](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) antes de intentar conciliar. |
| Sin líneas de orden abiertas | Compruebe los [estados de línea consumida](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) y los estados excluidos. |

{% hint style="warning" %}
Guardar puede volver a activar la coincidencia cuando el número de orden de compra ha cambiado o se ha detectado uno nuevo. Compruebe el resultado mostrado después de guardar. Si una coincidencia no se puede guardar, lea el error que aparece en pantalla y pida a un administrador que revise las [reglas de transformación](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) y las [reglas de coincidencia](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md).
{% endhint %}

Use **Matching history** (icono de reloj, donde sus permisos lo permitan) para inspeccionar cómo se decidió una coincidencia anterior. Es una vista de solo lectura. Puede revisar qué reglas se ejecutaron y por qué un candidato no coincidió; abrir el historial no exporta el documento.

### Más de una línea por coincidencia

Una sola línea de factura puede corresponder a varias líneas de orden, o al contrario, cuando sus reglas de coincidencia lo permiten. Abra los detalles **+** de una línea para inspeccionar cualquier coincidencia múltiple existente. Compruebe la cantidad y el precio combinados, no solo una línea. Un panel de detalles vacío significa que no hay ninguna coincidencia múltiple que inspeccionar. Consulte [Herramientas de coincidencia de órdenes de compra](purchase-order-matching-tools.md) para cambiar las conexiones.

### Cantidades, diferencias y descuentos

Según la configuración, la coincidencia puede comparar la cantidad pedida, recibida o pendiente de entrega, así como el precio unitario, el número de artículo y otros campos mapeados. Una diferencia puede aceptarse si el tipo de documento tiene una tolerancia configurada. Compruebe la diferencia mostrada antes de aceptarla. La [configuración de tolerancia](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) y la [guía de descuentos](../review-quote-details/discounts.md) explican estos casos.

El área de totales, cuando está disponible, ayuda a conciliar el importe neto de la factura con las líneas coincidentes y los cargos. Si queda un **Unsettled amount**, inspeccione los valores de las líneas individuales y cualquier [elemento de coste](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) antes de exportar.

## Comprobar totales y guardar

Revise la vista previa de la factura a la derecha y compare los totales de las líneas y los posibles cargos. Para una explicación completa de las acciones de la barra de herramientas superior, consulte [Herramientas de coincidencia de órdenes de compra](purchase-order-matching-tools.md). Seleccione **Save** después de cambiar las coincidencias. Seleccione **Export** solo después de haber comprobado el documento y el resultado de la coincidencia; la flecha junto a Export muestra opciones de exportación adicionales configuradas. Su organización puede tener acciones de exportación diferentes.

La barra de herramientas de la vista previa permite moverse entre las páginas del documento, ampliar, descargar el original y abrir una vista más grande. Úsela para verificar que el número de orden de compra y los valores de las líneas aparecen realmente en la factura. Si sale con cambios de coincidencia sin guardar, pueden perderse.

Las comparaciones disponibles y los valores de tolerancia dependen de los ajustes de su tipo de documento. Lea [Reglas de coincidencia de PO Matching](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Ajustes de tolerancia](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Estados deshabilitados](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) y [Estado de línea de orden de compra consumida](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) para los ajustes de administrador. Para líneas de varios a uno, consulte [Descuentos](../review-quote-details/discounts.md) y las [Herramientas de coincidencia](purchase-order-matching-tools.md).

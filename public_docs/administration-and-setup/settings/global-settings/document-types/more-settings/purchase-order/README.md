# Orden de compra

La sección **Orden de compra** permite configurar para cada tipo de documento cómo se concilia con los pedidos de compra.

Para encontrar la configuración de una factura, por ejemplo:

1. Abra **Ajustes → Tipos de Documento**.
2. En la tarjeta **Factura**, seleccione el engranaje **Más ajustes** de la esquina superior derecha.
3. Despliegue **Orden de compra** para revisar las opciones de conciliación y validación.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-es.png" alt="Tarjeta «Factura» con el engranaje «Más ajustes» arriba a la derecha" width="800"><figcaption><p>El engranaje abre la configuración de este tipo de documento.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-es.png" alt="Sección «Orden de compra» contraída con el subtítulo «Coincidencia y validación de órdenes de compra»" width="800"><figcaption><p>Seleccione «Orden de compra» para ver las opciones de conciliación.</p></figcaption></figure>

Empiece por las reglas de coincidencia y las tolerancias y después ajuste el comportamiento en torno a la coincidencia y la exportación:

* [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md) y [Ajuste de tolerancias de órdenes de compra / Tolerancia adicional de órdenes de compra](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) definen cómo se comparan las líneas de factura y de pedido.
* [Opciones de Auto Match & Export](auto-match-and-export-options.md), [Exportar líneas de PO no coincidentes](export-not-matched-po-lines.md) y [Exportación alternativa](alternate-export.md) cubren lo que ocurre después de una coincidencia.
* [Cantidad exportada en la unidad de medida base](export-quantity-in-base-unit-of-measure.md) convierte la cantidad y el precio unitario exportados a la unidad de medida base, para la exportación a Infor ERP / SAP.
* [Tabla de PO en el Constructor de Diseño](po-table-in-layout-builder.md), [Estado de la línea de pedido consumida](consumed-po-line-status.md) y [Calcular el precio unitario del pedido](calculate-po-unit-price.md) cambian lo que los usuarios ven en la vista de coincidencia.
* [Verificación automática de actualizaciones de OC](auto-check-for-po-updates.md), [Estados de pedidos excluidos de la conciliación](purchase-order-disable-statuses.md) y [Actualizar Estado de Orden de Compra de Documentos](update-document-purchase-order-status.md) controlan cómo se mantienen actualizados los datos y los estados del pedido de compra.
* [Mapa de Números de Artículos de Proveedores - Documentación para Administradores](supplier-item-number-map-admin-documentation.md) y la página general [Orden de compra](purchase-order.md) ofrecen más contexto.

La configuración puede afectar a documentos en producción. Compruebe los cambios con un documento de prueba antes de guardarlos en producción.

Esta descripción general muestra dónde encontrar la configuración. No verifica una coincidencia de PO ni una exportación completadas.

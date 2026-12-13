# Exportación automática con coincidencia del PO del 100%

## Descripción general

El interruptor **Coincidencia y exportación automática de PO 100%** decide si **Auto Match** en la pantalla de PO matching también puede exportar la factura. Es un interruptor para toda la organización y permanece desactivado hasta que usted lo active. El pedido de compra es solo la referencia de comparación; este ajuste no exporta el propio pedido.

## Qué hace

Con el interruptor **activado**, al abrir la pantalla de PO matching de una factura (desde el botón **PO** de la pantalla de validación o desde el Dashboard) la comparación se inicia automáticamente. Cuando el resultado es una coincidencia completa (o el estado «no matchable PO lines») y no hay ningún importe pendiente, DocBits exporta la factura de inmediato, sin otro clic. Con el interruptor **desactivado**, esta acción no exporta nada; el usuario comprueba la coincidencia y exporta manualmente. La comprobación también se aplica en el servidor: una solicitud de exportación que se apoya en Auto Match se rechaza mientras el interruptor esté desactivado.

El interruptor **no** cambia la exportación automática durante la importación ni en un flujo de trabajo de DocFlow. Allí deciden el resultado del PO matching y los ajustes del tipo de documento. Para un tipo de documento, el permiso **Auto Match and Export permission** (tipo de documento **More settings → Purchase Order**) es un segundo control de esta acción; por ello, compruebe ambos cuando una factura no se exporte como se espera.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-es.png" alt="La página Pedido y Finanzas con la tarjeta Orden de compra abierta; Coincidencia y exportación automática de PO 100% es el primer interruptor."><figcaption><p><strong>Coincidencia y exportación automática de PO 100%</strong> es el primer interruptor de la tarjeta Orden de compra.</p></figcaption></figure>

{% hint style="warning" %}
Con esta opción activada, las facturas que cumplen las condiciones se exportan sin una comprobación manual adicional de la coincidencia con el PO. Asegúrese de que sus criterios de PO matching sean fiables antes de activarla. El ajuste está desactivado mientras no lo active.
{% endhint %}

## Ventajas

Menos pasos manuales para las facturas que coinciden completamente con su PO: la comparación y la exportación se realizan en una sola acción.

## Uso

1. **Activar la función:**
   * Vaya a **Ajustes** → **Módulo** → **Pedido y Finanzas** → **Orden de compra** (grupo **Procesamiento de documentos** de la barra lateral). Solo los administradores pueden abrir esta página.
   * Active **Coincidencia y exportación automática de PO 100%** con el interruptor. Se guarda al instante; no hay botón **Save**.
2. **Supervisar el procesamiento:**
   * Abra la pantalla de PO matching de una factura y revise su estado de coincidencia y de exportación.
   * Si no se exporta pese a una coincidencia del 100%, revise la configuración de exportación del tipo de documento, el **Auto Match and Export permission** y las tareas pendientes.
3. **Revisar la configuración:**
   * Compruebe que los criterios de PO matching y los ajustes de exportación reflejen el flujo previsto.
   * Revise periódicamente las facturas exportadas y las excepciones.

## Cuándo utilizarla

Úsela para grandes volúmenes de compras habituales con cantidades y precios estables, por ejemplo entregas recurrentes de los mismos proveedores, y cuando las facturas con coincidencia completa deban exportarse sin una comprobación adicional. El interruptor está pensado para un administrador de finanzas que confía en las reglas de PO matching.

**Guías relacionadas** · [Módulo](README.md)

# Verificación automática de actualizaciones de OC

Los pedidos de compra cambian en su ERP después de que DocBits los haya cargado: se añaden líneas, se ajustan cantidades o precios, u otras facturas consumen parte del pedido. **Auto check for PO updates** (verificación automática de actualizaciones de OC) garantiza que quienes concilian una factura trabajen con los datos actuales del pedido de compra y no con una copia obsoleta.

## Dónde encontrarlo

**Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el icono de engranaje (**Más ajustes**) en la tarjeta del tipo de documento, abra la sección **Orden de compra** y active **Auto check for PO updates**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Interruptor Auto check for PO updates activado, con una flecha que lo señala"><figcaption><p>El interruptor <strong>Auto check for PO updates</strong> en la sección Orden de compra.</p></figcaption></figure></div>

## Qué ocurre cuando está activado

Cada vez que un usuario abre la pantalla **Conciliación de órdenes de compra** de un documento, DocBits compara los datos del pedido de compra almacenados en el documento con los datos actuales del pedido. Un pedido de compra se considera **actualizado** cuando:

* el número de líneas es distinto, o
* una línea ha cambiado desde que se cargó, o su precio unitario calculado es diferente.

La cantidad consumida de las líneas (cuánto de cada línea ya está conciliado con otros documentos) se actualiza en silencio y no cuenta como actualización.

Para un pedido de compra actualizado aparece un **icono de información** junto al icono de actualizar, al lado del número del pedido. El icono indica al usuario que debe actualizar el pedido de compra antes de tomar decisiones.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Número de pedido de compra con una flecha que señala el icono de información junto al icono de actualizar"><figcaption><p>El icono de información junto al icono de actualizar marca un pedido de compra actualizado.</p></figcaption></figure></div>

Para cargar los datos actuales, haga clic en el **icono de actualizar** junto al número del pedido de compra.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Número de pedido de compra con una flecha que señala el icono de actualizar"><figcaption><p>Haga clic en el icono de actualizar para cargar los datos actuales del pedido de compra.</p></figcaption></figure></div>

## Actualizar automáticamente

Cuando **Auto check for PO updates** está activado, debajo aparece un segundo interruptor, **Auto update PO data**. Con **Auto update PO data** activado, DocBits actualiza por sí mismo los pedidos de compra modificados y ejecuta de nuevo la conciliación automática del pedido, de modo que los usuarios no tienen que hacer clic en el icono de actualizar. Mientras un pedido de compra espera a ser actualizado, la exportación automática del documento queda retenida.

## Cuándo usarlo

* Actívelo si los pedidos de compra de su ERP cambian con frecuencia entre la recepción de la factura y la conciliación.
* Déjelo desactivado si los pedidos de compra son estables. La comprobación añade una consulta de los datos actuales del pedido cada vez que se abre la pantalla de conciliación.

{% hint style="warning" %}
Una actualización sustituye los datos del pedido de compra del documento por los datos actuales del ERP. Compruebe el resultado de la conciliación después de una actualización, especialmente cuando **Auto update PO data** está activado.
{% endhint %}

**Guías relacionadas** · [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md) · [Definir la referencia de tolerancias y comparación PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

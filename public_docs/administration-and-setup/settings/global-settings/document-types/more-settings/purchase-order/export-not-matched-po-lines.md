# Exportar líneas de PO no coincidentes

De forma predeterminada, solo se exportan las líneas de pedido de compra que están emparejadas con una línea del documento. Active **Export Not Matched PO Lines** cuando la exportación deba contener **todas** las líneas del pedido de compra, incluidas las líneas que el proveedor no confirmó ni facturó. La opción no crea coincidencias adicionales. Al activarla, las líneas no coincidentes también se envían a la exportación a Infor ERP / SAP, así que compruebe el proceso de recepción antes de habilitarla.

## Dónde encontrarlo

Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el icono de engranaje (**Más ajustes**) en la tarjeta del tipo de documento, abra la sección **Orden de compra** y active **Export Not Matched PO Lines**.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="Ajuste Export not matched PO lines mostrado como interruptor desactivado, con una flecha que lo señala"><figcaption><p>El interruptor <strong>Export Not Matched PO Lines</strong> (mostrado desactivado).</p></figcaption></figure>

## Cómo funciona

* **Cuando está desactivado**, solo se exportan las líneas de pedido de compra que están emparejadas con una línea del documento.
* **Cuando está activado**, se exportan todas las líneas de pedido de compra, aunque no estén emparejadas.

## Ejemplo

Un pedido de compra tiene tres líneas, pero el proveedor envía una confirmación de pedido con solo una línea, y usted empareja esa línea con una línea del pedido de compra. Las dos líneas restantes del pedido de compra son:

* **excluidas de la exportación** si el ajuste está desactivado,
* **incluidas en la exportación** si el ajuste está activado.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-es-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-es-light-20261029.png" alt="Comprender el alcance de la exportación con tres líneas de pedido de compra"></picture><figcaption><p>El alcance de la exportación con tres líneas de pedido de compra, una de ellas emparejada.</p></figcaption></figure>

**Guías relacionadas** · [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md) · [Definir la referencia de tolerancias y comparación PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

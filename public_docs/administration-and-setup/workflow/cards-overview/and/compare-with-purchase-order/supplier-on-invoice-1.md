---
hidden: true
---

# Proveedor en factura

<figure><img src="../../../../../.gitbook/assets/workflow-card-qa-20261021-card-f5b5666e94fe-es.png" alt="Campos de la tarjeta en la versión mostrada. Los campos aún no están configurados." width="563"><figcaption><p>Campos de la tarjeta en la versión mostrada. Los campos aún no están configurados.</p></figcaption></figure>

## **Propósito**

Esta tarjeta de DocBits permite una comparación detallada, comparando el proveedor de la factura con el de la confirmación de pedido. Debe garantizarse que el proveedor que emitió la factura sea el mismo que el de la confirmación de pedido.

## **Funcionalidad:**

* **Proveedor en factura Proveedor en orden de compra:** Esta tarjeta comprueba si el proveedor de la factura es el mismo que el de la confirmación de pedido o no.
* **Valor del operador:** Los usuarios pueden establecer condiciones específicas como: si el proveedor que emitió la factura es el mismo que el de la orden de compra o no. Los operadores disponibles incluyen:
  * **Is (=):** Comprueba si el proveedor de la factura coincide con el proveedor de la confirmación de pedido.
  * **No es (≠):** Garantiza que el proveedor que emitió la factura sea el mismo que el de la confirmación de pedido.

## **Uso:**

Esta tarjeta resulta útil para garantizar que todo el proceso se gestione con el mismo proveedor y que todo encaje. Esto garantiza que, si hay discrepancias, se preste atención a comprobarlas y no se pague la factura a un proveedor incorrecto que no tiene nada que ver con el pedido y la confirmación de pedido.

## **Ejemplo de escenario:**

* Se realiza un pedido, luego llega la confirmación de pedido y, a continuación, se emite la factura. Todo el proceso de pedido se lleva a cabo con un proveedor. Si no es así, la tarjeta puede determinar de inmediato que hay discrepancias entre los proveedores y, de este modo, garantiza que no se realicen pagos incorrectos y que la factura solo se realice con el proveedor que también participó en todo el proceso.

Al usar la tarjeta "Supplier on Invoice … Supplier on Purchase Order", las empresas pueden automatizar la verificación de los proveedores que emiten facturas y las confirmaciones de pedido asociadas.

**Guías relacionadas** · [Definir la referencia de tolerancias y comparación PO](../../../workflow-learning-path/tolerances-and-po.md) · [Tarjetas coincidentes de PO: guía completa](../../po-matching-complete-guide.md)

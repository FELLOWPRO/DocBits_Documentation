# Líneas de impuestos

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Gestiona las discrepancias en los importes de impuestos entre la factura y la orden de compra.

## Acción:

La asignación de ejemplo ajusta las líneas de impuestos según las tasas y los importes de impuestos aprobados. Compruebe el resultado con sus requisitos fiscales aplicables.

## Ejemplo:

* **Orden de compra (PO):**
  * Importe del subtotal: 10 000,00 USD
  * Tasa de impuesto: 8 %
  * Importe de impuesto esperado: 800,00 USD
  * Importe total con impuesto: 10 800,00 USD
* **Factura recibida:**
  * Importe del subtotal: 10 000,00 USD
  * Tasa de impuesto: 10 % (discrepancia)
  * Importe de impuesto facturado: 1 000,00 USD
  * Importe total con impuesto: 11 000,00 USD

Dado que la tasa de impuesto de la factura (10 %) difiere de la tasa esperada (8 %) y no está aprobada, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la tasa de impuesto facturada:** La asignación de ejemplo no acepta la tasa del 10 % porque no coincide con la tasa aprobada en la orden de compra.
2. **Ajustar la tasa de impuesto:** La asignación de ejemplo ajusta la tasa de impuesto a la tasa aprobada de la orden de compra.
   * Tasa de impuesto ajustada = 8 % (de la PO)
3. **Recalcular el importe del impuesto:** La asignación de ejemplo recalcula el importe del impuesto con la tasa ajustada:
   * **Importe de impuesto corregido = Importe del subtotal × Tasa de impuesto ajustada**
   * **Importe de impuesto corregido = 10 000,00 USD × 8 % = 800,00 USD**
4. **Recalcular el importe total:** La asignación de ejemplo recalcula el importe total con impuesto:
   * **Importe total corregido con impuesto = Importe del subtotal + Importe de impuesto corregido**
   * **Importe total corregido con impuesto = 10 000,00 USD + 800,00 USD = 10 800,00 USD**
5. **Asignar la diferencia:** Si la asignación de exportación lo prevé, el impuesto cobrado de más puede asignarse a una nota de crédito o de débito:
   * **Impuesto cobrado de más = Importe de impuesto de la factura original - Importe de impuesto corregido**
   * **Impuesto cobrado de más = 1 000,00 USD - 800,00 USD = 200,00 USD**
6. **Procesar la factura:** La asignación de ejemplo procesa la factura con el importe de impuesto corregido de 800,00 USD y el importe total de 10 800,00 USD y, si está asignado, gestiona la discrepancia de impuesto de 200,00 USD como nota de crédito o de débito.

# Caso 11b: exceso de cantidad y precio fuera de tolerancia rechazados

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad excede el rango aceptable (positivo) y se rechaza, y el precio unitario también está fuera de tolerancia y se rechaza.

## Acción:

La asignación de ejemplo ajusta la cantidad y el precio unitario para que coincidan con los niveles aprobados de la orden de compra, rechaza cualquier exceso y procesa la transacción.

## Ejemplo:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $50.00 per unit
  * Total Amount: $10,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $55.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $12,100.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Dado que tanto la cantidad (220 unidades) como el precio unitario ($55.00) exceden los límites de tolerancia aceptables y ninguno ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la cantidad en exceso:** La asignación de ejemplo no acepta la cantidad facturada de 220 unidades y la ajusta para que coincida con la orden de compra original.
   * Adjusted Quantity = 200 units (from PO)
2. **Rechazar el precio unitario de la factura:** La asignación de ejemplo no acepta el precio unitario facturado de $55.00 y lo ajusta para que coincida con la orden de compra original.
   * Adjusted Unit Price = $50.00 per unit (from PO)
3. **Recalcular el monto total:** La asignación de ejemplo calcula el monto total utilizando la cantidad ajustada y el precio unitario:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 200 units × $50.00 per unit = $10,000.00**
4. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total corregido de $10,000.00, rechazando la cantidad excedente y el precio unitario mayor.

# Caso 11a: exceso de cantidad rechazado; precio dentro de tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad en la factura excede el rango aceptable (positivo) y se rechaza, pero el precio unitario está dentro de la tolerancia.

## Acción:

La asignación de ejemplo ajusta la cantidad al nivel aprobado, mantiene el precio unitario y procesa la transacción. Cualquier exceso de cantidad se rechaza y no se factura.

## Ejemplo:

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit Price: $8.00 per unit
  * Total Amount: $800.00
* **Invoice Received:**
  * Quantity: 110 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $8.00 per unit (within tolerance)
  * Total Amount: $880.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Dado que la cantidad (110 unidades) excede el límite de tolerancia aceptable (variación positiva del 10%) y no está aprobada, pero el precio unitario ($8.00) está dentro de la tolerancia, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la cantidad en exceso:** La asignación de ejemplo rechaza la cantidad que excede el nivel de tolerancia aprobado.
2. **Ajustar la cantidad:** La asignación de ejemplo ajusta la cantidad para que coincida con el nivel aprobado especificado en la orden de compra.
   * Approved Quantity = 100 units (from PO)
3. **Mantener el precio unitario:** El precio unitario de $8.00 por unidad está dentro de la tolerancia y permanece sin cambios.
4. **Recalcular el monto total:** La asignación de ejemplo calcula el monto total utilizando la cantidad aprobada y el precio unitario aceptado:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 100 units × $8.00 per unit = $800.00**
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total ajustado de $800.00, reflejando solo la cantidad aprobada y el precio unitario. La cantidad sobrante de 10 unidades se rechaza y no se factura.

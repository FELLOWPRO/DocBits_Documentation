# Caso 10b: desviación negativa de cantidad y precio fuera de tolerancia rechazados

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Tanto la cantidad como el precio unitario están fuera de tolerancia y ninguno de los dos ha sido aprobado.

## Acción:

La asignación de ejemplo rechaza los datos de la factura, ajusta los valores para que coincidan con la orden de compra y, cuando la asignación de exportación lo prevé, asigna la diferencia a una nota de débito o de crédito.

## Ejemplo:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Dado que tanto la cantidad (140 unidades) como el precio unitario ($33.00) están fuera de los límites de tolerancia aceptables y ninguno ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar los datos de la factura:** La asignación de ejemplo no acepta la cantidad facturada o el precio unitario debido a su desviación de los límites de tolerancia.
2. **Ajustar la cantidad:** La asignación de ejemplo ajusta la cantidad para que coincida con la cantidad de la orden de compra original.
   * Adjusted Quantity = 150 units (from PO)
3. **Ajustar el precio unitario:** La asignación de ejemplo ajusta el precio unitario para que coincida con el precio unitario de la orden de compra original.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Recalcular el monto total:** La asignación de ejemplo vuelve a calcular el monto total utilizando la cantidad ajustada y el precio unitario:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Asignar la diferencia:** Como el total de la factura original era mayor que el total corregido, el importe cobrado de más puede asignarse a una nota de débito o de crédito si la asignación de exportación lo prevé.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total corregido de $4,500.00 y, donde esté asignado, trata el cobro de más de $120.00 como una nota de débito o de crédito.

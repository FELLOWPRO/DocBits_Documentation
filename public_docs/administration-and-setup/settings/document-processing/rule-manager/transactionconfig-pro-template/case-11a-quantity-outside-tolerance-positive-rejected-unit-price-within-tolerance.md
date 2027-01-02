# Caso 11a: exceso de cantidad rechazado; precio dentro de tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad en la factura excede el rango aceptable (positivo) y se rechaza, pero el precio unitario está dentro de la tolerancia.

## Acción:

La asignación de ejemplo ajusta la cantidad al nivel aprobado, mantiene el precio unitario y procesa la transacción. Cualquier exceso de cantidad se rechaza y no se factura.

## Ejemplo:

* **Orden de compra:**
  * Cantidad: 100 unidades
  * Precio unitario: 8,00 USD por unidad
  * Monto total: 800,00 USD
* **Factura recibida:**
  * Cantidad: 110 unidades — 10 % por encima del valor de la orden de compra, fuera de la tolerancia configurada de ±5 %. Se rechaza la desviación.
  * Precio unitario: 8,00 USD por unidad (dentro de la tolerancia)
  * Monto total: 880,00 USD
* **Límites de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que la cantidad (110 unidades) excede el límite de tolerancia aceptable (variación positiva del 10 %) y no está aprobada, pero el precio unitario (8,00 USD) está dentro de la tolerancia, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la cantidad en exceso:** La asignación de ejemplo rechaza la cantidad que excede el nivel de tolerancia aprobado.
2. **Ajustar la cantidad:** La asignación de ejemplo ajusta la cantidad para que coincida con el nivel aprobado especificado en la orden de compra.
   * Cantidad aprobada = 100 unidades (según la orden de compra)
3. **Mantener el precio unitario:** El precio unitario de 8,00 USD por unidad está dentro de la tolerancia y permanece sin cambios.
4. **Recalcular el monto total:** La asignación de ejemplo calcula el monto total utilizando la cantidad aprobada y el precio unitario aceptado:
   * **Monto total = Cantidad aprobada × Precio unitario**
   * **Monto total = 100 unidades × 8,00 USD por unidad = 800,00 USD**
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total ajustado de 800,00 USD, reflejando solo la cantidad aprobada y el precio unitario. La cantidad sobrante de 10 unidades se rechaza y no se factura.

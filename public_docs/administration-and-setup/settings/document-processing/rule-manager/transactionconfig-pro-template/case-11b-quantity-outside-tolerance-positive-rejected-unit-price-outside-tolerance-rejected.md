# Caso 11b: exceso de cantidad y precio fuera de tolerancia rechazados

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad excede el rango aceptable (positivo) y se rechaza, y el precio unitario también está fuera de tolerancia y se rechaza.

## Acción:

La asignación de ejemplo ajusta la cantidad y el precio unitario para que coincidan con los niveles aprobados de la orden de compra, rechaza cualquier exceso y procesa la transacción.

## Ejemplo:

* **Orden de compra:**
  * Cantidad: 200 unidades
  * Precio unitario: 50,00 USD por unidad
  * Monto total: 10 000,00 USD
* **Factura recibida:**
  * Cantidad: 220 unidades — 10 % por encima del valor de la orden de compra, fuera de la tolerancia configurada de ±5 %. Se rechaza la desviación.
  * Precio unitario: 55,00 USD por unidad — 10 % por encima del valor de la orden de compra, fuera de la tolerancia configurada de ±2 %. Se rechaza la desviación.
  * Monto total: 12 100,00 USD
* **Límites de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que tanto la cantidad (220 unidades) como el precio unitario (55,00 USD) exceden los límites de tolerancia aceptables y ninguno ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la cantidad en exceso:** La asignación de ejemplo no acepta la cantidad facturada de 220 unidades y la ajusta para que coincida con la orden de compra original.
   * Cantidad ajustada = 200 unidades (según la orden de compra)
2. **Rechazar el precio unitario de la factura:** La asignación de ejemplo no acepta el precio unitario facturado de 55,00 USD y lo ajusta para que coincida con la orden de compra original.
   * Precio unitario ajustado = 50,00 USD por unidad (según la orden de compra)
3. **Recalcular el monto total:** La asignación de ejemplo calcula el monto total utilizando la cantidad ajustada y el precio unitario:
   * **Monto total corregido = Cantidad ajustada × Precio unitario ajustado**
   * **Monto total corregido = 200 unidades × 50,00 USD por unidad = 10 000,00 USD**
4. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total corregido de 10 000,00 USD, rechazando la cantidad excedente y el precio unitario mayor.

# Caso 10a: desviación negativa de cantidad rechazada; precio dentro de tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad está por debajo del rango aceptable (tolerancia negativa) y no está aprobada, aunque el precio unitario está dentro de la tolerancia.

## Acción:

La asignación de ejemplo ajusta la cantidad para que coincida con el nivel aprobado, manteniendo constante el precio unitario. La transacción se procesa en consecuencia.

## Ejemplo:

* **Orden de compra:**
  * Cantidad: 150 unidades
  * Precio unitario: 20,00 USD por unidad
  * Monto total: 3 000,00 USD
* **Factura recibida:**
  * Cantidad: 140 unidades — 6,67 % por debajo del valor de la orden de compra, fuera de la tolerancia configurada de ±5 %. Se rechaza la desviación.
  * Precio unitario: 20,00 USD por unidad (dentro de la tolerancia)
  * Monto total: 2 800,00 USD
* **Límites de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que la cantidad (140 unidades) está por debajo del límite de tolerancia aceptable (variación negativa de -6,67 %) y no está aprobada, pero el precio unitario (20,00 USD) está dentro de la tolerancia, la asignación de ejemplo hace lo siguiente:

1. **Rechazar la cantidad inferior:** La asignación de ejemplo no acepta la cantidad inferior porque está fuera del rango de tolerancia aprobado.
2. **Ajustar la cantidad:** La asignación de ejemplo ajusta la cantidad para que coincida con el nivel aprobado especificado en la orden de compra.
   * Cantidad aprobada = 150 unidades (según la orden de compra)
3. **Mantener el precio unitario:** El precio unitario de 20,00 USD por unidad está dentro de la tolerancia y permanece sin cambios.
4. **Recalcular el monto total:** La asignación de ejemplo calcula el monto total utilizando la cantidad aprobada y el precio unitario aceptado:
   * **Monto total = Cantidad aprobada × Precio unitario**
   * **Monto total = 150 unidades × 20,00 USD por unidad = 3 000,00 USD**
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total ajustado de 3 000,00 USD, reflejando la cantidad aprobada y el precio unitario. Se espera que el proveedor facture la cantidad total aprobada.

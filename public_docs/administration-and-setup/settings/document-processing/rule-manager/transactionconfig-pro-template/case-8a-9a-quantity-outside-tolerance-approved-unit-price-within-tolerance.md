# Casos 8a, 9a: Cantidad fuera de la tolerancia (aprobada), precio unitario dentro de la tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad de la factura está fuera de la tolerancia aceptable, pero ha sido aprobada, mientras que el precio unitario sigue dentro de la tolerancia.

## Acción:

La asignación de ejemplo acepta la cantidad aprobada y el precio unitario según la factura y procesa la transacción en consecuencia.

## Ejemplo:

* **Orden de compra (PO):**
  * Cantidad: 150 unidades
  * Precio unitario: 12,00 USD por unidad
  * Importe total: 1 800,00 USD
* **Factura recibida:**
  * Cantidad: 160 unidades — 6,67 % por encima del valor de la PO, fuera de la tolerancia configurada de ±5 %; aprobada.
  * Precio unitario: 12,00 USD por unidad (dentro de la tolerancia)
  * Importe total: 1 920,00 USD
* **Niveles de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que la cantidad (160 unidades) supera el límite de tolerancia aceptable pero ha sido aprobada, y que el precio unitario (12,00 USD) está dentro del rango aceptable, la asignación de ejemplo hace lo siguiente:

1. **Aceptar la cantidad aprobada:** La asignación de ejemplo reconoce que la cantidad ha sido aprobada a pesar de estar fuera del rango de tolerancia normal.
2. **Aceptar el precio unitario:** El precio unitario de 12,00 USD por unidad está dentro de la tolerancia aceptable, por lo que se acepta tal como se facturó.
3. **Procesar la transacción:** La asignación de ejemplo calcula el importe total con la cantidad aprobada y el precio unitario:
   * **Importe total = Cantidad × Precio unitario**
   * **Importe total = 160 unidades × 12,00 USD por unidad = 1 920,00 USD**
4. **Finalizar la factura:** La asignación de ejemplo procesa la factura con el importe total de 1 920,00 USD, que refleja la cantidad aprobada y el precio unitario aceptado.

# Casos 12, 13: Línea de recargo - Recargo por unidad dentro de la tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

El recargo por unidad de la factura está dentro del rango de tolerancia aceptable en comparación con la orden de compra.

## Acción:

La asignación de ejemplo acepta el recargo por unidad tal como se facturó y procesa la transacción sin ajustes.

## Ejemplo:

* **Orden de compra (PO):**
  * Recargo por unidad: 5,00 USD
  * Cantidad: 500 unidades
  * Importe total del recargo: 2 500,00 USD
* **Factura recibida:**
  * Recargo por unidad: 5,10 USD — 2 % por encima del valor de la PO, dentro de la tolerancia configurada de ±3 %.
  * Cantidad: 500 unidades
  * Importe total del recargo: 2 550,00 USD
* **Niveles de tolerancia:**
  * Tolerancia del recargo por unidad: ±3 %

Dado que el recargo por unidad (5,10 USD) está dentro del rango de tolerancia aceptable del 3 % en comparación con la orden de compra, la asignación de ejemplo hace lo siguiente:

1. **Aceptar el recargo por unidad:** La asignación de ejemplo acepta el recargo facturado por unidad de 5,10 USD, ya que se encuentra dentro del límite de tolerancia definido.
2. **Procesar la transacción:** La asignación de ejemplo procesa la factura con el importe total del recargo calculado a partir del recargo facturado por unidad y la cantidad:
   * **Importe total del recargo = Cantidad × Recargo por unidad**
   * **Importe total del recargo = 500 unidades × 5,10 USD = 2 550,00 USD**
3. **Finalizar la factura:** La asignación de ejemplo procesa la transacción sin ningún ajuste y acepta la factura tal como está.

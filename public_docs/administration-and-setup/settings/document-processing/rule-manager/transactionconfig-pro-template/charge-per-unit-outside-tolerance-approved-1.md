# Caso 14: Línea de recargo - Recargo por unidad fuera de la tolerancia (Aprobado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

El recargo por unidad está fuera de la tolerancia, pero ha sido aprobado.

## Acción:

La asignación de ejemplo acepta el recargo por unidad y aplica los cargos aprobados, procesando la transacción en consecuencia.

## Ejemplo:

* **Orden de compra (PO):**
  * Recargo por unidad: 4,50 USD
  * Cantidad: 1 000 unidades
  * Importe total del recargo: 4 500,00 USD
* **Factura recibida:**
  * Recargo por unidad: 5,00 USD — 11,11 % por encima del valor de la PO, fuera de la tolerancia configurada de ±5 %; aprobado.
  * Cantidad: 1 000 unidades
  * Importe total del recargo: 5 000,00 USD
* **Niveles de tolerancia:**
  * Tolerancia del recargo por unidad: ±5 %

Dado que el recargo por unidad (5,00 USD) está fuera del rango de tolerancia aceptable del 5 % pero ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Aceptar el recargo por unidad aprobado:** La asignación de ejemplo acepta el recargo facturado por unidad de 5,00 USD, ya que ha sido aprobado a pesar de superar el límite de tolerancia.
2. **Procesar la transacción:** La asignación de ejemplo procesa la factura con el recargo por unidad aprobado y la cantidad:
   * **Importe total del recargo = Cantidad × Recargo por unidad aprobado**
   * **Importe total del recargo = 1 000 unidades × 5,00 USD = 5 000,00 USD**
3. **Finalizar la factura:** La asignación de ejemplo procesa la transacción con los cargos aprobados, que reflejan el importe total de 5 000,00 USD.

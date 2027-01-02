# Caso 14: Recargo de cabecera - Recargo por unidad fuera de la tolerancia (Aprobado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

El recargo de cabecera por unidad está fuera de la tolerancia, pero ha sido aprobado.

## Acción:

La asignación de ejemplo procesa el recargo por unidad aprobado y lo aplica a la transacción.

## Ejemplo:

* **Orden de compra (PO):**
  * Recargo de cabecera por unidad: 2,50 USD
  * Cantidad: 2 000 unidades
  * Importe total del recargo de cabecera: 5 000,00 USD
* **Factura recibida:**
  * Recargo de cabecera por unidad: 3,00 USD — 20 % por encima del valor de la PO, fuera de la tolerancia configurada de ±5 %; aprobado.
  * Cantidad: 2 000 unidades
  * Importe total del recargo de cabecera: 6 000,00 USD
* **Niveles de tolerancia:**
  * Tolerancia del recargo de cabecera por unidad: ±5 %

Dado que el recargo de cabecera por unidad (3,00 USD) supera el rango de tolerancia aceptable del 5 % pero ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Aceptar el recargo de cabecera por unidad aprobado:** La asignación de ejemplo acepta el recargo de cabecera facturado por unidad de 3,00 USD, ya que ha sido aprobado a pesar de superar el límite de tolerancia.
2. **Procesar el recargo de cabecera:** La asignación de ejemplo procesa la factura con el recargo por unidad aprobado y la cantidad:
   * **Importe total del recargo de cabecera = Cantidad × Recargo de cabecera por unidad aprobado**
   * **Importe total del recargo de cabecera = 2 000 unidades × 3,00 USD = 6 000,00 USD**
3. **Finalizar la factura:** La asignación de ejemplo procesa la transacción con los cargos aprobados, que reflejan el importe total de 6 000,00 USD.

# Caso 15: Recargo de cabecera - Recargo por unidad fuera de la tolerancia (Rechazado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

El recargo de cabecera por unidad está fuera de la tolerancia y no se ha aprobado.

## Acción:

La asignación de ejemplo ajusta el recargo de cabecera al de la orden de compra, procesa la transacción en consecuencia y, si la asignación de exportación lo prevé, asigna la diferencia a una nota de débito o de crédito.

## Ejemplo:

* **Orden de compra (PO):**
  * Recargo de cabecera por unidad: 4,00 USD
  * Cantidad: 1 500 unidades
  * Importe total del recargo de cabecera: 6 000,00 USD
* **Factura recibida:**
  * Recargo de cabecera por unidad: 5,00 USD — 25 % por encima del valor de la PO, fuera de la tolerancia configurada de ±5 %; rechazado.
  * Cantidad: 1 500 unidades
  * Importe total del recargo de cabecera: 7 500,00 USD
* **Niveles de tolerancia:**
  * Tolerancia del recargo de cabecera por unidad: ±5 %

Dado que el recargo de cabecera por unidad (5,00 USD) supera el rango de tolerancia aceptable del 5 % y no se ha aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar el recargo de cabecera facturado por unidad:** La asignación de ejemplo no acepta el recargo de cabecera facturado por unidad de 5,00 USD porque la desviación supera el límite de tolerancia.
2. **Ajustar el recargo de cabecera por unidad:** La asignación de ejemplo ajusta el recargo por unidad al de la orden de compra original o al recargo por unidad aprobado:
   * Recargo de cabecera por unidad ajustado = 4,00 USD (de la PO)
3. **Recalcular el importe total del recargo de cabecera:** La asignación de ejemplo recalcula el importe total del recargo a partir del recargo por unidad ajustado:
   * **Importe total corregido del recargo de cabecera = Cantidad × Recargo de cabecera por unidad ajustado**
   * **Importe total corregido del recargo de cabecera = 1 500 unidades × 4,00 USD = 6 000,00 USD**
4. **Asignar la diferencia:** Como el total de la factura original era superior al total corregido, el importe cobrado de más puede asignarse a una nota de débito o de crédito si la asignación de exportación lo prevé:
   * **Importe cobrado de más = Total de la factura original - Importe total corregido del recargo de cabecera**
   * **Importe cobrado de más = 7 500,00 USD - 6 000,00 USD = 1 500,00 USD**
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con el importe total corregido del recargo de 6 000,00 USD y, si está asignado, gestiona el cobro de más de 1 500,00 USD como nota de débito o de crédito.

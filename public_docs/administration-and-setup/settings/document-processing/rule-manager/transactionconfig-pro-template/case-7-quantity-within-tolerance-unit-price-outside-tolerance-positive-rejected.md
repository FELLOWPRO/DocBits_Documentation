# Caso 7: Cantidad dentro de la tolerancia, precio unitario fuera de la tolerancia (desviación positiva rechazada)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad está dentro de la tolerancia, pero el precio unitario supera el rango aceptable (tolerancia positiva) y no está aprobado.

## Acción:

La asignación de ejemplo rechaza el precio unitario de la factura, lo ajusta al de la orden de compra y, si la asignación de exportación lo prevé, asigna el importe cobrado de más a una nota de débito o de crédito.

## Ejemplo:

* **Orden de compra (PO):**
  * Cantidad: 200 unidades
  * Precio unitario: 15,00 USD por unidad
  * Importe total: 3 000,00 USD
* **Factura recibida:**
  * Cantidad: 198 unidades — 1 % por debajo del valor de la PO, dentro de la tolerancia configurada de ±2 %.
  * Precio unitario: 17,00 USD por unidad — 13,33 % por encima del valor de la PO, fuera de la tolerancia configurada de ±1 %; rechazado.
  * Importe total: 3 366,00 USD
* **Niveles de tolerancia:**
  * Tolerancia de cantidad: ±2 %
  * Tolerancia de precio unitario: ±1 %

Dado que la cantidad (198 unidades) está dentro del rango de tolerancia aceptable, pero el precio unitario (17,00 USD) supera la tolerancia aceptable y no está aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar el precio unitario de la factura:** La asignación de ejemplo no acepta el precio unitario facturado de 17,00 USD.
2. **Ajustar el precio unitario:** La asignación de ejemplo ajusta el precio unitario al de la orden de compra original.
   * Precio unitario ajustado = 15,00 USD (de la PO)
3. **Calcular el importe total corregido:** Con el precio unitario ajustado, la asignación de ejemplo recalcula el importe total.
   * **Importe total corregido = Cantidad × Precio unitario ajustado**
   * **Importe total corregido = 198 unidades × 15,00 USD por unidad = 2 970,00 USD**
4. **Asignar la diferencia:** Si la asignación de exportación lo prevé, el importe cobrado de más puede asignarse a una nota de débito o de crédito.
   * **Importe cobrado de más = Total de la factura original - Importe total corregido**
   * **Importe cobrado de más = 3 366,00 USD - 2 970,00 USD = 396,00 USD**
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con el importe total corregido de 2 970,00 USD y, si está asignado, gestiona el cobro de más de 396,00 USD como nota de débito o de crédito.

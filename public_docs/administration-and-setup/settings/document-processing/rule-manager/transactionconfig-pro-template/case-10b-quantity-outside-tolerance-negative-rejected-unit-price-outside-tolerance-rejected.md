# Caso 10b: desviación negativa de cantidad y precio fuera de tolerancia rechazados

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Tanto la cantidad como el precio unitario están fuera de tolerancia y ninguno de los dos ha sido aprobado.

## Acción:

La asignación de ejemplo rechaza los datos de la factura, ajusta los valores para que coincidan con la orden de compra y, cuando la asignación de exportación lo prevé, asigna la diferencia a una nota de débito o de crédito.

## Ejemplo:

* **Orden de compra:**
  * Cantidad: 150 unidades
  * Precio unitario: 30,00 USD por unidad
  * Monto total: 4 500,00 USD
* **Factura recibida:**
  * Cantidad: 140 unidades — 6,67 % por debajo del valor de la orden de compra, fuera de la tolerancia configurada de ±5 %. Se rechaza la desviación.
  * Precio unitario: 33,00 USD por unidad — 10 % por encima del valor de la orden de compra, fuera de la tolerancia configurada de ±2 %. Se rechaza la desviación.
  * Monto total: 4 620,00 USD
* **Límites de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que tanto la cantidad (140 unidades) como el precio unitario (33,00 USD) están fuera de los límites de tolerancia aceptables y ninguno ha sido aprobado, la asignación de ejemplo hace lo siguiente:

1. **Rechazar los datos de la factura:** La asignación de ejemplo no acepta la cantidad facturada o el precio unitario debido a su desviación de los límites de tolerancia.
2. **Ajustar la cantidad:** La asignación de ejemplo ajusta la cantidad para que coincida con la cantidad de la orden de compra original.
   * Cantidad ajustada = 150 unidades (según la orden de compra)
3. **Ajustar el precio unitario:** La asignación de ejemplo ajusta el precio unitario para que coincida con el precio unitario de la orden de compra original.
   * Precio unitario ajustado = 30,00 USD por unidad (según la orden de compra)
4. **Recalcular el monto total:** La asignación de ejemplo vuelve a calcular el monto total utilizando la cantidad ajustada y el precio unitario:
   * **Monto total corregido = Cantidad ajustada × Precio unitario ajustado**
   * **Monto total corregido = 150 unidades × 30,00 USD por unidad = 4 500,00 USD**
5. **Asignar la diferencia:** Como el total de la factura original era mayor que el total corregido, el importe cobrado de más puede asignarse a una nota de débito o de crédito si la asignación de exportación lo prevé.
   * **Importe cobrado de más = Total de la factura original - Monto total corregido**
   * **Importe cobrado de más = 4 620,00 USD - 4 500,00 USD = 120,00 USD**
6. **Procesar la factura:** La asignación de ejemplo procesa la factura con el monto total corregido de 4 500,00 USD y, donde esté asignado, trata el cobro de más de 120,00 USD como una nota de débito o de crédito.

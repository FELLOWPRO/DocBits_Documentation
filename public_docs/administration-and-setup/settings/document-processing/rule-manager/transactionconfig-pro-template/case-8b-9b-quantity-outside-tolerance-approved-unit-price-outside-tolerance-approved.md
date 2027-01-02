# Casos 8b, 9b: Cantidad fuera de la tolerancia (aprobada), precio unitario fuera de la tolerancia (aprobado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Tanto la cantidad como el precio unitario están fuera del rango de tolerancia, pero han sido aprobados.

## Acción:

La asignación de ejemplo procesa la transacción con los valores de la factura para la cantidad y el precio unitario, aplicando los ajustes o cargos de línea necesarios.

## Ejemplo:

* **Orden de compra (PO):**
  * Cantidad: 200 unidades
  * Precio unitario: 25,00 USD por unidad
  * Importe total: 5 000,00 USD
* **Factura recibida:**
  * Cantidad: 220 unidades — 10 % por encima del valor de la PO, fuera de la tolerancia configurada de ±5 %; aprobada.
  * Precio unitario: 27,00 USD por unidad — 8 % por encima del valor de la PO, fuera de la tolerancia configurada de ±2 %; aprobado.
  * Importe total: 5 940,00 USD
* **Niveles de tolerancia:**
  * Tolerancia de cantidad: ±5 %
  * Tolerancia de precio unitario: ±2 %

Dado que tanto la cantidad (220 unidades) como el precio unitario (27,00 USD) están fuera de los límites de tolerancia aceptables pero han sido aprobados, la asignación de ejemplo hace lo siguiente:

1. **Aceptar la cantidad aprobada:** La asignación de ejemplo acepta la cantidad facturada de 220 unidades, ya que ha sido aprobada a pesar de estar fuera del rango de tolerancia.
2. **Aceptar el precio unitario aprobado:** La asignación de ejemplo acepta el precio unitario facturado de 27,00 USD por unidad, ya que ha sido aprobado a pesar de estar fuera del rango de tolerancia.
3. **Calcular el importe total:** La asignación de ejemplo calcula el importe total a partir de los valores aprobados de la factura:
   * **Importe total = Cantidad × Precio unitario**
   * **Importe total = 220 unidades × 27,00 USD por unidad = 5 940,00 USD**
4. **Aplicar los ajustes o cargos de línea necesarios:** Si procede, la asignación de ejemplo puede aplicar cargos de línea o ajustes adicionales según las políticas de la organización para tratar las desviaciones aprobadas.
5. **Procesar la factura:** La asignación de ejemplo procesa la factura con los valores aprobados de cantidad y precio unitario y cierra la transacción con un importe total de 5 940,00 USD.

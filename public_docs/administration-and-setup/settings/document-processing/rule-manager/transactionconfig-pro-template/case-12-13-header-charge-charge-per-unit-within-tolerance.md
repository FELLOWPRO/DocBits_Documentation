# Casos 12, 13: Recargo de cabecera - Recargo por unidad dentro de la tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

El recargo de cabecera por unidad está dentro del rango de tolerancia aceptable en comparación con la orden de compra.

## Acción:

La asignación de ejemplo procesa el recargo de cabecera tal como se facturó, aplicándolo sin ajustes.

## Ejemplo:

* **Orden de compra (PO):**
  * Recargo de cabecera por unidad: 3,50 USD
  * Cantidad: 1 200 unidades
  * Importe total del recargo de cabecera: 4 200,00 USD
* **Factura recibida:**
  * Recargo de cabecera por unidad: 3,55 USD — 1,43 % por encima del valor de la PO, dentro de la tolerancia configurada de ±2 %.
  * Cantidad: 1 200 unidades
  * Importe total del recargo de cabecera: 4 260,00 USD
* **Niveles de tolerancia:**
  * Tolerancia del recargo de cabecera por unidad: ±2 %

Dado que el recargo de cabecera por unidad (3,55 USD) está dentro del rango de tolerancia aceptable del 2 % en comparación con la orden de compra, la asignación de ejemplo hace lo siguiente:

1. **Aceptar el recargo de cabecera por unidad:** La asignación de ejemplo acepta el recargo de cabecera facturado por unidad de 3,55 USD, ya que se encuentra dentro del límite de tolerancia definido.
2. **Procesar el recargo de cabecera:** La asignación de ejemplo procesa la factura con el importe total del recargo de cabecera calculado a partir del recargo facturado por unidad y la cantidad:
   * **Importe total del recargo de cabecera = Cantidad × Recargo de cabecera por unidad**
   * **Importe total del recargo de cabecera = 1 200 unidades × 3,55 USD = 4 260,00 USD**
3. **Finalizar la factura:** La asignación de ejemplo procesa la transacción sin ningún ajuste y acepta la factura tal como está.

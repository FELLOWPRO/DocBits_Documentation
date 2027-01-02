# Caso 6: Cantidad dentro de tolerancia y precio inferior al permitido (rechazado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario

La cantidad está dentro de tolerancia, pero el precio unitario de la factura está por debajo del intervalo permitido y la desviación de precio no se ha aprobado.

## Acción ilustrativa

Una asignación configurada para utilizar el precio del PO tras el rechazo conservaría la cantidad y sustituiría el precio unitario de la factura por el del PO. Que la diferencia origine un ajuste, una nota de débito, una nota de crédito o ningún documento separado depende de la asignación activa y de las aprobaciones. Los cargos de cabecera adicionales solo se aplican si están configurados expresamente.

## Ejemplo

* **Pedido de compra (PO):**
  * Cantidad: 100 unidades
  * Precio unitario: 10,00 USD por unidad
  * Total: 1 000,00 USD
* **Factura recibida:**
  * Cantidad: 100 unidades — desviación real del 0 %, dentro de la tolerancia configurada de ±2 %.
  * Precio unitario: 9,00 USD — desviación real del -10 %, fuera de la tolerancia configurada de ±1 %; rechazada.
  * Total: 900,00 USD
* **Tolerancias configuradas:**
  * Cantidad: ±2 %
  * Precio unitario: ±1 %

En esta asignación ilustrativa:

1. Se rechaza el precio unitario facturado de 9,00 USD porque la desviación supera la tolerancia y no está aprobada.
2. Se utiliza el precio unitario del PO de 10,00 USD.
3. Se recalcula el total del ejemplo: **100 unidades × 10,00 USD = 1 000,00 USD**.
4. Se calcula la diferencia con signo como total facturado menos total recalculado: **900,00 USD - 1 000,00 USD = -100,00 USD**.
5. Se aplica la asignación de exportación y la decisión de aprobación configuradas. El valor -100,00 USD es una diferencia con signo, no una instrucción incondicional de emitir una nota de crédito. La asignación determina el importe, el signo y el tipo de documento de cualquier ajuste.

Este ejemplo no significa que una nota de crédito revierta automáticamente un importe cobrado de menos. Confirme el tratamiento contable previsto en la asignación de exportación activa antes de utilizar la regla.

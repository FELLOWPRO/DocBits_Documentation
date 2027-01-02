# Caso 1, 2, 3: Cantidad y precio unitario dentro de la tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Tanto la cantidad como el precio unitario en la factura están dentro de un rango de tolerancia aceptable en comparación con la orden de compra.

## Acción:

La asignación de ejemplo acepta los valores de la factura y calcula el monto total en función de la cantidad proporcionada y el precio unitario.

## Ejemplo:

**Orden de compra:**

Cantidad: 100 unidades

Precio unitario: 10,00 USD por unidad

Monto total: 1 000,00 USD

**Factura recibida:**

Cantidad: 101 unidades — 1 % por encima del valor de la orden de compra, dentro de la tolerancia configurada de ±2 %.

Precio unitario: 10,05 USD por unidad — 0,5 % por encima del valor de la orden de compra, dentro de la tolerancia configurada de ±1 %.

Monto total: 1 015,05 USD

**Límites de tolerancia:**

Tolerancia de cantidad: ±2 %

Tolerancia de precio unitario: ±1 %


Dado que la cantidad (101 unidades) y el precio unitario (10,05 USD) están dentro de los niveles de tolerancia aceptables en comparación con la orden de compra, la asignación de ejemplo hace lo siguiente:


1. **Aceptar los valores de la factura:** La cantidad y el precio unitario de la factura se aceptan como válidos porque se encuentran dentro de los límites de tolerancia definidos.

2. **Calcular el monto total:** El monto total se calcula utilizando los valores aceptados:

* Monto total = Cantidad × Precio unitario

* Monto total = 101 unidades × 10,05 USD por unidad = 1 015,05 USD

3. **Procesar la factura:** La factura se procesa por un monto total de 1 015,05 USD y los registros financieros se actualizan en consecuencia.

# Caso 1, 2, 3: Cantidad y precio unitario dentro de la tolerancia

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de sus reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

Tanto la cantidad como el precio unitario en la factura están dentro de un rango de tolerancia aceptable en comparación con la orden de compra.

## Acción:

La asignación de ejemplo acepta los valores de la factura y calcula el monto total en función de la cantidad proporcionada y el precio unitario.

## Ejemplo:

**Purchase Order (PO):**

Quantity: 100 units

Unit Price: $10.00 per unit

Total Amount: $1,000.00

**Invoice Received:**

Quantity: 101 units — 1% above the PO value, within the configured ±2% tolerance.

Unit Price: $10.05 per unit — 0.5% above the PO value, within the configured ±1% tolerance.

Total Amount: $1,015.05

**Tolerance Levels:**

Quantity Tolerance: ±2%

Unit Price Tolerance: ±1%


Dado que la cantidad (101 unidades) y el precio unitario ($10.05) están dentro de los niveles de tolerancia aceptables en comparación con la orden de compra, la asignación de ejemplo hace lo siguiente:


1. **Aceptar los valores de la factura:** La cantidad y el precio unitario de la factura se aceptan como válidos porque se encuentran dentro de los límites de tolerancia definidos.

2. **Calcular el monto total:** El monto total se calcula utilizando los valores aceptados:

* Total Amount = Quantity × Unit Price

* Total Amount = 101 units × $10.05 per unit = $1,015.05

3. **Procesar la factura:** La factura se procesa por un monto total de $1,015.05 y los registros financieros se actualizan en consecuencia.

# Casos 4, 5: Cantidad dentro de la tolerancia, precio unitario fuera de la tolerancia (aprobado)

{% hint style="info" %}
Este es un ejemplo ilustrativo de una asignación configurada, no un comportamiento predeterminado. Los resultados reales dependen de las reglas activas, de la asignación de exportación y de las decisiones de aprobación. Consulte la [descripción general](README.md).
{% endhint %}

## Escenario:

La cantidad de la factura está dentro de la tolerancia, pero el precio unitario está fuera del rango de tolerancia aceptable. Sin embargo, esta desviación del precio unitario ha sido revisada y aprobada por las instancias competentes.

## Acción:

La asignación de ejemplo ajusta el precio unitario al de la orden de compra y aplica los cargos de línea necesarios para reflejar la diferencia.

## Ejemplo:

**Orden de compra (PO):**

Cantidad: 100 unidades

Precio unitario: 10,00 USD por unidad

Importe total: 1 000,00 USD

**Factura recibida:**

Cantidad: 100 unidades (dentro de la tolerancia)

Precio unitario: 11,00 USD por unidad (fuera de la tolerancia de ±5 %)

Importe total: 1 100,00 USD

**Niveles de tolerancia:**

Tolerancia de cantidad: ±2 %

Tolerancia de precio unitario: ±5 % (rango esperado: 9,50 USD a 10,50 USD)

**Aprobación:**

* El precio unitario de 11,00 USD está fuera del rango de tolerancia, pero el departamento competente lo ha aprobado manualmente.

Dado que la cantidad está dentro de la tolerancia pero el precio unitario está fuera de ella (aunque aprobado), la asignación de ejemplo hace lo siguiente:

1. **Ajustar el precio unitario**: La asignación de ejemplo restablece el precio unitario al de la PO, porque la desviación fue aprobada:

* **Precio unitario ajustado = 10,00 USD por unidad**

* **Importe total ajustado = 100 unidades × 10,00 USD por unidad = 1 000,00 USD**

2. **Aplicar un cargo de línea por la diferencia**: Como el precio unitario aprobado de 11,00 USD es superior al precio unitario de la PO de 10,00 USD, la asignación de ejemplo aplica un cargo de línea para reflejar esta diferencia:

* **Importe del cargo de línea = (Precio unitario aprobado de la factura - Precio unitario de la PO) × Cantidad**

* **Importe del cargo de línea = (11,00 USD - 10,00 USD) × 100 unidades = 100,00 USD**

3. **Procesar la factura**: La asignación de ejemplo procesa la factura con:

* **Importe base:** 1 000,00 USD

* **Cargo de línea:** 100,00 USD

* **Importe total procesado:** 1 100,00 USD

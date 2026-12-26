# Descuentos

## **Descripción general**

Si su tabla extraída contiene la columna **Discount** o **Discount Percentage**, **DocBits** aplicará automáticamente el descuento correspondiente al Unit Price durante el procesamiento en la [**pantalla de coincidencia de órdenes de compra**](../purchase-order-matching/README.md).

## Excepciones

Los descuentos no se aplicarán automáticamente cuando se utilice la función de coincidencia múltiple. Más información sobre la función de coincidencia múltiple se puede encontrar en [Purchase Order Matching](../purchase-order-matching/README.md#más-de-una-línea-por-coincidencia).

## Cálculo del descuento

El **Discount** es un importe para toda la línea. DocBits lo divide entre la cantidad y resta el resultado del precio unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Ejemplo: cantidad 10, precio unitario 100, descuento 100. El precio unitario con descuento es 100 - 100 / 10 = 90.

## Cálculo del porcentaje de descuento

Cuando hay un **Discount Percentage** presente, el precio unitario con descuento se calcula utilizando la siguiente fórmula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Cálculo del descuento por unidad

Cuando hay un **Discount per Unit** presente, DocBits lo resta directamente del precio unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Los ejemplos de esta página suponen una unidad de precio de 1. El descuento por unidad se refiere a la misma unidad de precio que el precio unitario.

## Redondeo

Todos los resultados del precio unitario con descuento se redondean a cuatro decimales para mantener la consistencia en el procesamiento posterior.

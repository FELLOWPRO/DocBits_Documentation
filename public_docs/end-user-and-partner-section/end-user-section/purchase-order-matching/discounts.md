# Descuentos

## **Descripción general**

Si su tabla extraída contiene la columna **Descuento** o **Porcentaje de descuento**, **DocBits** aplicará automáticamente el descuento correspondiente al Precio unitario durante el procesamiento en la [**pantalla de coincidencia de órdenes de compra**](.).

## Excepciones

Los descuentos no se aplicarán automáticamente cuando se utilice la función de coincidencias múltiples. Más información sobre la función de coincidencias múltiples se puede encontrar [aquí](.#coincidencias-multiples).

## Cálculo del Descuento

El **Descuento** es un importe para toda la línea. DocBits lo divide entre la cantidad y resta el resultado del precio unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Ejemplo: cantidad 10, precio unitario 100, descuento 100. El precio unitario con descuento es 100 - 100 / 10 = 90.

## Cálculo del Porcentaje de Descuento

Cuando hay un **Porcentaje de descuento** presente, el precio unitario descontado se calcula utilizando la siguiente fórmula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Cálculo del Descuento por unidad

Cuando hay un **Descuento por unidad**, DocBits lo resta directamente del precio unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Los ejemplos de esta página suponen una unidad de precio de 1. El descuento por unidad se refiere a la misma unidad de precio que el precio unitario.

## Redondeo

Todos los resultados del precio unitario descontado se redondean a cuatro decimales para mantener la consistencia en el procesamiento posterior.

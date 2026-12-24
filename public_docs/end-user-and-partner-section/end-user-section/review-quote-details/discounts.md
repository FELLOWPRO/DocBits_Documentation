# Discounts

## **Overview**

If your extracted table contains the **Discount** or **Discount Percentage** column, **DocBits** will automatically apply the corresponding discount to the Unit Price during processing in the [**Purchase Order Matching screen**](../purchase-order-matching.md).

## Exceptions

Discounts will not be automatically applied when the multi-match feature is used. More information about the multi match feature can be found in [Purchase Order Matching](../purchase-order-matching.md#more-than-one-line-per-match).

## Discount Calculation

The **Discount** is an amount for the whole line. DocBits divides it by the quantity and subtracts the result from the unit price:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Example: quantity 10, unit price 100, discount 100. The discounted unit price is 100 - 100 / 10 = 90.

## Discount Percentage Calculation

When a **Discount Percentage** is present, the discounted unit price is calculated using the following formula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Discount per Unit Calculation

When a **Discount per Unit** is present, DocBits subtracts it directly from the unit price:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

The examples on this page assume a price unit of 1. The discount per unit refers to the same price unit as the unit price.

## Rounding

All discounted unit price results are rounded to four decimal places for consistency in downstream processing.

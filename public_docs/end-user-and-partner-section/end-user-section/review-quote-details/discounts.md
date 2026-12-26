# 折扣

## **概述**

如果提取的表格包含 **Discount** 或 **Discount Percentage** 列，**DocBits** 会在处理过程中，将相应的折扣自动应用到 Unit Price，详见 [**Purchase Order Matching screen**](../purchase-order-matching/README.md)。

## 例外情况

使用多重匹配功能时，折扣不会自动应用。有关多重匹配功能的更多信息，请参阅 [Purchase Order Matching](../purchase-order-matching/README.md#每次匹配涉及多行)。

## 折扣计算

**Discount** 是整行的金额。DocBits 会将其除以数量，再从单价中减去所得结果：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

示例：数量 10，单价 100，折扣 100。折后单价为 100 - 100 / 10 = 90。

## 折扣百分比计算

存在 **Discount Percentage** 时，折后单价使用以下公式计算：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## 单位折扣计算

存在 **Discount per Unit** 时，DocBits 会直接从单价中减去该金额：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

本页示例假定价格单位为 1。单位折扣与单价采用相同的价格单位。

## 舍入

所有折后单价结果均舍入到小数点后四位，以确保后续处理的一致性。

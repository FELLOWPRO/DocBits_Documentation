# 折扣

## **概述**

如果提取的表格包含 **折扣** 或 **折扣百分比** 列，**DocBits** 会在处理过程中，自动将相应的折扣应用于单价，详见[**采购订单匹配界面**](./)。

## 例外情况

使用多重匹配功能时，不会自动应用折扣。有关多重匹配功能的更多信息，请参阅[此处](./#multi-matches)。

## 折扣计算

**折扣**是整行的金额。DocBits 会将其除以数量，再从单价中减去所得结果：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

示例：数量 10，单价 100，折扣 100。折后单价为 100 - 100 / 10 = 90。

## 折扣百分比计算

存在 **折扣百分比** 时，折后单价使用以下公式计算：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## 单位折扣计算

存在**单位折扣**时，DocBits 会直接从单价中减去该金额：

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

## 舍入

所有折后单价结果均舍入到小数点后四位，以确保后续处理的一致性。

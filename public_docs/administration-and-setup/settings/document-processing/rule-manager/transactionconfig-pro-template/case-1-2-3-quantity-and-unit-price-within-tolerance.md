# 案例 1、2、3：数量和单价在容差范围内

{% hint style="info" %}
这是已配置映射的说明性示例，并非默认行为。实际结果取决于您生效的规则、导出映射和审批决定。请参阅[概览](README.md)。
{% endhint %}

## 场景：

与采购订单相比，发票上的数量和单价都在可接受的容差范围内。

## 操作：

示例映射接受发票上的数值，并根据提供的数量和单价计算总金额。

## 示例：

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

由于数量（101 件）和单价（$10.05）都在与采购订单相比可接受的容差范围内，示例映射执行以下操作：

1. **接受发票数值：**由于发票上的数量和单价处于定义的容差范围内，因此将其视为有效值并予以接受。

2. **计算总金额：**使用接受的数值计算总金额：

* Total Amount = Quantity × Unit Price

* Total Amount = 101 units × $10.05 per unit = $1,015.05

3. **处理发票：**系统将按总金额 $1,015.05 处理发票，并相应更新财务记录。

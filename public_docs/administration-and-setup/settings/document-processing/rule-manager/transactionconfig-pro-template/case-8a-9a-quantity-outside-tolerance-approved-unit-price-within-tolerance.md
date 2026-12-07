# 案例 8a、9a：数量超出容差（已批准），单价在容差范围内

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

发票上的数量超出了可接受的容差范围，但已获批准；单价仍在容差范围内。

## 操作：

示例映射接受已批准的数量和发票上的单价，并据此处理交易。

## 示例：

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $12.00 per unit
  * Total Amount: $1,800.00
* **Invoice Received:**
  * Quantity: 160 units — 6.67% above the PO value, outside the configured ±5% tolerance; approved.
  * Unit Price: $12.00 per unit (within tolerance)
  * Total Amount: $1,920.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

由于数量（160 件）超出了可接受的容差上限，但已获批准；而单价（$12.00）在可接受范围内，示例映射执行以下操作：

1. **接受已批准的数量：**示例映射确认该数量已获批准，尽管它超出了常规容差范围。
2. **接受单价：**每件 $12.00 的单价在可接受的容差范围内，因此按发票所列单价接受。
3. **处理交易：**示例映射使用已批准的数量和单价计算总金额：
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 160 units × $12.00 per unit = $1,920.00**
4. **完成发票处理：**示例映射按总金额 $1,920.00 处理发票，该金额反映了已批准的数量和接受的单价。

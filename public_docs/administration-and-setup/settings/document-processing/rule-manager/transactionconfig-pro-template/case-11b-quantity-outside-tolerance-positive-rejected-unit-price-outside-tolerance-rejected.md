# 案例 11b：数量超出容差（超出部分拒收），单价超出容差（拒收）

{% hint style="info" %}
这是已配置映射的说明性示例，并非默认行为。实际结果取决于您生效的规则、导出映射和审批决定。请参阅[概览](README.md)。
{% endhint %}

## 场景：

数量超过可接受范围（正向超出）并被拒收，单价也超出容差并被拒收。

## 操作：

示例映射将数量和单价调整为采购订单中已批准的数值，拒收超出部分，并处理该交易。

## 示例：

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $50.00 per unit
  * Total Amount: $10,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $55.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $12,100.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

由于数量（220 件）和单价（$55.00）均超出可接受的容差限值，且都未获批准，示例映射执行以下操作：

1. **拒收超出部分的数量：**示例映射不接受发票上的 220 件数量，而是将其调整为与原采购订单一致。
   * Adjusted Quantity = 200 units (from PO)
2. **拒收发票单价：**示例映射不接受发票上的 $55.00 单价，而是将其调整为与原采购订单一致。
   * Adjusted Unit Price = $50.00 per unit (from PO)
3. **重新计算总金额：**示例映射使用调整后的数量和单价计算总金额：
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 200 units × $50.00 per unit = $10,000.00**
4. **处理发票：**示例映射以更正后的总金额 $10,000.00 处理发票，并拒收超出部分的数量和较高的单价。

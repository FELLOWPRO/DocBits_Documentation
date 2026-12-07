# 案例 10b：数量超出容差（拒绝），单价超出容差（拒绝）

{% hint style="info" %}
这是已配置映射的说明性示例，并非默认行为。实际结果取决于您生效的规则、导出映射和审批决定。请参阅[概览](README.md)。
{% endhint %}

## 场景：

数量和单价均超出容差，且两者都未获审批。

## 操作：

示例映射拒绝发票数据，将数值调整为与采购订单一致，并在导出映射有此规定时，将差额映射为借项或贷项通知单。

## 示例：

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

由于数量（140 件）和单价（$33.00）均超出可接受的容差范围，且两者都未获审批，示例映射执行以下操作：

1. **拒绝发票数据：**由于开票数量和单价偏离容差范围，示例映射不予接受。
2. **调整数量：**示例映射将数量调整为与原采购订单数量一致。
   * Adjusted Quantity = 150 units (from PO)
3. **调整单价：**示例映射将单价调整为与原采购订单单价一致。
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **重新计算总金额：**示例映射使用调整后的数量和单价重新计算总金额：
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **映射差额：**由于原发票总金额高于更正后的总金额，如果导出映射有此规定，多收金额可以映射为借项或贷项通知单。
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **处理发票：**示例映射以更正后的总金额 $4,500.00 处理发票，并在已映射时，将 $120.00 的多收金额作为借项或贷项通知单处理。

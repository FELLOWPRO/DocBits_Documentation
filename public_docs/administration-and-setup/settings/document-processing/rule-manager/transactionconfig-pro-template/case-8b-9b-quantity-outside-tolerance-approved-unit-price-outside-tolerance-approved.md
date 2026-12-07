# 案例 8b、9b：数量超出容差（已审批），单价超出容差（已审批）

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

数量和单价均超出容差范围，但都已获审批。

## 操作：

示例映射使用发票中的数量和单价处理交易，并应用任何必要的调整或行项目费用。

## 示例：

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $25.00 per unit
  * Total Amount: $5,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; approved.
  * Unit Price: $27.00 per unit — 8% above the PO value, outside the configured ±2% tolerance; approved.
  * Total Amount: $5,940.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

由于数量（220 件）和单价（$27.00）均超出可接受的容差范围，但已获审批，示例映射执行以下操作：

1. **接受已审批的数量：** 尽管发票数量超出容差范围，示例映射仍会接受 220 件这一数量，因为该数量已获审批。
2. **接受已审批的单价：** 尽管发票单价超出容差范围，示例映射仍会接受每件 $27.00 的单价，因为该单价已获审批。
3. **计算总金额：** 示例映射根据已审批的发票值计算总金额：
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 220 units × $27.00 per unit = $5,940.00**
4. **应用必要的调整或行项目费用：** 如适用，示例映射可能会根据组织处理已审批差异的政策，应用任何额外的行项目费用或调整。
5. **处理发票：** 示例映射使用已审批的数量和单价处理发票，并以 $5,940.00 的总金额完成交易。

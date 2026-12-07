# 案例 14：抬头费用 - 单位费用超出容差（已审批）

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

Header Charge Per Unit超出容差，但已获得审批。

## 操作：

示例映射处理已审批的单位费用，并将其应用于交易。

## 示例：

* **Purchase Order (PO):**
  * Header Charge Per Unit: $2.50
  * Quantity: 2,000 units
  * Total Header Charge Amount: $5,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.00 — 20% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 2,000 units
  * Total Header Charge Amount: $6,000.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

由于Header Charge Per Unit（$3.00）超出 5% 的可接受容差范围，但已获得审批，示例映射执行以下操作：

1. **接受已审批的Header Charge Per Unit：** 尽管超出容差限值，示例映射仍接受已审批的发票Header Charge Per Unit $3.00。
2. **处理抬头费用：** 示例映射使用已审批的单位费用和数量处理发票：
   * **Total Header Charge Amount = Quantity × Approved Header Charge Per Unit**
   * **Total Header Charge Amount = 2,000 units × $3.00 = $6,000.00**
3. **完成发票处理：** 示例映射使用已审批的费用处理交易，反映 $6,000.00 的总金额。

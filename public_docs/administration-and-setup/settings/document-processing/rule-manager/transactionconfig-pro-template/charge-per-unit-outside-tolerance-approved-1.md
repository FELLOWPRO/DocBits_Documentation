# 案例 14：费用行 - 单位费用超出容差（已批准）

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

单位费用超出容差，但已获批准。

## 操作：

示例映射接受该单位费用并应用已批准的费用，据此处理交易。

## 示例：

* **Purchase Order (PO):**
  * Charge Per Unit: $4.50
  * Quantity: 1,000 units
  * Total Charge Amount: $4,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.00 — 11.11% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 1,000 units
  * Total Charge Amount: $5,000.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±5%

由于单位费用（$5.00）超出 5% 的可接受容差范围，但已获批准，示例映射执行以下操作：

1. **接受已批准的单位费用：**尽管超出容差限制，示例映射仍接受已批准的发票单位费用 $5.00。
2. **处理交易：**示例映射使用已批准的单位费用和数量处理发票：
   * **Total Charge Amount = Quantity × Approved Charge Per Unit**
   * **Total Charge Amount = 1,000 units × $5.00 = $5,000.00**
3. **完成发票处理：**示例映射使用已批准的费用处理交易，反映 $5,000.00 的总金额。

# 案例 15：抬头费用——单位费用超出容差范围（已拒绝）

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

抬头单位费用超出容差范围，且尚未获得批准。

## 操作：

示例映射将抬头费用调整为与采购订单一致，并据此处理交易；如果导出映射有相应规定，则将差额映射为借项通知单或贷项通知单。

## 示例：

* **Purchase Order (PO):**
  * Header Charge Per Unit: $4.00
  * Quantity: 1,500 units
  * Total Header Charge Amount: $6,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $5.00 — 25% above the PO value, outside the configured ±5% tolerance; rejected.
  * Quantity: 1,500 units
  * Total Header Charge Amount: $7,500.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

由于抬头单位费用（$5.00）超出 5% 的可接受容差范围，且尚未获得批准，示例映射执行以下操作：

1. **拒绝发票中的抬头单位费用：**由于差异超出容差限值，示例映射不接受发票中的 $5.00 抬头单位费用。
2. **调整抬头单位费用：**示例映射将单位费用调整为与原始采购订单或已批准的单位费用一致：
   * Adjusted Header Charge Per Unit = $4.00 (from PO)
3. **重新计算抬头费用总额：**示例映射根据调整后的单位费用重新计算费用总额：
   * **Corrected Total Header Charge Amount = Quantity × Adjusted Header Charge Per Unit**
   * **Corrected Total Header Charge Amount = 1,500 units × $4.00 = $6,000.00**
4. **映射差额：**由于原始发票总额高于更正后的总额，如果导出映射有相应规定，多收的金额可以映射为借项通知单或贷项通知单：
   * **Overcharged Amount = Original Invoice Total - Corrected Total Header Charge Amount**
   * **Overcharged Amount = $7,500.00 - $6,000.00 = $1,500.00**
5. **处理发票：**示例映射按更正后的费用总额 $6,000.00 处理发票；如已映射，则将 $1,500.00 的多收金额作为借项通知单或贷项通知单处理。

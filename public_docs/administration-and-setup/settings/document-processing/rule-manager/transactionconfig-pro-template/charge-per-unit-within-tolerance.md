# 案例 12、13：费用行——单位费用在容差范围内

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

发票上的 Charge Per Unit 与采购订单相比，处于可接受的容差范围内。

## 操作：

示例映射接受发票上的 Charge Per Unit，并且不做调整，直接处理该交易。

## 示例：

* **Purchase Order (PO):**
  * Charge Per Unit: $5.00
  * Quantity: 500 units
  * Total Charge Amount: $2,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.10 — 2% above the PO value, within the configured ±3% tolerance.
  * Quantity: 500 units
  * Total Charge Amount: $2,550.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±3%

由于 Charge Per Unit（$5.10）与采购订单相比处于 3% 的可接受容差范围内，示例映射执行以下操作：

1. **Accept the Charge Per Unit:**示例映射接受发票上的 Charge Per Unit $5.10，因为它处于定义的容差限值内。
2. **Process the Transaction:**示例映射根据发票上的 Charge Per Unit 和 Quantity，按 Total Charge Amount 处理发票：
   * **Total Charge Amount = Quantity × Charge Per Unit**
   * **Total Charge Amount = 500 units × $5.10 = $2,550.00**
3. **Finalize the Invoice:**示例映射不做任何调整，直接处理该交易并接受发票内容。

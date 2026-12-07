# 案例 12、13：抬头费用——单位费用在容差范围内

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景：

与采购订单相比，单位抬头费用在可接受的容差范围内。

## 操作：

示例映射按发票所列金额处理抬头费用，不作调整。

## 示例：

* **Purchase Order (PO):**
  * Header Charge Per Unit: $3.50
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,200.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.55 — 1.43% above the PO value, within the configured ±2% tolerance.
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,260.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±2%

由于单位抬头费用（$3.55）与采购订单相比处于 2% 的可接受容差范围内，示例映射执行以下操作：

1. **接受单位抬头费用：**示例映射接受发票所列的单位抬头费用 $3.55，因为该金额在规定的容差限值内。
2. **处理抬头费用：**示例映射根据发票所列的单位费用和数量，按抬头费用总额处理发票：
   * **Total Header Charge Amount = Quantity × Header Charge Per Unit**
   * **Total Header Charge Amount = 1,200 units × $3.55 = $4,260.00**
3. **完成发票处理：**示例映射无需进行任何调整即可处理该交易，并按原样接受发票。

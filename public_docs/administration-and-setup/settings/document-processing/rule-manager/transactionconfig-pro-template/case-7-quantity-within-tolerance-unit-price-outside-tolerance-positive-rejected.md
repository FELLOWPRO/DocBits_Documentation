# 案例 7：数量在容差范围内，单价超出容差（正向超差，已拒绝）

{% hint style="info" %}
这是一个已配置映射的说明性示例，并非默认行为。实际结果取决于您当前生效的规则、导出映射和审批决定。请参阅[概述](README.md)。
{% endhint %}

## 场景:

数量在容差范围内，但单价超出可接受范围（正向容差）且未获批准。

## 操作:

示例映射拒绝发票单价，将其调整为与采购订单一致；如果导出映射有相应规定，则将多收的金额映射为借项通知单或贷项通知单。

## 示例:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $15.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 198 units — 1% below the PO value, within the configured ±2% tolerance.
  * Unit Price: $17.00 per unit — 13.33% above the PO value, outside the configured ±1% tolerance; rejected.
  * Total Amount: $3,366.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±2%
  * Unit Price Tolerance: ±1%

由于数量（198 件）在可接受的容差范围内，但单价（$17.00）超出可接受容差且未获批准，示例映射执行以下操作:

1. **拒绝发票单价:** 示例映射不接受发票中的单价 $17.00。
2. **调整单价:** 示例映射将单价调整为与原采购订单单价一致。
   * Adjusted Unit Price = $15.00 (from PO)
3. **计算更正后的总金额:** 使用调整后的单价，示例映射重新计算总金额。
   * **Corrected Total Amount = Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 198 units × $15.00 per unit = $2,970.00**
4. **映射差额:** 如果导出映射有相应规定，多收的金额可以映射为借项通知单或贷项通知单。
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $3,366.00 - $2,970.00 = $396.00**
5. **处理发票:** 示例映射按更正后的总金额 $2,970.00 处理发票；如已映射，则将 $396.00 的多收金额作为借项通知单或贷项通知单处理。

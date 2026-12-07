# 案例 10a：数量超出容差（负向偏差不予接受），单价在容差范围内

{% hint style="info" %}
这是已配置映射的说明性示例，并非默认行为。实际结果取决于您生效的规则、导出映射和审批决定。请参阅[概览](README.md)。
{% endhint %}

## 场景：

数量低于可接受范围（负向容差），因此未获批准；单价则在容差范围内。

## 操作：

示例映射将数量调整为已批准的数量，同时保持单价不变。随后按调整结果处理交易。

## 示例：

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $20.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $20.00 per unit (within tolerance)
  * Total Amount: $2,800.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

由于数量（140 件）低于可接受的容差下限（负向偏差为 -6.67%），因此未获批准；但单价（$20.00）在容差范围内，示例映射执行以下操作：

1. **拒绝较低的数量：**数量超出已批准的容差范围，因此示例映射不接受较低的数量。
2. **调整数量：**示例映射将数量调整为采购订单中指定的已批准数量。
   * Approved Quantity = 150 units (from PO)
3. **保持单价不变：**每件 $20.00 的单价在容差范围内，因此保持不变。
4. **重新计算总金额：**示例映射使用已批准的数量和接受的单价计算总金额：
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 150 units × $20.00 per unit = $3,000.00**
5. **处理发票：**示例映射按调整后的总金额 $3,000.00 处理发票，反映已批准的数量和单价。预期供应商会按全部已批准数量开具发票。

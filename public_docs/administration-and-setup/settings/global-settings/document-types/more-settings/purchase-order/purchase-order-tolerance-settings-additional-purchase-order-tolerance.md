# 采购订单容差设置 / 其他采购订单容差

容差决定发票与采购订单之间可以存在多大差异，超过该范围 DocBits 才会标记为不匹配。这样，较小的差异（例如单价的舍入差异或略高的运费）无需人工处理即可被接受。本页介绍在文档类型设置中设定的容差：**PO Tolerance Setting**（数量和单价）以及 **Additional PO Tolerance Setting**（运费、费用和税费）。

## 这些容差何时适用

当开关 **PO Tolerance Setting** 开启时，会使用这些值。此时，单价和数量的容差来自本页的文档类型设置，而不是来自规则集。否则，适用匹配规则的容差。请参阅[采购订单匹配规则](purchase-order-matching-rules.md)；当使用文档类型设置时，规则图上也会显示相应说明。

## **配置采购订单容差的设置**

前往 **Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），打开 **Purchase Order** 部分，找到 **PO Tolerance Setting**。

### **工作原理**

启用后，此设置允许您为 **Quantity** 和/或 **Unit Price** 定义容差。这些容差可以按百分比或固定值设置。这意味着发票可以在指定的容差范围内偏离采购订单（PO），而不会被标记为不匹配，从而在确保无缝处理的同时提供灵活性。

{% hint style="info" %}
容差双向适用：在允许范围内，发票值可以高于或低于 PO 值。
{% endhint %}

### **设置方法**

1. **启用设置：**
   * 使用切换按钮打开 PO Tolerance Setting。
2. **配置容差：**
   * 将显示两个字段：
     * 一个用于 **Quantity Tolerance Amount** 的字段。
     * 一个用于 **Unit Price Tolerance Amount** 的字段。
   * 每个字段后面都有一个下拉菜单，可用于选择容差类型：
     * **Percent:** 采购订单值的百分比。页面接受 1 到 100 的百分比，超出该范围会显示错误。
     * **Value:** 数值可以不同的固定金额。对于数量，这是单位数；对于单价，这是以采购订单币种计的金额。

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="The PO Tolerance Setting block with quantity and unit price tolerance"><figcaption><p>数量容差和单价容差，各有一个金额和一个类型（Percent 或 Value）。</p></figcaption></figure>

### **示例场景：**

* 假设 **Unit Price Tolerance** 设置为 **5%**。
* 采购订单包含两个行项目：
  * **Line 1:** 单价 = **5.00**
  * **Line 2:** 单价 = **2.00**
* 发票上：
  * **Line 1:** 单价调整为 **4.80**（**在** 5% 容差范围内）。
  * **Line 2:** 单价调整为 **2.20**（**超出** 5% 容差范围）。
* **Outcome:**
  * Line 1 **不会被标记**为不匹配，因为 4.80 与 5.00 的差异在 5% 以内。
  * Line 2 **会被标记**为不匹配，因为 2.20 超出了与 2.00 之间允许的 5% 偏差。用户现在需要采取措施解决不匹配问题，然后才能继续处理发票。

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>第二行被高亮显示，因为 2.20 超出了容差。</p></figcaption></figure>

## 配置其他采购订单容差的设置

前往 **Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），打开 **Purchase Order** 部分，找到 **Additional PO Tolerance Setting**。

### **工作原理**

启用后，此设置允许您为 **Freight**、**Charges** 和/或 **Tax** 定义容差。这些容差可以按百分比或固定值设置，使发票能够与 PO 值略有不同而不会被标记为不匹配。例如，运费容差为 5 % 时，发票上 10.40 的运费相对于采购订单上的 10.00 会被接受，而 10.60 则会被标记。

{% hint style="info" %}
与标准容差设置一样，这些容差也双向适用。
{% endhint %}

### **设置方法**

1. **启用设置：**
   * 使用切换按钮打开 Additional PO Tolerance Setting。
2. **配置容差：**
   * 将显示三个字段：
     * 分别用于 **Freight**、**Charges** 和 **Tax** 容差金额的字段。
   * 每个字段都有一个配套的下拉菜单，可用于选择容差类型：
     * **Percent:** 容差按百分比定义。
     * **Value:** 容差按固定金额定义。

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>运费、费用和税费容差，均设为 5%。</p></figcaption></figure>

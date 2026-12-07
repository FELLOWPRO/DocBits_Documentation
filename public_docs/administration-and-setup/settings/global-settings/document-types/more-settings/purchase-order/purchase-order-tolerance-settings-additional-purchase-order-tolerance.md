# 采购订单容差设置 / 其他采购订单容差

容差决定发票与采购订单之间相差多少时，DocBits 才会标记为不匹配。这样，较小的差异（例如单价的舍入差异或略高的运费）无需人工处理即可被接受。本页介绍在文档类型设置中设定的容差：**PO Tolerance Setting**（数量和单价）以及 **Additional PO Tolerance Setting**（运费、费用和税费）。

## 这些容差何时适用

当开关 **PO Tolerance Setting** 开启时，会使用这些值。此时单价和数量的容差来自本页的文档类型设置，而不是来自规则集。否则适用匹配规则的容差。请参阅[采购订单匹配规则](purchase-order-matching-rules.md)；当使用文档类型设置时，规则图上也会显示相应提示。

## **配置采购订单容差的设置**

前往 **Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），打开 **Purchase Order** 部分，找到 **PO Tolerance Setting**。

### **工作原理**

启用此设置后，您可以为**数量**和/或**单价**定义容差。容差可以按百分比或固定值设置。这意味着发票与采购订单（PO）之间的差异只要在指定的容差范围内，就不会被标记为不匹配，从而在确保顺畅处理的同时提供灵活性。

{% hint style="info" %}
容差适用于两个方向：在允许范围内，发票值可以高于或低于 PO 值。
{% endhint %}

### **设置方法**

1. **启用设置：**
   * 使用切换按钮打开 PO Tolerance Setting。
2. **配置容差：**
   * 页面上会显示两个字段：
     * 一个用于设置**数量容差金额**。
     * 一个用于设置**单价容差金额**。
   * 每个字段旁边都有一个下拉菜单，可用于选择容差类型：
     * **Percent：**采购订单值的百分比。页面接受 1 到 100 的百分比，超出此范围会显示错误。
     * **Value：**数值可产生差异的固定金额。对于数量是单位数，对于单价则是以采购订单币种计的金额。

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="包含数量容差和单价容差的 PO Tolerance Setting 区块"><figcaption><p>数量容差和单价容差，各有一个金额和一个类型（Percent 或 Value）。</p></figcaption></figure>

### **示例场景：**

* 假设**单价容差**设置为 **5%**。
* 采购订单包含两个行项目：
  * **行项目 1：**单价 = **5.00**
  * **行项目 2：**单价 = **2.00**
* 发票上：
  * **行项目 1：**单价调整为 **4.80**（在 5% 容差范围内）。
  * **行项目 2：**单价调整为 **2.20**（超出 5% 容差范围）。
* **结果：**
  * 行项目 1**不会被标记**为不匹配，因为 4.80 与 5.00 的差异在 5% 以内。
  * 行项目 2**会被标记**为不匹配，因为 2.20 与 2.00 的差异超过了允许的 5% 范围。此时，用户需要采取措施解决不匹配问题，然后才能继续处理发票。

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="对比采购订单与发票数量和单价的行项目表，第二行（2.00 对 2.20）被高亮显示"><figcaption><p>第二行被高亮显示，因为 2.20 超出了容差。</p></figcaption></figure>

## 配置其他采购订单容差设置的设置 <a id="setting-to-configure-additional-purchase-order-tolerance-settings"></a>

前往 **Settings → Document Processing → Document Types**，在文档类型卡片上选择齿轮图标（**More Settings**），打开 **Purchase Order** 部分，找到 **Additional PO Tolerance Setting**。

### **工作原理**

启用此设置后，您可以为**运费**、**费用**和/或**税费**定义容差。容差可以按百分比或固定值设置，使发票与 PO 值之间的小幅差异不会被标记为不匹配。例如，运费容差为 5% 时，发票上的运费 10.40 相对于采购订单上的 10.00 会被接受，而 10.60 则会被标记。

{% hint style="info" %}
与标准容差设置一样，这些容差也适用于两个方向。
{% endhint %}

### **设置方法**

1. **启用设置：**
   * 使用切换按钮打开 Additional PO Tolerance Setting。
2. **配置容差：**
   * 页面上会显示三个字段：
     * 分别用于设置**运费**、**费用**和**税费**的容差金额。
   * 每个字段旁边都有一个下拉菜单，可用于选择容差类型：
     * **Percent：**按百分比定义容差。
     * **Value：**按固定金额定义容差。

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="已启用的 Additional PO Tolerance Setting，运费、费用和税费容差均设为 5%"><figcaption><p>运费、费用和税费容差，均设为 5%。</p></figcaption></figure>

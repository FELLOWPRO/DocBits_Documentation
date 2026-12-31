# 导出未匹配的采购订单行

默认情况下，只会导出与文档的某一行匹配的采购订单行。当导出需要包含采购订单的**所有**行时，包括供应商未确认或未开票的行，请开启 **Export Not Matched PO Lines**。该选项不会创建额外的匹配。开启后，未匹配的行也会被发送到 Infor ERP / SAP 导出，因此在启用之前请检查接收流程。

## 在哪里可以找到

前往 **设置 → 文档处理 → 文档类型**，在文档类型卡片上选择齿轮图标（**更多设置**），打开 **采购订单**部分，然后开启 **导出未匹配的采购订单行**。

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="“导出未匹配的采购订单行”设置显示为关闭状态的开关，箭头指向该开关"><figcaption><p><strong>导出未匹配的采购订单行</strong>开关（显示为关闭）。</p></figcaption></figure>

## 工作原理

* **禁用时**，只会导出与文档的某一行匹配的采购订单行。
* **启用时**，会导出所有采购订单行，即使它们未匹配。

## 示例

一个采购订单有三行，但供应商发送的订单确认只有一行，您将该行与一条采购订单行匹配。其余两条采购订单行将：

* 如果禁用此设置，**不会包含在导出内容中**；
* 如果启用此设置，**会包含在导出内容中**。

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-zh-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-zh-light-20261029.png" alt="通过三个采购订单行了解导出范围"></picture><figcaption><p>三个采购订单行（其中一行已匹配）的导出范围。</p></figcaption></figure>

**相关指南** · [采购订单匹配规则](purchase-order-matching-rules.md) · [明确容差参考侧与采购订单比较方向](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

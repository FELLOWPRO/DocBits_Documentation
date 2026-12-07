# 采购订单禁用状态

## **概述**

**PO Disable Statuses** 设置用于指定哪些采购订单（PO）行状态会被排除在匹配之外。状态被禁用的行在匹配界面中以删除线显示，且无法拖入匹配。请用它来避免发票被匹配到您的流程视为已关闭的行，例如已取消或已删除的行。

该选择按文档类型进行。默认情况下不选择任何状态，因此所有行都可以被匹配。

## **启用步骤**

1. 打开 **Settings → Document Processing → Document Types**。
2. 找到要配置的文档类型。下面的示例使用 **Invoice**。点击其齿轮按钮（**More Settings**）。

<figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>文档类型页面，每张卡片上都有 More Settings 齿轮。</p></figcaption></figure>

3. 打开 **Purchase Order** 折叠面板，找到 **PO Disable Statuses**。

<figure><img src="../../../../../../.gitbook/assets/site-complete-invoice-disabled-po-statuses-zh.png" alt="中文发票采购订单设置中的“采购订单禁用状态”菜单。当前只展开选项，没有勾选状态或点击“应用”；下方供应商产品编号映射列表为空。"><figcaption><p>“采购订单禁用状态”字段及其选项。默认不选择任何状态。</p></figcaption></figure>

### **如何识别已禁用的采购订单行**

在[采购订单匹配界面](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)中，状态被禁用的行会以删除线标记，且无法拖入匹配。如果某一行无法匹配，请将其状态与该文档类型的禁用状态列表进行比对。

### **如何设置**

1. 点击 **PO Disable Statuses** 字段以打开可用状态。
2. 勾选您的流程要排除在匹配之外的状态的复选框。取消勾选则会从选择中移除该状态。
3. 点击 **Apply** 以保存该文档类型的选择。仅打开下拉列表不会保存更改。

**可用状态**

这些是由您的 ERP 提供的采购订单行状态。通常，会禁用表示订单已无法再开票的状态，例如 Canceled、Deleted 或 Closed。Open 或 Partially Received 等状态通常保持启用，因为发票是与这些状态的行进行匹配的。

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed

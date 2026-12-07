# 备用导出

## 概述

**备用导出**会在采购订单匹配界面的导出下拉菜单中增加第二个导出选项。该选项仅在文档处于您所选的状态时显示，并使用您所选的导出配置进行导出。当处于某一状态的文档需要与标准导出不同的导出时可使用它，例如对已批准、待导出的文档使用不同的目标或不同的字段映射。

该设置位于文档类型的**导出设置**部分，而不在采购订单部分。本页介绍如何设置它。

## 激活步骤

1. 前往 **设置 → 文档处理 → 文档类型**。
2.  找到文档类型卡片，点击齿轮（**更多设置**）打开其设置。

    <figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-20261103-zh.png" alt="发票文档类型的“导出设置”，已启用“替代导出”，并显示状态和导出配置选择器"><figcaption><p><strong>导出设置</strong>中的<strong>替代导出</strong>开关。启用后旁边会出现<strong>状态</strong>和<strong>导出配置</strong>。</p></figcaption></figure>
3.  打开**导出设置**部分并启用**替代导出**。



## 设置方法

启用该设置后，您可以选择一种文档状态，并指定预定义的导出配置。

* **状态**——提供该额外导出选项的文档状态。
* **导出配置**——该选项使用的导出配置。

要创建或更改导出配置，请参阅[导出](../../../../document-processing/export/README.md)。

请选择以下状态之一。**Validated, pending export（已验证，待导出）**或 **Approved pending export（已批准，待导出）**等状态是典型的选择，因为文档在这些状态下已可离开 DocBits：

* Classified（已分类）
* Pending confirmation（待确认）
* Pending approval（待审批）
* Pending second approval（待二次审批）
* Validated, pending export（已验证，待导出）
* Approved pending export（已批准，待导出）
* Rejected（已拒绝）
* Finished（已完成）
* Exported（已导出）
* On hold（暂停）
* Workflow（工作流）
* Error（错误）
* In Review（审核中）

设置完成后，采购订单匹配界面的导出选项中会显示这个额外的导出选项。它使用指定的导出配置，并且仅在文档处于所定义的状态时提供。

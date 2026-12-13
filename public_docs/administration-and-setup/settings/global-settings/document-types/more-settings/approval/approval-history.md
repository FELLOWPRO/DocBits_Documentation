# 审批历史

审批历史显示文档如何经过[审批工作流](README.md)：谁批准或拒绝了它、何时以及附有什么备注。它让您直接在文档中回答审计问题“谁放行了这份文档？”，而无需搜索日志。

## 用户看到的内容

开启该选项后，审批屏幕和字段验证会提供文档的审批历史。它是一条时间线，每个决定对应一个条目：

* 审核人的姓名，以及文档被分配到的组，
* 决定的日期和时间，
* **Approved** 或 **Rejected** 标签（拒绝以红色显示），
* 审核人输入的备注（如有）。

对于有多位审批人的工作流，这些条目显示决定的先后顺序。尚无任何决定的文档显示 **No approval history available**。

## 开启历史

1. 打开 **Settings → Document Processing → Document Types**。
2. 在文档类型（例如 **Invoice**）的卡片上，选择**齿轮图标**以打开 **More Settings**。

   <figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>在要检查其审批工作流的文档类型上打开 More Settings。</p></figcaption></figure>

3. 展开 **Approval & Rejection** 并开启 **Approval History**。该开关与 **Approve before export**、**Second Approval** 和 **Approval Stamp** 相互独立，因此您可以只显示历史而不盖印章，反之亦然。

   <figure><img src="../../../../../../.gitbook/assets/site-extra-approval-settings-zh.png" alt="发票文档类型的审批与拒绝设置。界面中的“出口前批准”指“导出前审批”，并非贸易出口；审批印章与审批历史记录为独立选项。"><figcaption><p>Approval & Rejection 卡片中的 Approval History 开关，与其他审批选项并列。</p></figcaption></figure>

该设置只适用于一种文档类型。开启之前，请先确定谁可以看到这些决定，因为能打开文档审批视图的用户都可以看到历史。

## 检查结果

批准或拒绝此类型的一份测试文档，打开其审批视图，并将历史与您所做的操作进行比较：审核人、时间和备注。如果看不到历史，请检查文档类型、工作流的状态、开关和查看权限。

**谁已做出审批决定？** · [审批和工作流](../../../../../../practice/50-cases.md#set-5)

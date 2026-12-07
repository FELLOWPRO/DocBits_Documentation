# 审批印章

审批印章将文档标记为已批准。当该选项开启且审核人批准文档时，DocBits 会在文档页面上盖上印章，显示审批人的姓名以及批准的日期和时间。任何打开该文档或您的工作流生成的文档 PDF 的人，无需打开审批历史，就能看到是谁、在何时放行了它。

印章每份文档只添加一次：如果文档已带有审批印章，再次批准不会添加第二个。它是[审批工作流](README.md)的可选附加项，与 **Second Approval** 和[审批历史](approval-history.md)相互独立；开启其中一项不会开启其他项。

## 开启印章

1. 打开 **Settings → Document Processing → Document Types**。
2. 在文档类型（例如 **Invoice**）的卡片上，选择**齿轮图标**以打开 **More Settings**。

   <figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-zh.png" alt="中文文档类型页面；Standard 和 Extraction 仍为英文。文档类型激活与提取模式属于独立配置。"><figcaption><p>文档类型卡片上的齿轮图标会打开 More Settings。</p></figcaption></figure>

3. 展开 **Approval & Rejection** 并开启 **Approval Stamp**。该开关位于 **Approve before export**、**Second Approval** 和 **Approval History** 旁边。更改开关后设置即被保存，并且只适用于此文档类型。

   <figure><img src="../../../../../../.gitbook/assets/site-extra-approval-settings-zh.png" alt="发票文档类型的审批与拒绝设置。界面中的“出口前批准”指“导出前审批”，并非贸易出口；审批印章与审批历史记录为独立选项。"><figcaption><p>Approval & Rejection 卡片。此处 Approval Stamp 显示为关闭。</p></figcaption></figure>

印章是在文档被批准时盖上的，因此只会出现在经过审批步骤的文档上。

## 需要检查什么

* 用获授权的账号批准此类型的一份测试文档，重新打开它，并检查印章是否显示预期的姓名和日期。
* 如果您的流程将文档下载或导出为 PDF，也请检查该文件，因为您的工作流所使用的 PDF 决定了印章在其中是否可见。
* 如果印章缺失，请检查文档类型、文档的审批状态和开关。

{% hint style="info" %}
印章包含审批用户的姓名。在与外部方共享已批准的文档之前，请考虑这一点。
{% endhint %}

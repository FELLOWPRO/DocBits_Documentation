# 审批与拒绝

当文档在导出之前必须由负责人检查并放行时，请使用审批，例如需要预算负责人签字的发票。开启审批后，已验证的文档不会直接进入导出，而是等待审批决定。审核人可以批准它、附理由拒绝它，或者在设置了第二审批阶段时，将其转交给第二位独立审核人。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/zh.mp4" %}
配置和测试发票审批
{% endembed %}

[观看带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/zh.html)

## 开始之前

* 确定哪种文档类型需要审批。所有审批设置一次只适用于一种文档类型。
* 确定由谁审批。仅靠一个开关并不会指派人员：审核人需要属于拥有其所处阶段审批权限的组，并且文档必须已分配给他们。请参阅[组、用户和权限](../../../groups-users-and-permissions/README.md)。
* 确定是否需要第二次独立审核。

## 开启审批

打开 **Settings → Document Processing → Document Types**，选择文档类型卡片上的齿轮图标以打开 **More Settings**，然后展开 **Approval & Rejection**。更改开关时设置即被保存；请重新加载页面以检查所存储的内容。

| 设置 | 作用 |
| --- | --- |
| Approve before export | 在文档继续导出之前需要审批决定。 |
| Approve before export V2 | 使用较新的审批屏幕。开启 V2 后，**Ready for approval** 屏幕会显示重新构建的审批表单，可为审批人限制字段。若保持 V2 关闭，则沿用之前的审批屏幕。文档在哪里等待审批，请参阅[文档状态](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md)。 |
| Second Approval | 在配置的流程中添加第二个审批阶段。 |
| [Approval History](approval-history.md) | 在审批屏幕和字段验证中显示谁批准或拒绝了文档、何时以及附有什么备注。 |
| [Approval Stamp](approval-stamp.md) | 文档被批准时，在文档上盖上带有审批人姓名和日期的印章。 |

审核人看到的表单在同一张卡片中设计；请参阅下面的[设计审批表单](#设计审批表单)。

{% hint style="warning" %}
开启审批会改变此类型每份新文档的流转路径。在获准的审核人采取行动之前，文档会一直等待决定，因此请先确认审核人和权限。仅有审批历史并不能证明文档已到达 ERP。
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-zh-921235b73129.png" alt="文档类型的“审批与拒绝”卡片中已保存的审批设置"><figcaption><p>文档类型的审批设置。</p></figcaption></figure>

## 用测试文档检查流程

在对正式文档使用该流程之前，请让一份测试文档走完每个阶段：

1. 为第一位和第二位审核人分别设置拥有其阶段权限的组，并将文档分配给他们。
2. 作为第一位审核人，检查文档、添加备注并批准。文档应仍在等待第二次审批，并且该账号不应能执行第二阶段。
3. 将等待中的文档分配给第二位审核人，检查后附单独的备注予以批准。
4. 打开审批历史，核对两位审核人、时间和备注。
5. 附理由拒绝另一份测试文档，并在重新加载后核对该决定。首次批准、仍待第二次审批和拒绝是不同的结果，并且每次决定之后发票的值都必须保持不变。

<figure><img src="../../../../../../.gitbook/assets/admin-second-zh-921235b73129.png" alt="审批历史，显示两位不同的审核人及其审核备注"><figcaption><p>两位不同的审核人及其已保存的审核备注。</p></figcaption></figure>

## 设计审批表单

每个审批步骤都会向审核人显示自己的表单。请在开启该步骤之前设计好表单，这样审核人才能按正确的顺序看到正确的字段。

开启 **Approve before export** 后，面板会在每个审批步骤旁显示一个链接。选择该链接即可打开相应表单的表单构建器：

| 面板中的链接 | 位于 | 审核人看到的表单 |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Approve before export** | 等待审批的文档所用的标准审批表单。 |
| **DESIGN APPROVAL FORM V2** | **Approve before export V2** | 较新审批屏幕的审批表单。 |
| **DESIGN SECOND APPROVAL FORM** | **Second Approval** | 第二个审批步骤的表单。 |
| **DESIGN IN REVIEW FORM** | 单独一行，**Approve before export** 开启时显示 | 审核人检查处于审核中的文档时使用的表单。 |
| **DESIGN REJECT FORM** | 单独一行 | 审核人拒绝文档时使用的表单，用于记录理由。 |

只有在相应步骤开启时才会出现对应的链接。只要 **Approve before export** 开启，就会显示 **Design In Review Form** 一行；**Design Reject Form** 一行在面板中始终可用。上面示例中的面板已开启 **Approve before export**，因此已经显示 **DESIGN APPROVAL FORM** 链接以及 **Design In Review Form** 和 **Design Reject Form** 两行：

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="Approval and Rejection 面板，显示 DESIGN APPROVAL FORM 链接以及 Design In Review Form 和 Design Reject Form 两行"><figcaption><em>图示语言 · 英语</em> — 各审批步骤及其 Design 链接。每个链接都会打开该步骤的表单构建器。</figcaption></figure>

选择链接会打开该表单的**表单构建器**。它与用于文档布局的构建器相同：顶部栏以语言-来源选择器（这里是 **DEFAULT**）开头，后面是一个彩色徽章，标明您正在编辑的表单：**Approval**、**Review** 或 **Reject**。左侧面板有三个选项卡：

- **Settings**（齿轮图标）：控制表单的行为：用于 Tab 顺序的 **Show Tab Index** 和 **Auto generate tab index**、**Disable Extraction**，以及 **Validation time spent counter**。
- **Elements**：展开 **GROUPS**、**FIELDS** 和 **FORM ELEMENTS**，并将所需内容拖到画布上。**Fields** 包含文档字段；**Form Elements** 包含您放置在表单上的控件，例如 **Text**、**Label**、**Check Box**、**Horizontal Separator**、**Notes** 和 **Button**，以及审批人控件 **Document Approver** 和 **Second Approver**。
- **Properties**：在画布上选择某项，即可更改其标签、大小、颜色和其他设置。

顶部栏还提供用于放弃更改的 **Use default template**、用于直接处理表单定义的 **Edit JSON**，以及 **Save**。保存只会存储该步骤和文档类型的表单，因此审批表单、审核中表单和拒绝表单是分开保存的，并且它们都不会改变文档布局。

面板的介绍请参阅[导航 Layout Builder](../../layout-manager/navigating-the-layout-manager.md)，保存的作用请参阅[保存和应用更改](../../layout-manager/save-and-apply-changes.md)。

## 相关页面

- [组、用户和权限](../../../groups-users-and-permissions/README.md)
- [审批历史记录](approval-history.md)
- [审批印章](approval-stamp.md)

**谁负责第二级审批？** · [审批和工作流](../../../../../../practice/50-cases.md#set-5)

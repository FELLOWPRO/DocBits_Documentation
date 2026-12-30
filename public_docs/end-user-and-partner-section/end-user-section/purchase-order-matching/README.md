# 采购订单匹配界面

[5 分钟核对发票](../../../practice/invoice-check.md) · [按症状排查问题](../../../practice/diagnosis.md) · [文档状态](../dashboard/document-status.md)

**采购订单不匹配** · 核对编号、供应商和单位。总计 118 欧元，已匹配 50 欧元，还剩 68 欧元。 [高级顾问 · 排查采购订单差异](../../../practice/50-cases.md#chat-4)

使用 **PO Matching** 将为文档加载的采购订单行与已提取的发票行进行比较。采购订单数据可能来自 ERP 集成或其他已配置的导入。该界面会同时显示文档和两个表格，方便你在保存或导出前核对编号、数量、价格和差异。

## 将发票行与采购订单匹配

该演练从已识别的采购订单号和三条已匹配的发票行开始。随后会展示作为例外的手动搜索、一次故意建立的错误关联、一次部分匹配、自动匹配和保存。重新加载后请检查结果；保存匹配本身并不会批准发票或将其导出。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/zh.mp4" %}

[观看带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/zh.html)

{% hint style="info" %}
该录屏使用合成测试数据，包含三条已提取的发票行及其采购订单。纸张、档案盒和配送费合计为 118 欧元净额。完全匹配时显示已匹配 118 欧元，没有未结项目。
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-zh.png" alt="完全匹配：三条发票行均已关联，已匹配 118 欧元，未结 0 欧元。"><figcaption><p>完全匹配：三条发票行均已关联，已匹配 118 欧元，未结 0 欧元。</p></figcaption></figure>

## 查找并检查采购订单

1. 在 **PO Matching** 中打开该发票。当其采购订单号被识别时，DocBits 会加载对应的订单。当编号缺失或需要检查另一个订单时，请使用手动搜索。
2. 选择搜索框旁的筛选图标，可按 **Keyword**、**Supplier**、**Status**、**Order Status**、日期、金额范围、排序方式以及显示的记录数进行筛选。选择 **More** 可查看其他条件。选择 **Apply** 执行搜索，或选择 **Clear** 重置筛选条件。
3. 选择表格上方的采购订单号以检查其行项目。编号旁的刷新图标会重新加载该订单的数据。重新加载可能取决于已配置的集成。
4. 将每条采购订单行与发票及其已提取的表格进行比较。**+** 会打开现有的匹配详情；它本身不会将该行与发票关联。

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-zh.png" alt="手动搜索会显示测试采购订单的三条行项目。需要时可以使用筛选器；已识别的订单号不需要再次搜索。"><figcaption><p>手动搜索会显示测试采购订单的三条行项目。需要时可以使用筛选器；已识别的订单号不需要再次搜索。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-zh.png" alt="部分匹配：纸张对应的 50 欧元已匹配；68 欧元仍未结。部分匹配并不意味着固定的百分之五十阈值。"><figcaption><p>部分匹配：纸张对应的 50 欧元已匹配；68 欧元仍未结。部分匹配并不意味着固定的百分之五十阈值。</p></figcaption></figure>

## 匹配行并审核结果

当两个表格都包含行时，可通过拖动将发票行连接到对应的采购订单行，或使用该行的上下文菜单中的匹配操作。**Auto Match** 会尝试使用你所在组织的规则连接符合条件的行。保存前请检查结果：仅凭物料编号匹配并不能证明数量、价格或交货条款一致。有关工具栏、列控件和手动操作，请参阅[采购订单匹配工具](purchase-order-matching-tools.md)；有关键盘操作，请参阅[键盘快捷键](keyboard-shortcuts.md)。

如果文档未被匹配，请阅读采购订单区域上方显示的原因。它可能指出 PO 编号缺失、未找到订单、订单行不可用，或发票没有已提取的行。请根据该原因修正文档或配置。如果没有显示发票行，管理员可以检查[匹配规则](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md)和[表格提取](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md)。

常见消息及后续步骤：

| 你看到的内容 | 需要检查什么 |
| --- | --- |
| No purchase order number | 在文档中输入或更正 PO 编号，然后保存。 |
| No purchase order was found | 检查编号，以及该订单是否已导入此组织。 |
| The order was found but is not connected | 尝试 **Auto Match**，或在检查两个表格后手动连接行。 |
| No order lines match | 将发票值与订单进行比较，并检查匹配历史记录。 |
| No invoice line items | 在尝试匹配前检查[表格提取](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md)。 |
| No open order lines | 检查[已消耗行状态](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md)和被排除的状态。 |

{% hint style="warning" %}
在 PO 编号更改或被新检测到后，保存可能再次触发匹配。保存后请检查显示的结果。如果无法保存匹配，请阅读屏幕上显示的错误，并请管理员检查[转换规则](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md)和[匹配规则](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md)。
{% endhint %}

使用 **Matching history**（时钟图标，需你的权限允许）检查先前的匹配是如何判定的。这是一个只读视图。你可以查看运行了哪些规则，以及某个候选项为何未匹配；打开历史记录不会导出文档。

### 每次匹配涉及多行

在匹配规则允许的情况下，一条发票行可能对应多条订单行，反之亦然。打开行上的 **+** 详情以检查现有的多重匹配。请核对合计数量和价格，而不只是某一行。空的详情面板表示没有可检查的多重匹配。有关更改关联的信息，请参阅[采购订单匹配工具](purchase-order-matching-tools.md)。

### 数量、差异和折扣

根据配置，匹配可以比较订购数量、已收货数量或剩余交货数量，以及单价、物料编号和其他映射字段。如果文档类型配置了容差，差异可能会被接受。接受前请检查显示的不匹配。 [容差设置](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md)和[折扣说明](../review-quote-details/discounts.md)介绍了这些情况。

总计区域（如有）可帮助将发票净额与已匹配的行和费用进行核对。如果仍有 **Unsettled amount**，请在导出前检查各行数值以及是否存在[成本要素](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md)。

## 检查总计并保存

查看右侧的发票预览，并比较行总计和任何费用。有关顶部工具栏中各项操作的完整说明，请参阅[采购订单匹配工具](purchase-order-matching-tools.md)。更改匹配后请选择 **Save**。只有在检查过文档和匹配结果后才选择 **Export**；Export 旁的箭头会显示其他已配置的导出选项。你的组织可能有不同的导出操作。

预览工具栏可用于在文档页面之间切换、缩放、下载原件以及打开更大的视图。用它来确认采购订单号和行数值确实出现在发票上。如果你在匹配更改未保存的情况下离开，这些更改可能会丢失。

可用的比较项和容差值取决于你的文档类型设置。有关管理员设置，请参阅 [PO Matching Rules](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md)、[Tolerance Settings](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md)、[Disabled Statuses](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) 和 [Consumed PO Line Status](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md)。对于多对一行，请参阅 [Discounts](../review-quote-details/discounts.md) 和 [Matching Tools](purchase-order-matching-tools.md)。

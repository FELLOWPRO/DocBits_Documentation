# 更多设置

## 概述

**More Settings**包含属于某一种文档类型的选项，例如发票。在此处启用的设置仅适用于该文档类型。本页面由多个可折叠卡片组成，每张卡片对应一个主题。展开卡片即可查看其中的设置。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-zh.png" alt="发票文档类型的“更多设置”页面，带有十一张已折叠的卡片：采购订单、管理布局、自定义验证规则、转换规则、批准与拒绝、Vertex 税核实、电子发票验证、表格提取、总金额验证、导出设置和重复检测"><figcaption><p>发票的“更多设置”页面中的卡片，当前均已折叠。</p></figcaption></figure>

## 如何访问

1. 前往 **Settings** → **Document Processing** → **Document Types**。
2. 在文档类型的卡片上，选择**gear icon**（**More Settings**）。

页面顶部的面包屑显示通往 **More Settings** 的路径。您看到哪些卡片取决于文档类型：**Vertex Tax Verification** 和 **E-Invoice Validation** 仅适用于 Invoice，**Total Amount Validation** 适用于 Invoice、Order Confirmation、Credit Note 和 Customer Orders，**Duplicate Detection** 的额外开关仅适用于 Invoice。**Manage Validation Rules** 和 **Manage Transformation Rules** 链接只有在相应开关开启时才会出现。页面右侧的设置助手会说明当前展开卡片中的设置。

| 卡片                                                                                          | 可在此设置的内容                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| [Purchase Order](./#purchase-order)                                                           | 采购订单匹配、容差、采购订单行导出、供应商物料编号 |
| [Manage Layouts](./#manage-layouts-custom-validation-rules-and-transformation-rules)          | “Manage Layouts”概览的开关                             |
| [自定义校验规则](./#manage-layouts-custom-validation-rules-and-transformation-rules) | 此文档类型的自定义验证规则                   |
| [Transformation Rules](./#manage-layouts-custom-validation-rules-and-transformation-rules)    | 读取一个值、分步更改并写回的规则      |
| [Approval & Rejection](./#approval-and-rejection)                                             | 审批工作流以及审核中和拒绝表单               |
| [Vertex 税额校验](vertex-tax-verification.md)                                         | 设计 Vertex 税务验证表单                    |
| [电子发票校验](./#e-invoice-validation)                                               | 验证 XRechnung、ZUGFeRD 和 Factur-X 发票             |
| [Table Extraction](./#table-extraction)                                                       | 跳过提取表格的验证                            |
| [Total Amount Validation](total-amount-validation.md) | 总金额检查的容差 |
| [Export Settings](./#export-settings) | 多个导出配置、PDF 格式、备用导出 |
| [Duplicate Detection](./#duplicate-detection)                                                 | 检测并阻止重复文档                               |

## 采购订单 <a id="purchase-order"></a>

**Purchase Order** 卡片（**PO Matching & Validation**）用于控制此类型的文档如何与采购订单匹配。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-zh.png" alt="已展开的采购订单卡片，包含采购订单、PO 匹配服务器端（带有配置采购订单匹配规则链接）、布局构建器中的采购订单表、自动检查采购订单更新、仅限可匹配的采购订单行、允许在收货前预付款等开关，下方为采购订单容差设置"><figcaption><p>包含各项选项的采购订单卡片。</p></figcaption></figure>

* [**Purchase Order**](purchase-order/purchase-order.md)：切换是否在“Purchase Order Matching”屏幕中处理该文档。你也可以指定匹配所依据的数量。
* [**PO match server side**](purchase-order/purchase-order-matching-rules.md)：使用可配置的规则集进行匹配。点击 **Configure PO Matching Rules** 可打开[规则页面](purchase-order/purchase-order-matching-rules.md)。
* [**PO table in layout builder**](purchase-order/po-table-in-layout-builder.md)：允许在 Layout Builder 中加入采购订单表格，以自定义文档布局。
* [**Auto check for PO updates**](purchase-order/auto-check-for-po-updates.md)：当采购订单已更新时，在“Purchase Order Matching”屏幕中显示视觉提示，提醒用户刷新。
* **Auto update PO data**：有新数据时自动更新采购订单数据。此开关属于 **Auto check for PO updates**。
* [**Consumed PO line status**](purchase-order/consumed-po-line-status.md)：在匹配屏幕中为采购订单行应用颜色标记。
* [**Calculate PO unit price**](purchase-order/calculate-po-unit-price.md)：使用净金额和数量计算采购订单单价，而不是提取单价。
* [**Matchable PO lines only**](purchase-order/purchase-order.md)：仅加载仍可匹配的采购订单行。用户可以在 PO 匹配屏幕上显示全部行。当 **Purchase Order** 和 **PO match server side** 开启时会显示该开关；当 **Export not matched PO lines** 或 **Allow pre-payment before goods receipt** 开启时它不起作用，因为这两项需要所有采购订单行。
* [**Allow pre-payment before goods receipt**](purchase-order/purchase-order.md#pre-payment-before-goods-receipt)：按订购数量而不是收货数量将发票与采购订单匹配。它仅适用于 Invoice，并且要在 **Purchase Order** 开启且匹配数量为 **Received Quantity** 时才会出现。
* [**Export quantity in base unit of measure**](purchase-order/export-quantity-in-base-unit-of-measure.md)：将已匹配行的导出数量和单价换算为采购订单行的基本计量单位。
* [**Export not matched PO lines**](purchase-order/export-not-matched-po-lines.md)：关闭时仅导出已匹配的行。开启时导出所有采购订单行，即使它们尚未匹配。
* **Ignore Already Matched Lines**：在新的匹配过程中跳过已匹配的行。
* [**Update Document Purchase Order Status**](purchase-order/update-document-purchase-order-status.md)：每当采购订单状态发生变化时，更新仪表板上的 PO Status 列。
* [**Allow Auto Export For Non Matchable PO Lines**, **Auto Match & Export visible to** 和 **Use Lines Net Amount for Matched Total visible to**](purchase-order/auto-match-and-export-options.md)：决定谁可以看到 Auto Match & Export 快捷操作，以及哪些文档可以自动导出。

### 以图表形式查看匹配规则

DocBits 可以将当前启用的 PO 匹配规则集绘制成流程图，让您看到规则的尝试顺序以及匹配在哪一步停止。开启 **PO match server side**，点击 **Configure PO Matching Rules**，然后点击 **Rule set as a diagram**。图表、其各个阶段和一个完整示例在 [Purchase Order Matching Rules](purchase-order/purchase-order-matching-rules.md#rule-set-as-a-diagram) 页面中说明。如需查看单个文档经过的路径，请参阅 [PO matching diagnosis](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md)。

### PO 容差设置

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="PO Tolerance Setting 区块，包含数量和单价容差"><figcaption><p>数量和单价的容差。</p></figcaption></figure>

[**PO Tolerance Setting**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) 是一个开关。开启后，你可以为数量和单价设置容差级别，以免较小的差异被标记为不匹配。你可以为每个值选择金额和单位，单位可以是绝对值（**Value**）或百分比（**%**）。百分比必须在 1 到 100 之间。此区块还包含用于运费、费用和税款的[**Additional PO Tolerance Setting**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#setting-to-configure-additional-purchase-order-tolerance-settings)，以及 [**PO disable statuses**](purchase-order/purchase-order-disable-statuses.md)。

{% hint style="info" %}
当开关 **PO Tolerance Setting** 开启时，单价和数量容差取自这些文档类型设置，而非规则集。如果是这种情况，[PO 匹配规则页面](purchase-order/purchase-order-matching-rules.md)上的规则图表会显示提示。
{% endhint %}

### 供应商物料编号映射

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map.png" alt="Supplier Item Number Map 表格"><figcaption><p>Supplier Item Number Map。</p></figcaption></figure>

[**Supplier Item Number Map**](purchase-order/supplier-item-number-map-admin-documentation.md)将供应商物料编号映射到你的内部物料编号，这样即使供应商使用自己的编号，行项目也能匹配。按列搜索即可查找条目。

## Manage Layouts、Custom Validation Rules 和 Transformation Rules <a id="manage-layouts-custom-validation-rules-and-transformation-rules"></a>

Purchase Order 卡片下方紧接着有三张卡片：

* **Manage Layouts**：为此文档类型启用 Manage Layouts 概览。请参阅 [Layout Manager](../layout-manager/)。
* **Custom Validation Rules**：启用自定义验证规则。点击 **Manage Validation Rules** 可打开规则。请参阅 [自定义校验规则](../custom-validation-rules.md)。
* **Transformation Rules**：启用转换规则。点击 **Manage Transformation Rules** 可打开规则。请参阅 [Transformation Rules](../transformation-rules/)。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles.png" alt="Manage Layouts、Custom Validation Rules 和 Transformation Rules 卡片"><figcaption><p>包含各自开关的三张卡片。</p></figcaption></figure>

## 审批与拒绝 <a id="approval-and-rejection"></a>

**Approval & Rejection** 卡片包含审批工作流，以及用户在审核或拒绝文档时看到的表单。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-zh.png" alt="已展开的批准与拒绝卡片，导出前审批已开启，并包含导出前需批准 V2、第二次批准、批准印章、批准历史、设计评审表和设计拒绝表选项"><figcaption><p>批准与拒绝卡片，导出前审批已开启。</p></figcaption></figure>

* **Approve before export**：文档必须先获得审批才能导出；在此之前它们会等待审核人处理。点击 **Design Approval Form** 可打开用于审批屏幕的 **Layout Builder**。开启之前，请确保审核人和权限已就绪。
* **Approve before export V2**：启用 Approval V2，以动态字段替代静态字段。仅当 **Approve before export** 开启时才会出现。
* **Second Approval**：增加一层审批。
* [**Approval Stamp**](approval/approval-stamp.md)：文档获批时为其添加印章。
* [**Approval History**](approval/approval-history.md)：在审批屏幕和字段验证中显示审批历史记录。
* **Design In Review Form**：使用 **Layout Builder** 配置审核表单的布局。
* **Design Reject Form**：使用 **Layout Builder** 配置拒绝表单的布局。

有关 **Layout Builder**，请参阅 [Layout Manager](../layout-manager/)。

## Vertex 税务验证

**Vertex Tax Verification** 卡片包含 **Design Vertex Tax Verification**。点击后会打开 Layout Builder，用于设计 DocBits 比较供应商税额和 Vertex 计算税额时用户看到的表单。**Vertex Tax Integration** 开关位于**Settings → Third-party integrations → Vertex Tax**（**Settings → Module → Order & Finance** 下的 **Vertex Tax Integration** 卡片只提供指向它的链接）。有关集成设置、触发条件 **Before Export** 或 **Before Approval**、容差设置和验证结果界面，请参阅 [Vertex 税额校验](vertex-tax-verification.md)。

## 电子发票验证 <a id="e-invoice-validation"></a>

**E-Invoice Validation** 卡片用于启用传入电子发票的验证，并允许你决定供应商在发票被拒绝时是否会收到通知。在您接收电子发票、并希望在到达时就拦截无效发票时使用它；通知供应商是可选的，因此在开启之前，请确认您的供应商应当收到此类消息。请参阅 [电子发票校验](../../../document-processing/e-documents/validation-rules/)。

## 表格提取 <a id="table-extraction"></a>

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction.png" alt="Table Extraction 卡片"><figcaption><p>Table Extraction 卡片。</p></figcaption></figure>

* **Skip table validation**：跳过表格数据的标准验证。开关开启时，表格仍会被检查，但结果始终被视为有效，因此提取的表格行永远不会被报告为无效。DocBits 不会因此变快。跳过验证会降低对错误提取行的保护，因此仅在表格内容已在其他地方检查过的文档类型上使用它。

## Total Amount Validation

**Total Amount Validation** 卡片设置文档的计算总金额与提取总金额的比较严格程度：完全匹配，或以金额或百分比表示的容差。该卡片适用于 Invoice、Order Confirmation、Credit Note 和 Customer Orders。请参阅 [Total Amount Validation](total-amount-validation.md)。

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-zh.png" alt="已展开的总金额验证卡片，开关“允许总金额存在一定的容差范围”已开启，并带有最大差异和单元字段"><figcaption><p>总金额验证卡片，容差已开启。</p></figcaption></figure>

## 导出设置 <a id="export-settings"></a>

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-zh.png" alt="已展开的导出设置卡片，包含多路导出、带有导出文件格式下拉列表的导出 PDF 格式以及替代导出"><figcaption><p>导出设置卡片。</p></figcaption></figure>

* **Multiple Export**：允许该文档类型有多个导出配置。默认关闭；未开启时，同一文档类型的第二个导出配置会被拒绝。请谨慎使用：多个导出到同一 ERP 的配置可能造成重复过账。
* **Export PDF Format**：**Export File Format** 用于设置导出文档时使用的 PDF 格式，例如 **Original Document**。
* [**Alternate Export**](purchase-order/alternate-export.md)：为指定的文档状态设置备用导出。选择对应的 **Status** 和 **Export Configuration**，然后启用此设置。

## 重复检测 <a id="duplicate-detection"></a>

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection.png" alt="Duplicate Detection 卡片"><figcaption><p>Duplicate Detection 卡片。</p></figcaption></figure>

此卡片包含 **Duplicate Document Detection**，其中的字段用于确定重复文档的判定条件和比较文档的时间间隔；此外还包含 **Duplicate Invoice Detection**、**Block Duplicate Document Export** 和 **Ignore Tax Free Line** 选项。这三项都带有 **Recommended** 标签。**Ignore Tax Free Line** 默认开启。有关如何处理被标记的文档，请参阅 [Duplicate Detection](duplicate-document-handling.md)。

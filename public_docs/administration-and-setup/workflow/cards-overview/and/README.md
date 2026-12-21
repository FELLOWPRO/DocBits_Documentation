# And

使用 **And** 卡来决定工作流在 **When** 触发后是否应继续。在 **Then** 操作之前添加所需的检查。每张卡片都会显示需要填写的字段，例如 **Operator**、**Field Name** 或 **Value**；屏幕截图显示可用的卡片模板，而不是完整的规则。

在 **Workflow Builder** 中，选择 **And...** 下的 **Add Card**。在左侧选择类别，或在 **Search Card** 中输入卡片名称。选择卡片预览以将其添加到工作流中。您可以滚动预览列表以查看更多卡片。使用 **×** 关闭选择器而不选择另一张卡。配置卡片后，保存工作流。请参阅 [Workflow](../../) 了解周围的 **When**、**And** 和 **Then** 步骤。

## 与采购订单比较

使用这些卡将订单或发票数据与采购订单进行比较，例如单价、承诺的交货日期、费用或数量。选择字段、Operator 以及所选卡要求的任何容差。各卡参见[与采购订单比较](compare-with-purchase-order/)。

<figure><img src="../../../../.gitbook/assets/prior-u035-zh.png" alt="采购订单比较条件。"><figcaption><p>采购订单比较条件。</p></figcaption></figure>

## 文档字段

选择此类别可检查复选框或字段状态、将字段与值进行比较，或比较两个字段。填写所选卡片上的 **Field Name** 和 **Operator** 占位符。有些比较还要求提供容差。请参阅[文档字段](document-field/)。

<figure><img src="../../../../.gitbook/assets/prior-u036-zh.png" alt="文档字段条件。"><figcaption><p>文档字段条件。</p></figcaption></figure>

## 日期和时间

使用 **Date & Time** 将日期或时间与范围进行比较，或将 **Today** 与所选日期进行比较。在卡片中选择 **Operator** 和日期值。请参阅[日期和时间](date-and-time/)。

<figure><img src="../../../../.gitbook/assets/prior-u037-zh.png" alt="日期和时间条件。"><figcaption><p>日期和时间条件。</p></figcaption></figure>

## 文档

当工作流应依赖于 **document type** 或 **sub-organization** 时，请使用这些卡。选择卡片中指定的类型或组织。请参阅[文档](document/)。

<figure><img src="../../../../.gitbook/assets/prior-u038-zh.png" alt="文档条件。"><figcaption><p>文档条件。</p></figcaption></figure>

## 逻辑

此类别包括使用决策表、HTTPS 响应、模块可用性、报价项目价格、机会值或两个值的检查。打开特定卡片并填写其指定的占位符；例如，HTTPS 卡要求 URL、方法和接受的状态码。请参阅[逻辑](logic/)。

<figure><img src="../../../../.gitbook/assets/prior-u039-zh.png" alt="逻辑条件。"><figcaption><p>逻辑条件。</p></figcaption></figure>

## 状态

使用 **Status** 检查文档是否具有选定状态，或其状态是否在选定集中。在卡片中选择 **Operator** 和 **Status**。请参阅[状态](status/)。

<figure><img src="../../../../.gitbook/assets/prior-u040-zh.png" alt="状态条件。"><figcaption><p>状态条件。</p></figcaption></figure>

## 表格

这些卡检查文档表格行。可见选项包括日期检查、文本模式、保质期和列之间的比较。在选择 Operator 或模式之前，请选择表格名称和列名称。请参阅[表格](table/)。

<figure><img src="../../../../.gitbook/assets/prior-u041-zh.png" alt="数据表格条件。"><figcaption><p>数据表格条件。</p></figcaption></figure>

## 与报价比较

使用这些卡将商品与报价数据进行比较。可见选项包括项目 ID、供应商类型、供应商项目 ID、单价和计量单位。**Operator** 和数据占位符取决于您选择的卡片。

<figure><img src="../../../../.gitbook/assets/prior-u042-zh.png" alt="报价价格条件。"><figcaption><p>报价价格条件。</p></figcaption></figure>

## 分配对象

当条件取决于已分配的用户或组时，使用 **Assignee**。选择是与一个用户或组进行比较，还是与选定的一组进行比较。请参阅[Assignee](assignee/)。

<figure><img src="../../../../.gitbook/assets/prior-u043-zh.png" alt="分配条件。"><figcaption><p>分配条件。</p></figcaption></figure>

[详细的报价比较卡和 Any/All 行为](../quote-comparison-guide.md)。

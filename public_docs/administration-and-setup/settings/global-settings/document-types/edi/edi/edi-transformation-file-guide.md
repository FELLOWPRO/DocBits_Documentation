# EDI 转换文件指南

**转换**配置将 EDI 输入转换为 DocBits 使用的结构化 XML。它是一个 **XSLT** 样式表。本指南面向维护电子文档格式的人员；您需要一份有代表性的 EDI 文档来验证更改。

## 打开转换

1. 转到 **设置 → 文档处理 → 文档类型**，并为要配置的文档类型打开 **电子文档**。
2. 展开 **EDI** 格式。其步骤以流水线卡片的形式显示。选择 **转换** 卡片（类型 XSLT）。截图显示的是 **采购订单** 文档类型；其他文档类型的步骤相同。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-zh.png" alt="EDI 格式列表，转换 XSLT 位于预览和提取路径上方"><figcaption>选择 EDI 格式的转换步骤。</figcaption></figure>

## 读取样式表和版本

页眉显示格式和包含其版本的下拉菜单；**Active** 标记当前使用的版本。样式表显示在编辑器中。所示示例使用 `xsl:value-of` 将订单号（`//BEG/BEG03`）和订单日期等值从 EDI 输入复制到 `PURCHASE_ORDER` XML 结构中，每个 `PO1` 行项目对应一个 `ORDER_LINE`。发票转换的工作方式相同，但生成的是发票结构。您的文档可能使用不同的 EDI 路径。**格式** 会整理源代码以便阅读；它不会激活某个版本。如果您编辑默认步骤，DocBits 会先创建贵组织自己的副本。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-transformation-zh.png" alt="转换 XSLT 编辑器，显示活动版本和采购订单映射"><figcaption>采购订单的活动 EDI 转换。</figcaption></figure>

**编辑**（或版本下拉菜单中的铅笔）会创建用于更改的**草稿**。请检查并测试草稿，然后通过下拉菜单中的勾号将其激活。已激活的版本会替换之前的活动版本。垃圾桶图标用于删除不需要的草稿；仅当存在多个版本时，才会为未激活的草稿提供该图标。

## 激活前测试

选择一个 **示例文档**（该格式的最新文档之一，或粘贴的文档 ID 或 URL），然后点击 **运行所有步骤**。将返回的输出与原始文档以及您预期的 XML 字段进行比对。

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="转换测试面板，带有文档 ID 字段和测试按钮"><figcaption>使用有代表性的 EDI 文档测试所选的转换。</figcaption></figure>

转换之后，DocBits 使用[提取路径](edi-extraction-paths-file-guide.md)将 XML 值映射到字段。[预览文件](edi-preview-file-guide.md)控制可读的显示。演示请参阅 [EDI 视频指南](edi-videos.md)。

## 文档类型和激活

* 对于检测出的电子文档格式，组织专属（自定义）文件优先于默认文件。
* 请检查转换后 XML 中哪个节点提供文档类型（`invoice_type`）；路径取决于格式。渲染后的预览不能证明已保存的文档类型正确。
* **保存** 会保存草稿；测试后通过勾号激活。XSLT 不是格式正确的 XML 时，保存处于禁用状态。

有关显示为发票的贷项通知单（类型代码 381/261），请参阅[分类故障排查指南](../credit-note-recognized-as-invoice.md)。

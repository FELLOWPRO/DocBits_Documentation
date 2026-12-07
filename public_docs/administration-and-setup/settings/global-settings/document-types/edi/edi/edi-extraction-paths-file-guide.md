# EDI 提取路径文件指南

**提取路径**配置告诉 DocBits 在结构化 EDI/XML 文档中的什么位置查找文档值。它将文档字段和表格列映射到 XPath 表达式。只有当您为组织管理电子文档格式时，才应更改此配置。

## 打开提取路径

1. 转到 **设置 → 文档处理 → 文档类型**。
2. 为您要配置的文档类型打开 **电子文档**。下面的截图显示的是 **采购订单**；其他文档类型的步骤相同。
3. 展开 **EDI** 格式，然后选择 **提取路径** 卡片（类型 JSON）。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-zh.png" alt="EDI 列表，提取路径标记为 JSON"><figcaption>EDI 具有独立的转换、预览和提取路径步骤。</figcaption></figure>

如果需要更改其他 EDI 组件，请使用相应的[转换](edi-transformation-file-guide.md)或[预览](edi-preview-file-guide.md)指南。

## 读取映射

详情页面的页眉显示格式和版本下拉菜单；**Active** 标记表示当前使用的版本。JSON 映射位于编辑器中。**格式** 会整理 JSON 以便阅读；它不会激活某个版本。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-extraction-paths-zh.png" alt="提取路径详情，显示活动版本、JSON 编辑器和格式按钮"><figcaption>采购订单的活动 EDI 映射。</figcaption></figure>

JSON 包含两个主要部分：

* `fields` 将 `invoice_id` 等 DocBits 字段映射到该值在 XML 中的 XPath。
* `tables` 通过 `row_path` 标识重复的行，并用 `name` 和 `path` 映射每个表格列。

例如，所示的采购订单映射包含 `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`。其表格 `order_table` 使用 `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`，每个列路径（例如 `ITEM_NUMBER/text()`）相对于某一行。您的 XML 结构和 DocBits 字段名称可能不同；请从您自己的示例文档中复制路径，而不要照搬此示例。

## 创建并检查更改

**编辑**（或版本下拉菜单中的铅笔）会创建**草稿**。请在该草稿中更改 JSON。JSON 无效时，**保存** 处于禁用状态。激活之前，请对照您的 XML 检查字段名称和路径。下拉菜单中草稿的勾号会激活该版本；激活新版本会替换之前的活动版本。垃圾桶图标仅用于删除不需要的草稿。

选择 **示例文档** 并点击 **运行所有步骤**。将返回的值与源文档进行比较。

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="提取路径测试面板，带有文档 ID 输入框和测试按钮"><figcaption>在激活草稿之前，使用真实的 EDI 示例文档测试所选映射。</figcaption></figure>

示例列表中没有您自己的文档？请将其文档 ID 或 URL 粘贴到 **示例文档** 中；在 DocBits 中打开已上传的文档即可复制其 ID。有关这些文件的背景信息，请参阅 [EDI 设置](README.md)和 [EDI 视频指南](edi-videos.md)。

## 实际生效的规则与激活

如果电子贷项通知单显示为 Invoice，请按照[分类故障排查指南](../credit-note-recognized-as-invoice.md)进行检查。该指南涵盖实际生效的自定义或默认源代码、类型代码、提取路径以及安全激活步骤。

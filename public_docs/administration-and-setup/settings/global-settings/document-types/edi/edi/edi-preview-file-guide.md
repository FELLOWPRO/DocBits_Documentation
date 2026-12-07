# EDI 预览文件指南

**预览**文件控制结构化 EDI 文档如何显示给人阅读。在 DocBits 中，它是一个 **XSLT** 配置，与 **提取路径** JSON 映射相互独立。如果您为组织维护电子文档格式，请使用本指南。

## 找到预览文件

1. 转到 **设置 → 文档处理 → 文档类型**，并为相关文档类型打开 **电子文档**。
2. 展开电子格式，例如 **EDI**。
3. 选择 **预览** 卡片（类型 XSLT）。该卡片即样式表文件；如需测试，请在详情页面上使用 **示例文档** 和 **运行所有步骤**（见下文）。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-zh.png" alt="EDI 列表，显示独立的预览 XSLT 和提取路径 JSON 行"><figcaption>选择 EDI 格式的预览步骤（XSLT）。</figcaption></figure>

## 了解编辑器和版本

详情页面的页眉显示格式和版本下拉菜单。**Active** 标记当前使用的版本。编辑器中是一个 XSLT 样式表。其中的 HTML 和 CSS 控制布局和外观；XSLT 从结构化文档中插入值。**格式** 会整理源代码以便阅读，不会激活某个版本。

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-preview-zh.png" alt="预览 XSLT 详情，显示活动版本、样式表和格式按钮"><figcaption>预览样式表及其版本。</figcaption></figure>

**编辑**（或版本下拉菜单中的铅笔）会创建用于编辑的**草稿**。检查更改后，通过下拉菜单中的勾号激活草稿。已激活的版本会替换之前的活动版本。仅使用垃圾桶图标删除不需要的草稿。样式表不是格式正确的 XML 时，**保存** 处于禁用状态。

## 测试预览

选择一个 **示例文档** 并点击 **运行所有步骤**。检查所显示的文档，查看标签、值和表格行是否易于阅读。

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="预览 XSLT 测试面板，带有文档 ID 字段和测试按钮"><figcaption>在激活之前，使用真实的示例文档测试所选的预览版本。</figcaption></figure>

有关字段到 XML 的映射，请使用[提取路径指南](edi-extraction-paths-file-guide.md)。有关源转换步骤，请参阅[转换指南](edi-transformation-file-guide.md)。[EDI 视频指南](edi-videos.md)提供了演示。

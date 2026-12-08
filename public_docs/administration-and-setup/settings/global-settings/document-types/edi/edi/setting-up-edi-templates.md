---
hidden: true
---

# 配置 EDI 属性

DocBits 中的 EDI 模板由某个文档类型的一种电子文档格式的最多四个文件组成。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下管理所有这些文件：打开格式分组（例如 **EDI**），每个文件显示为一张卡片，带有 **默认** 或 **自定义** 标记、其类型（JSON 或 XSLT）、版本和日期。

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-zh.png" alt="电子文档管理中展开的 EDI 格式，显示转换、提取路径和预览卡片（以箭头连接），下方为结构描述，每张卡片均标有默认及其类型"><figcaption><p>EDI 格式的三个步骤和结构描述。</p></figcaption></figure>

点击卡片即可打开其编辑器。详情页面在页眉中显示 **版本** 下拉菜单（正在使用的版本标记为 **Active**）、**示例文档** 选择器、**运行所有步骤**、编辑器和 **保存**。在代码视图中，您可以使用 **格式** 重新缩进代码。编辑默认文件时，会先以草稿形式创建贵组织自己的副本；通过版本下拉菜单激活某个版本，使其生效。

| 文件 | 类型 | 用途 | 详情 |
| :--- | :--- | :--- | :--- |
| 结构描述 | JSON | 将重复的 EDI 段分组；DocBits 随后生成中间 XML。 | [指南](edi-structure-descriptor-file-guide/README.md) |
| 转换 | XSLT | 将中间 XML 映射到 DocBits 使用的结构化 XML。它不是直接的 JSON 到 XML 操作。 | [指南](edi-transformation-file-guide.md) |
| 提取路径 | JSON | 将所得 XML 映射到 DocBits 字段和表格列的 XPath 表达式。 | [指南](edi-extraction-paths-file-guide.md) |
| 预览 | XSLT | 文档的可读显示；单独配置。 | [指南](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-zh.png" alt="EDI 格式的转换步骤，代码选项卡中版本下拉菜单显示 v4 已启用，另有编辑按钮、示例文档字段和 XSLT 样式表"><figcaption><p>转换（XSLT）编辑器，页眉中带有版本下拉菜单。</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-zh.png" alt="EDI 格式的提取路径步骤，显示字段和表格的 JSON 映射"><figcaption><p>提取路径（JSON）编辑器，包含字段和表格路径。</p></figcaption></figure>

## 激活前测试

打开您要检查的模板，选择一个 **示例文档** 并点击 **运行所有步骤**。结果会显示所选版本的输出，以便您使用有代表性的消息进行验证。请使用真实示例测试字段、行和金额，并在激活之前验证草稿。完整概览请参阅 [EDI 设置概述](README.md)。

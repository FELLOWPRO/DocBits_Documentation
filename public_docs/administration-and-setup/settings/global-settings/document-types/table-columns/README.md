# 表格列

表格列定义文档类型的行项目表包含哪些列：DocBits 会向每列提取什么内容、用户在验证屏幕上看到什么内容，以及导出时发送到 ERP 的内容。

**位置：**Settings → Document Processing → Document Types → 文档类型卡片 → **Tables** 链接（页面标题为 *Table columns*）。只有管理员可以打开它。该页面配置的是行项目表的列，而不是仪表板的列。

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-zh.png" alt="发票文档类型的 Table columns 列表，某一列的 Use AI 下拉菜单已展开，提供“默认”“是”和“否”"><figcaption><p>Table columns 列表。某一列的 Use AI 下拉菜单提供“默认”“是”和“否”。</p></figcaption></figure>

## 您会看到什么

每一行对应一个表格中的一列。列表显示：

| 列 | 含义 |
|---|---|
| **列名称** | 技术名称，根据标题生成（大写字母，单词之间用下划线分隔）。用于脚本、导出映射和 API。之后无法更改。 |
| **标题** | 在验证屏幕上显示的标签。点击标题可就地编辑，也可使用 *操作* 列中的翻译图标（*更新翻译键*）。 |
| **列类型** | Amount、STRING、Date、Number 或 BOOLEAN。决定验证和格式设置方式。 |
| **表格名称** | 此列所属的表格，例如 `INVOICE_TABLE`。 |
| **Required** | 只要任意行中的此列为空，文档就无法获批。 |
| **Read Only** | 用户可以看到该值，但无法编辑。 |
| **隐藏** | 此列既不显示，也不会导出。可用于关闭不需要的默认列。 |
| **Use AI** | 三态 AI 选择：默认继承文档类型的 AI 选择，是明确请求该列，否将其排除出基础架构。此设置独立于必填、只读和隐藏。请参阅 [Use AI：默认、是或否](editing-and-deleting-columns.md#use-ai-default-yes-or-no)。 |
| **操作** | 翻译图标：打开 *更新翻译键* 对话框。信息图标：显示标签的来源（您的翻译、默认值或键）。三点菜单：*Delete*，仅适用于贵组织创建的列；默认列只能隐藏。 |

列表上方有一个**搜索字段**，用于筛选各行（它会搜索所有单元格）。列表的列可以通过拖放重新排序；该顺序仅保存在您的浏览器中。另有两个按钮：

* **创建新表格**：为文档类型添加第二个行项目表（例如，在项目表旁添加费用表）。对话框会要求输入 *Table name*：它以大写形式存储，可包含字母、数字、连字符和下划线（不含空格），并且必须唯一。
* **添加新表格列**：打开 [添加新列](adding-a-new-column.md) 中所述的对话框。

## 默认列和自定义列

每种文档类型都自带一组默认列（发票包括：项目编号、描述、数量、单价、总金额、税额等）。这些列属于 DocBits，而非贵组织，因此无法删除；您可以将其隐藏。自行添加的列属于贵组织，可以删除。

{% hint style="info" %}
**更改仅适用于新文档。** 添加、隐藏或删除的列会应用于更改后上传或重新启动的文档。仪表板上已有的文档会保留提取时的表格。重新启动文档以应用新配置。
{% endhint %}

## 相关页面

* [用途和使用方式](purpose-and-use.md)：表格列会显示在哪里
* [添加新列](adding-a-new-column.md)
* [编辑和删除列](editing-and-deleting-columns.md)
* [最佳实践](best-practices-2.md)
* [故障排除](troubleshooting-1.md)
* [表格的 Structured Output](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)：AI 如何使用这些列
* [训练行字段 / 表格训练](../../../../setup/document-training/training-line-fields-table-training/README.md)：教 DocBits 识别供应商的表格位置
* [AI 表格](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)：用户在验证屏幕上看到的内容

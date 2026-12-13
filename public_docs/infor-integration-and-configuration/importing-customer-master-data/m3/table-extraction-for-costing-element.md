# 导入 M3 成本要素以用于表格提取

如果在打开文档时 DocBits 提示**“成本要素配置不正确”**，请让管理员同时检查已导入的成本要素数据和表格提取设置。本指南说明在哪里准备数据，以及在 DocBits 中的哪里进行检查。

## 1. 准备 M3 导出

1. 在 M3 环境中打开 **PPS280**，选择贵组织所需的成本要素行。可用的菜单和行取决于您的 M3 租户和权限。
2. 如果 M3 界面提供 **Tools → Export to Excel**，请导出所选行或所有必需的行。导出前请确认范围：下方所示的历史对话框有最大行数限制。
3. 保留原始导出文件。请在副本上操作，以便将每个映射列与其 M3 来源逐一核对。

<figure><img src="../../../.gitbook/assets/image (431).png" alt="历史 M3 PPS280 示例，已打开 Tools 菜单以导出到 Excel"><figcaption><p>历史 M3 示例：请在您自己的租户中找到导出操作。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="历史 M3 Export to Excel 对话框，包含所选行、所有行和数据格式选项"><figcaption><p>历史 M3 示例：请有意识地选择行和格式。</p></figcaption></figure>

## 2. 为 DocBits 准备 CSV

在保存为 CSV 之前，请将导出内容映射到以下列名。请与您的 M3 管理员确认每个源列的含义；Excel 导出中的列字母位置并不是稳定的接口。

| DocBits 列 | 在 M3 导出中需核对的值 |
| --- | --- |
| `costing_element` | 成本要素代码 |
| `description` | 可读的要素名称 |
| `charge_operator` | 费用运算符 |
| `charge_type` | 费用类型 |
| `distribution_method` | 分配方法 |
| `distribution_type` | 分配类型 |
| `charge_sequence_number` | 序号（如果您的配置提供） |

请从 CSV 副本中删除无关的列。导入前请检查几行数据，包括特殊字符和空值。下方截图是一个**较早的 M3 电子表格示例**，并非 DocBits 导入模板。

<figure><img src="../../../.gitbook/assets/image (106).png" alt="历史 M3 电子表格，映射前包含成本要素代码、名称及其他源列"><figcaption><p>仅使用该电子表格来识别源数据；请按含义映射其列。</p></figcaption></figure>

## 3. 在 DocBits 中导入

1. 打开 **Settings → Document Processing → Lookup Master Data**。
2. 在 **Imported** 中，点击**加号**按钮。这将打开 **Upload CSV**。
3. 在 **Data Type** 中输入 `costing_element`，并在 **File** 中选择您的 CSV。
4. 将 **Delimiter** 设置为文件所用的分隔符。当前对话框最初可能显示 `;`；请不要假定文件使用逗号。
5. 上传前，请与管理员一起检查 **On Conflict**、**Replace All** 和 **Auto Generate Id**。这些选择可能会更改已导入的数据。**Cancel** 关闭对话框而不导入；在确认 CSV 和选项后，**Upload** 开始导入。
6. 导入后，在 **Imported** 下打开新条目，确认可以看到预期的成本要素代码和描述。

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="当前 DocBits 英文界面的 Lookup Master Data 页面，显示 Imported 组及其加号按钮"><figcaption><p><em>图示语言 · 英语</em> — Imported 旁边的加号按钮用于打开 CSV 上传对话框。</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="当前英文界面的 Upload CSV 对话框，显示 Data Type、File、Delimiter、On Conflict、Replace All 和 Auto Generate Id"><figcaption><p><em>图示语言 · 英语</em> — 上传前请使文件的分隔符与设置一致，并检查替换选项。</p></figcaption></figure>

## 4. 检查提取设置

打开 **Settings → Document Processing → Classification and Extraction → Extraction**，找到 **Table extraction for costing element**。请检查该设置已为您正在测试的文档类型配置。然后重新打开合适的文档，确认最初的配置错误已消失。如果错误仍然存在，请将文档类型、成本要素代码和完整的错误文本提供给管理员。

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="当前 DocBits 英文界面的 Classification and Extraction 页面，Extraction 部分显示 Table extraction for costing element 设置"><figcaption><p>该设置位于 Classification and Extraction 的 Extraction 部分。</p></figcaption></figure>

Lookup Master Data 和 Upload CSV 对话框的 Sandbox 截图展示了合成组织 **DocBits Documentation Test A** 中的当前控件。编写本指南时没有上传任何 M3 导出文件或 CSV，因此必须在您自己的环境中核实导入结果。

**相关指南** · [M3](README.md) · [字段映射](../field-mappings.md)

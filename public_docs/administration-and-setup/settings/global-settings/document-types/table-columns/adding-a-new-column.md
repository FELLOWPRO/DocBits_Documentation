# 添加新列

当每个行项目都需要采集某个值，而默认列无法满足需求时，可以添加一列，例如成本中心、项目编号或内部物料编号。

## 开始之前

* 确定该列所属的**表格**。大多数文档类型只有一个表格（例如 `INVOICE_TABLE`）。如果列表为空，请先点击 **Create new table**；该对话框只要求填写表格名称。
* 确定**类型**：金额使用 **Amount**，数量使用 **Number**，日期使用 **Date**，是/否使用 **BOOLEAN**，其他情况使用 **STRING**。下拉菜单正是显示这些标签。保存后无法更改类型。
* 检查是否已有含义相同但被隐藏的**默认列**。隐藏列会带有 _Hidden_ 标记；因此请取消隐藏该列，而不是创建重复列。

## 步骤

1. 打开 **Settings → Document Processing → Document Types**，然后点击文档类型卡片页脚中的 **Tables** 链接。该页面标题为 *Table columns*，仅管理员可用。
2. 点击 **Add new table column**（添加新的表格列）。

<figure><img src="../../../../../.gitbook/assets/table-columns_add-dialog.png" alt="包含 Title、Is column required、Select column type 和 Select Table 的新增表格列对话框"><figcaption><p>添加新表格列</p></figcaption></figure>

3. 填写对话框：

| 字段                    | 填写内容                                                                                                                                                              |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Title**               | 用户在验证界面上看到的标签，例如 `Cost Centre`。仅使用字母和数字（对话框提示为 *Only use Words and numbers*）。空格会变成下划线；变音符号和连字符会被拒绝。DocBits 会根据该值以大写形式生成技术性 _Column name_（`COST_CENTRE`）。 |
| **Is column required?** | 如果任何行的该列为空时都不允许审批文档，请勾选。                                                                                       |
| **Select column type**  | 参见上方的类型列表。                                                                                                                                                |
| **Select Table**        | 添加该列的表格。当文档类型有一个或两个表格时会预先选中。                                                                                                                                         |

4. 点击 **继续**。确认对话框会提示：新列适用于**所有供应商今后的所有发票**，而不仅仅是当前打开的文档。

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-zh.png" alt="确认对话框“创建新的表格列？”及“取消”和“创建列”按钮"><figcaption><p>在为所有供应商创建该列之前进行确认。</p></figcaption></figure>

5. 创建列后，在列表中检查设置。只读和隐藏初始为关闭。Use AI 初始为默认；自定义列通常不会因此被请求。如需结构化 AI 提取该列，请选择是。

## 添加后

* **现有文档中的该列为空**。更改后上传或重新启动的文档会填充该列。
* 对于配置了**训练规则**的供应商，请在表格训练中打开该供应商的一份文档，并映射新列；否则该供应商的该列会一直为空。参见[定义表格和列](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md)。
* 对结构化 AI 提取，将自定义列的 Use AI 设为是，并检查预览。仅创建列不会请求它。还需检查供应商映射和指令，重新处理测试文档并核对结果。
* 如果 ERP 需要接收该列，请将其添加到**导出映射**中，参见[导出](../../../document-processing/export/)。

## 消息

| 消息                                                                       | 含义                                                                                       |
| -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| _Column name already exists_                                               | 表格中已存在具有此技术名称的列，可能是被隐藏的默认列。请选择其他标题，或取消现有列的 _Hidden_ 标记。          |
| _Another column with this name already exists._                            | 保存时服务器发现已有同名的列。请选择其他标题。 |
| _Column name already exists – Please activate it in Table Column settings_ | 创建列失败时显示的通用消息。如果该名称并未被占用，请检查标题和类型后重试；如果仍然失败，请联系支持团队。 |
| _No table exists. Please create table before creating columns._            | 此文档类型尚无表格：请先点击 **Create new table**。                         |

关于 AI 如何使用这些列，请参阅[表格的 Structured Output](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)。

# 编辑和删除列

复选框控制必填、可编辑性和可见性。Use AI 通过下方说明的三态下拉菜单单独配置。

标记和 Use AI 直接在列表中更改。标题可就地编辑，也可在 *Update translation key* 对话框中编辑（见下文）。

**位置：** Settings → Document Processing → Document Types → 文档类型卡片 → **Tables** 链接（仅管理员）

## 切换标记

勾选或取消勾选行中的复选框。更改会立即保存；不会出现确认消息。

| 标记 | 开启 | 关闭 |
|---|---|---|
| **Is Required** | 任何行中的该列为空时，审批会被阻止；验证界面会标记该单元格。 | 允许单元格为空。 |
| **Read Only** | 显示该值，但无法覆盖输入。适用于来自查找或脚本的值。 | 用户可以编辑该单元格。 |
| **Hidden** | 该列会从验证界面和导出结果中消失，但数据会保留。 | 显示并导出该列。 |


{% hint style="info" %}
标记仅对更改后上传或重新启动的文档生效。打开的文档会保留当前表格，直到重新启动。
{% endhint %}

## 重命名标题

有两种方式：

* 点击列表中的标题，在 *Update title* 弹出框中修改文字并按 Enter。
* 点击 *Actions* 列中的翻译图标，打开 *Update translation key* 对话框。它显示 *Column name*（只读）、*Title* 和 *Translation Key*（只读，带有 **Auto-Generate** 按钮），以及按钮 **Back** 和 **Update**。点击 **Update** 后会出现确认消息。

<figure><img src="../../../../../.gitbook/assets/table-columns-translation-key-20261207-zh.png" alt="列 ITEM_NUMBER 的“更新翻译密钥”对话框，包含列名、标题和翻译关键词，以及后退和更新按钮"><figcaption><p><strong>Update translation key</strong> 对话框。</p></figcaption></figure>

旁边的信息图标会显示当前生效的标签及其来源。只有标签会更改；技术性的 *Column name* 保持不变，因此脚本、导出映射和已训练规则仍可正常工作。

## 更改类型或表格

无法更改。隐藏该列（如果是组织自建的列，也可以删除），然后添加一个类型正确的新列。

## 删除列

只有组织创建的列才提供删除操作。默认列无法删除；请改为将其隐藏。

1. 打开 *Actions* 列中的三点菜单，然后选择 **Delete**。默认列不会显示此选项。
2. 该列会立即被删除。没有确认对话框，因此请在点击前检查该行。

<figure><img src="../../../../../.gitbook/assets/table-columns-row-menu-20261207-zh.png" alt="Table columns 列表，某一行的三点菜单已展开，显示删除项"><figcaption><p>列的三点菜单提供 <strong>Delete</strong>。</p></figcaption></figure>

删除后的影响：

* 该列会从配置中移除。**此后**处理的文档将不再包含该列。
* 已提取的文档会保留该列及其值，直到重新启动。
* 已训练规则中对该列的映射仍会对其他列继续生效；已删除列的映射会被忽略。
* 如果导出映射或脚本引用了该列，请移除相应引用；否则导出或脚本会因找不到列而失败。

## 撤销删除

无法从列表中恢复已删除的列。您可以用相同的标题重新添加它：技术名称根据标题生成，因此新列会获得相同的 *Column name*。之后请检查映射和脚本是否按预期工作。

## Use AI：默认、是或否 <a id="use-ai-default-yes-or-no"></a>

打开正确文档类型及表格的[Table columns](README.md)。**利用人工智能 (Use AI)** 是三态下拉选择，不是复选框；更改后立即保存。

| 当前菜单选项 | 对基础架构的影响 |
| --- | --- |
| **Default · 已请求** 或 **默认值 · 未请求** | 采用 DocBits 对该文档类型和列名的默认 AI 选择。“默认”不等于始终开启，也不等于始终关闭。 |
| **是的，已请求** | 明确要求 AI 返回该配置列。 |
| **No · 未请求** | 从基础架构中排除此列，即使它通常属于默认 AI 请求。 |

恢复“默认”会移除明确的是/否选择。新建自定义列通常不属于默认 AI 列集合；若需要 AI 返回，应选择“是”。默认 AI 列不等于所有系统自带列，请以显示的实际效果和预览为准。

**Required**、**Read Only**和**隐藏**分别控制完整性检查、可编辑性和可见性，不替代 AI 选择。“否”不会删除列或清除已有值，也不阻止规则、脚本或其他来源填充值。供应商训练和额外 AI 标签可能扩展实际请求，相关矛盾也需要处理。Structured Output 开关不会自动替换纯规则提取结果。

另请参阅[表格的 Structured Output](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)。

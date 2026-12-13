# 规则执行日志

**Rule Execution Logs**（规则执行日志）显示您的规则对文档做了什么。对于每一次记录其执行情况的规则评估，日志都会保存结果、文档、规则和原因。可用它查明验证规则为何触发或保持沉默、转换规则为何更改了值或被跳过，以及布局选择规则为何选择了某个布局或没有选择。

同一页面服务于三种规则：

* [自定义验证规则](custom-validation-rules.md)
* [转换规则](transformation-rules/README.md)
* [布局选择规则](layout-manager/layout-selection-rules.md)

## 规则何时被记录

只有开启了 **Log execution** 选项的规则才会写入日志条目。该选项按规则设置，**默认关闭**，因此新规则在您开启它之前不会留下任何记录。开启后，该规则的每一次评估都会被记录，包括规则不适用的评估。对于按表格行运行的规则，每一行可能写入一个条目。

{% hint style="warning" %}
分析规则时请开启 **Log execution**，之后再将其关闭。日志表会随着每次评估不断增长。我们没有发现这些条目有自动保留或清理机制，页面也不提供删除它们的方式。在高处理量的文档类型上长期开启记录的规则会产生大量条目。
{% endhint %}

## 打开日志

1. 打开 **设置 → 文档处理 → 文档类型**。
2. 在文档类型的卡片上，选择 **Logs**。

只有当该文档类型至少启用了其中一项规则功能（Manage Layouts、Custom Validation Rules 或 Transformation Rules）时，卡片上才会出现 **Logs** 链接。请在文档类型的**更多设置**（齿轮图标）中开启它们。日志始终属于某一种文档类型：每次搜索都限于该页面的文档类型。

管理员还有第二个入口，即在**仪表板**中。文档的行操作 **Rule Execution Logs** 会在全屏对话框中打开同一个列表。文档及其文档类型已预先填好，搜索设为 **Document**，规则类型设为 **Validation**；更改规则类型即可查看同一文档的其他规则。只有该文档类型启用了其中一项规则功能时，才会显示此操作。

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207-zh.png" alt="从仪表板中的文档打开的规则执行日志对话框，筛选条件已填好"><figcaption><p>同一列表以全屏对话框的形式显示，由仪表板中文档的行操作打开。</p></figcaption></figure>

该页面是只读的。它不允许导出、更改或删除条目。

## 搜索和筛选

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-zh.png" alt="规则执行日志页面，日志条目表格上方有搜索筛选器：查找、规则类型、结果、已执行、起始日期和迄今为止"><figcaption><p>规则执行日志页面：上方是筛选器，下方每次评估占一行。在您搜索之前，表格会提示需要输入的内容。</p></figcaption></figure>

页眉显示标题、文档类型，以及（在有效搜索之后）日志条目的数量。刷新按钮会重新加载列表。

DocBits 不会一次列出某个文档类型的所有条目。您需要先说明要查找什么。

| 筛选器 | 作用 |
| --- | --- |
| **Find by** | 选择搜索方式：**Rule key**、**Rule ID** 或 **Document**。 |
| 搜索字段 | 输入值。其标签随 **Find by** 变化（规则键、规则 ID 或文档 ID）。您停止输入后不久，搜索就会开始。必须输入一个值。 |
| **Rule Type** | **All**、**Validation**、**Transformation** 或 **Layout selection**。按 **Document** 搜索时，必须选择 **Rule Type**。 |
| **Outcome** | 将列表限制为某一种结果，例如 **failed**。请参阅下方的结果表。 |
| **Executed** | **All**、**Executed** 或 **Not executed**。 |
| **From Date** / **To Date** | 按评估时间限制列表。两个日期当天都完整包含，从 UTC 00:00:00 到 23:59:59。如果 **From Date** 晚于 **To Date**，页面会显示错误。 |

在您输入值之前，表格会提示缺少什么，例如*搜索规则键、规则 ID 或文档*，或*选择规则类型*。如果没有匹配项，则显示*未找到规则执行日志*。

## 结果

**Outcome** 取决于规则的种类。无论规则类型是什么，筛选器都会提供所有值。

| 规则类型 | 结果 |
| --- | --- |
| Validation | **passed**、**failed**、**skipped** |
| Transformation | **applied**、**no_change**、**skipped** |
| Layout selection | **matched**、**not_matched** |

**Executed** 表示规则的逻辑是否运行过。如果规则的 **Applies when** 条件将该文档排除在外，则它会被记录为未执行。

## 表格

最新的条目排在最前面。该表不可排序，也没有列筛选器。每页可以显示 10、25（默认）或 50 个条目。

| 列 | 含义 |
| --- | --- |
| **Executed At** | 规则被评估的时间。 |
| **Outcome** | 结果，以彩色标签显示。 |
| **Rule** | 规则键和规则类型。 |
| **Scope** | 规则作用的位置，例如标题字段或表格列。 |
| **Document ID** | 文档及其文档类型。按文档搜索时会隐藏，因为每一行都属于同一份文档。 |
| **Row** | 表格行，适用于按行运行的规则。 |
| **Severity** | 规则的严重程度，适用于验证规则。 |

## 条目详情

选择一行，即可在页面右侧打开详情。

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="已跳过的转换规则日志条目的详情，Log Details 中包含条件跟踪"><figcaption><p>条目的详情。跟踪显示规则预期的是 <code>abcd</code>，而在文档中找到的是 <code>911892112</code>。</p></figcaption></figure>

详情列出以下字段：**outcome**、**executed**、**rule_type**、**rule_key**、**rule_id**、**doc_id**、**doc_type**、**scope**、**target_field**、**row_index**、**severity**、**created_on** 和 **created_by**。由规则引擎自己写入的条目，其创建者显示为 **Rule engine**。

**Log Details** 以 JSON 形式显示完整记录。如果规则有 **Applies when** 条件，记录中就包含**条件跟踪**：每一行条件对应一项，包含运算符、字段、预期值、文档的实际值，以及该行是否通过。阅读方法请参阅[查看日志中的条件跟踪](rule-conditions-applies-when.md#read-the-condition-trace-in-the-logs)。

## 常见问题

| 问题 | 如何找到答案 |
| --- | --- |
| 为什么文档上显示了验证错误？ | 按 **Document** 搜索，将 **Rule Type** 选为 **Validation**，把 **Outcome** 筛选为 **failed**，然后打开该条目。 |
| 为什么某条规则没有适用？ | 将 **Executed** 筛选为 **Not executed**，或将 **Outcome** 筛选为 **skipped**，然后阅读条件跟踪。 |
| 我的转换是否更改了内容？ | 按 **Rule key** 搜索，并比较 **applied** 和 **no_change**。 |
| 选择了哪个布局？ | 将 **Rule Type** 选为 **Layout selection**，并查看哪条规则显示 **matched**。 |

## 相关页面

* [自定义验证规则](custom-validation-rules.md)
* [转换规则](transformation-rules/README.md)
* [规则条件（应用条件）](rule-conditions-applies-when.md)
* [布局选择规则](layout-manager/layout-selection-rules.md)

**哪条规则标记了字段？** · [排查故障](../../../../practice/50-cases.md#set-6) · [高级顾问 · 追踪验证规则](../../../../practice/50-cases.md#chat-3)

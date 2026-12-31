# 转换规则

## 从提取值到下游校验

**示例：补齐采购订单号。** 如果某个供应商的订单号被提取到了发票号码字段，先把规则限定到这个供应商，再按以下步骤配置并测试。

1. 读取发票号码字段（`invoice_id`）中的值。
2. 仅在采购订单号（`purchase_order`）为空时运行。
3. 去除首尾空格，再将字母转成大写。
4. 将结果写入采购订单号，供后续匹配使用。保存后还要核对执行日志和实际匹配结果。

<figure><img src="../../../../../.gitbook/assets/transformation-preview-po-zh-20261231.png" alt="示例输入来自 invoice_id。采购订单号为空，规则去除首尾空白并将 po-4711 转为 PO-4711，写入 purchase_order。" width="323"><figcaption><p>实时预览显示每一步的结果。再用已有订单号测试一次，确认规则会跳过。</p></figcaption></figure>

**再试一次，检查已有的订单号是否会被覆盖。** 保持示例输入 `po-4711` 不变，在“条件值”中为 `purchase_order` 填入 `PO-9820`。如果预览仍显示规则运行，请检查条件是否设为“空”。

<figure><img src="../../../../../.gitbook/assets/transformation-skip-po-zh-20261231.png" alt="采购订单号已有值 PO-9820，预览显示“条件不匹配——规则被跳过”。" width="308"><figcaption><p>订单号已有值时，规则会跳过这一步，保留原来的 PO-9820。</p></figcaption></figure>

变换会更改现有数据；它不会再次执行 OCR。它读取一个输入、检查其条件、运行已配置的步骤，并写回结果。如果条件不满足，则跳过该规则。

**示例：** 一个数据表单元格包含 `STK`。一条适用于该供应商的值映射写入 `PCE`。下游的 PO matching 随后使用规范化后的单位代码。同时还要测试一个已经规范化的值，以及一个该规则不应适用的值。

1. **触发：** 规则在提取之后运行，并且每当文档在提取数据发生更改的情况下被保存时再次运行。选项 **Also run after master data lookup** 会在主数据查找之后、采购订单匹配之前增加一轮执行。
2. **顺序：** 在一次运行中，各作用域按以下顺序处理：**Header field** 和 **Field group** 规则一起（按优先级）→ **Routing** → **Table rows** → **Table column**。在一个作用域内，优先级和规则 key 决定顺序。所有匹配的规则都会依次运行；不存在“第一个匹配者胜出”（请参阅[当多条规则写入同一目标时](#when-several-rules-write-the-same-target)）。
3. **影响：** 数据表规则可以更改或删除行项目。这会改变行数以及采购订单匹配的前提条件。替换已经匹配的行可能会移除现有分配。
4. **控制：** 比较输入、预览和已保存的结果。启用执行日志后，条件跟踪会显示规则为何被应用或被跳过。

**检查重复执行：** 规则不应在每次保存时都更改其已经准备好的值。请使用合适的幂等步骤、未更改的源或预期的一次性执行。详细内容和示例见下文；[PO matching 规则](../more-settings/purchase-order/purchase-order-matching-rules.md) 说明了下游映射。

**中文演示：转换规则**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4" %}

[在视频库中观看中文字幕版](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/85d880b4f9021547/index.html?v=transformation-rules) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.vtt) · [打开视频文件](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4)

* [0:00　选择目标字段并设置条件](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4#t=0.0)
* [0:41　检查来源、实时预览和反例](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4#t=41.583)
* [1:06　统一物料编号并合并明细](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4#t=66.375)
* [1:37　运行时机、日志和复查](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/transformation-rules/63fbd1fcf343/zh.mp4#t=97.708)

## 实际示例

[修正 PO 编号中的 OCR 错误](correct-po-number-ocr-error.md)：将受影响的 `060` 前缀改为 `06O`，保留其余字符，并检查未受影响的值。

## 概览

**Scope：** 一条规则适用于以下之一：

* 一个 **header field**（发票编号、币种、供应商税号……），
* 一个 **field group**：布局中可重复分组内的一个字段，每份分组副本处理一次，
* 数据表中每一行里的一个 **column**（单位、物料编号、价格基准……），
* 数据表的 **rows**（清空它们、添加一行），
* **文档的一个属性** —— 目前是它所属的子组织（**Routing**）。

每条规则都会**读取**一个值，将其送入由步骤组成的简短**管道**，并把结果**写回**。规则在采购订单匹配之前运行；具体的各轮执行请参阅[规则何时运行](#when-rules-run)。如果某条规则必须相对于校验或脚本按固定顺序运行，请先检查执行日志。

转换规则取代了组织过去为“总是裁剪这个字段”“映射这个供应商的单位代码”“添加我们 ERP 期望的前缀”或“把这个供应商的多行合并为一行合计”而编写的大多数小脚本 —— 用表单、实时预览，且无需代码。

### 它们解决的问题

| 需求 | 规则 |
| --- | --- |
| 某供应商打印的发票编号缺少我们 ERP 期望的 `INV-` 前缀 | Header field _Invoice Number_，仅对该供应商：Trim → UPPERCASE → Affix：添加前缀 `INV-` |
| 供应商发送德文单位代码（`STK`、`Std`），而 ERP 期望 UN/ECE 代码（`PCE`、`HUR`） | Table column _UNIT_：Map values `STK → PCE`, `KG → KGM`, `Std → HUR` |
| 物料编号带有诸如 `Art.-Nr. 4711` 的前缀 | Table column _ITEM\_NUMBER_：Affix：去除前缀 `Art.-Nr.` |
| 税号包含空格和句点 | Header field _Supplier Tax ID_：Sanitise，仅保留字母数字 |
| 某供应商按总额而非按行进行匹配 | Table rows：Clear all rows → Add a row，带净额 |
| 某些供应商的所有文档都属于某个子组织 | Routing：当 _Supplier ID is one of …_ 时设置子组织 |
| 日期必须以固定格式写入自由文本字段 | Header field：Reformat date `%d.%m.%Y` |
| PO 编号位于错误的字段中（例如在 _Invoice Number_ 中） | Header field _Purchase Order_：从 _Invoice Number_ 读取，仅在 _Purchase Order is empty_ 时 |
| PO 编号带有采购订单所没有的前导零或前缀 | Header field _Purchase Order_：在左侧 Trim `0`，或 Affix：去除前缀 |
| 物料编号与采购订单行在大小写、空格或前缀上不同 | Table column _ITEM\_NUMBER_：Affix：去除前缀 → Sanitise → UPPERCASE |

## 启用转换规则

转换规则由**组织管理员**按**文档类型**启用。该开关**默认关闭**：只要某个文档类型的开关处于关闭状态，即使存在规则，其规则也不会运行。

1. 转到 **Settings → Document Processing → Document Types**。
2. 点击文档类型卡片上的 **settings**（齿轮）图标。
3. 打开 **Transformation Rules** 并打开开关（在您打开之前它是关闭的）。点击 **Manage transformation rules** 打开列表。

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-zh.png" alt="文档类型附加设置中的规则开关，包括 Transformation Rules"><figcaption><p>文档类型的附加设置中的 Transformation Rules 开关</p></figcaption></figure>

该文档类型的卡片现在会显示一个 **Transformation Rules** 链接，以及用于执行日志的 **Logs** 链接。

## 规则列表

该列表显示文档类型的所有规则，先按**优先级**、再按名称排序。这**不是**规则的运行顺序：处理文档时，先按作用域（请参阅[规则何时运行](#when-rules-run)）；优先级只决定一个作用域内部的顺序。

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-zh.png" alt="转换规则列表：带排名编号、作用域筛选、导出和导入按钮，以及已打开的规则行菜单"><figcaption><p>规则列表：排名、作用域标签和顶部的筛选器，工具栏中的导出和导入，以及规则的行菜单。</p></figcaption></figure>

### 规则卡片显示的内容

* 左侧的**排名编号和拖动手柄**（请参阅[更改顺序](#change-the-order)）。
* 规则**名称**以及说明其作用的一句话摘要。
* **标签**：作用域（**Header**、**Table rows**、**Table column**、**Field group**、**Routing**）、步骤数、**once per doc**（Run only once per document）、**after lookup**（Also run after master data lookup）、规则的来源（见下文）、**created via assistant/MCP**（该规则由设置助手或通过 MCP 接口创建，而不是在构建器中创建），以及在记录日志时显示的 **Log execution**。
* 谁在何时更改了该规则。
* 一个 **Active** 开关。关闭规则会保留它，但使其不再运行。打开或关闭 **System default** 规则会为您创建它的专属副本。
* 一个 **⋮** 菜单，包含 **Customize**（系统默认规则）、**Duplicate**、**Reset to default**（已自定义的系统规则）和 **Delete**。

列表上方可以搜索、按作用域（**All**、**Header**、**Table**、**Column**、**Group**、**Routing**）以及 **Active / Inactive** 进行筛选，并使用 **Export**、**Import** 和 **New rule**。

与校验规则一样，规则来自三个来源，以三种颜色和图例显示：随 DocBits 提供的 **System default** 规则（使用 **Customize** 获取可编辑的副本）、**Customized** 系统规则（**Reset to default** 恢复原始版本），以及您创建的 **Custom** 规则。

### 更改顺序 <a id="change-the-order"></a>

通过手柄将规则卡片拖到新位置。DocBits 会将新顺序保存为规则的**优先级**（0、1、2……）；编号较小的规则在其作用域内更早运行。只保存位置发生变化的规则。仅当没有启用搜索或筛选时才能拖动。如果您移动 **System default** 规则，DocBits 会先为您创建它的专属副本。

当两条规则写入同一目标时，请有意识地使用该顺序（见下文）。

### 导出和导入规则

**Export** 会打开一个选择器，您在其中选择要导出的规则；DocBits 会将它们下载为一个 JSON 文件（`transformation_rules_<文档类型>_<日期>.json`）。**Import** 通过拖放或文件选择接收这样的文件。如果已存在具有相同 key 的规则，您可以选择如何处理冲突：

* **Skip**：保留现有规则，忽略导入的规则。
* **Rename**：以新的 key 导入该规则，与现有规则并存。

导入完成后，结果列表会显示每条规则是 **created**、**revived**、**renamed**、**skipped** 还是 **failed**。可使用导出和导入在不同文档类型或环境之间迁移规则。在依赖导入的规则之前，请先在实时预览中检查它们。

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-zh.png" alt="转换规则列表的导出选择器，用于选择要导出的规则"><figcaption><p>导出选择器：选择要写入 JSON 文件的规则。</p></figcaption></figure>

## 创建规则

点击 **New rule**。构建器左侧有三个步骤，右侧是 **Live preview**。在顶部，它会在您构建过程中用一句话概括该规则。

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-zh.png" alt="规则构建器的作用域卡片：标题字段、表格行、表格列、野外小组和路由"><figcaption><p>规则构建器的五张作用域卡片：标题字段、表格行、表格列、野外小组和路由。</p></figcaption></figure>

### 第 1 步 —— 更改什么以及在哪里

**这条规则更改什么？** —— 作用域：

| 作用域 | 更改内容 | 目标 | 运行频率 |
| --- | --- | --- | --- |
| **Header field** | 每个文档一个值 | 一个 header field，例如 _Invoice Number_ | 每个文档一次 |
| **Table rows** | 整条行项目行 —— 清空它们或添加行 | 一个数据表，例如 `INVOICE_TABLE` | 每个文档一次 |
| **Table column** | 每个行项目行中的一个值 | 一个数据表和一个 column，例如 `INVOICE_TABLE` / `UNIT` | 每行一次 |
| **Field group** | 布局中可重复分组（子分组）内的一个字段 | 一个 field group 以及其中的字段；来源可以是同一分组的另一个字段 | 每份分组副本一次 |
| **Routing** | 文档的一个属性 —— 目前是子组织 | _sub-organisation_ | 每个文档一次 |

选择 **Field group** 时，还需要在 **Field group** 下选取该分组；如果文档类型的任何布局都没有可重复分组，该选择器为空。然后输入 **Rule Name**（**Rule key** 由此生成），选择 **Target field** / **Table name** / **Target column**，并可选填 **Description**。**Log execution** 会为每次应用写入一条日志条目 —— 在调整规则时很有用。

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-zh.png" alt="选择了野外小组作用域的转换规则第 1 步，带有字段组选择器"><figcaption><p>选择“野外小组”作用域的第 1 步：先选择分组，再选择其中的目标字段。</p></figcaption></figure>

### 第 2 步 —— 何时运行

* **Always** —— 该规则对该类型的每个文档运行。
* **Only when…** —— 仅当某个条件为真时规则才运行，例如 _Supplier ID is HP0000278_。对于 **Table column** 规则，条件可以使用当前行的各列，并逐行检查。所有字段、运算符和示例见[规则条件（Applies when）](../rule-conditions-applies-when.md)。条件也可以查看文档本身的文本（**Document text** 字段，如 _Document Content_ 和 _First Page Content_，标记为 **Slower**）—— 见[文档文本](../rule-conditions-applies-when.md#document-text-doc)。

两个选项控制规则的适用频率：

| 选项 | 效果 |
| --- | --- |
| **Run only once per document** | 通常规则在每次保存时都会再次运行。启用此选项后，规则对某个文档**至多适用一次**，之后即完成。条件不匹配的那一轮不计入，因此规则仍可能在之后的某次保存中适用。对于每次保存都会再次更改值的步骤（见[幂等性](./#jin-yun-xing-yi-ci-yu-mi-deng-xing)），以及不应再次重建行的数据表规则，需要此选项。 |
| **Also run after master data lookup** | 在 lookup 数据（例如供应商主数据）填充之后、采购订单匹配之前，于额外的一轮中运行该规则。当规则需要某个由 lookup 提供的值时使用它。规则仍会在通常的各阶段运行。启用此选项的一次性规则会在提取后的那一轮中被暂缓；如果 lookup 被跳过，后续的某一轮仍可能应用它。 |

### 第 3 步 —— 管道

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>英文编辑器中转换规则的各个处理步骤。</p></figcaption></figure>

* **Read from** —— **该字段（或列）本身**，或**另一个字段**。从另一个字段读取可让您从一个字段填充另一个字段，例如从自由文本字段复制采购订单编号。
* **Steps** —— 值会**从上到下**经过各个步骤；一个步骤的输出是下一个步骤的输入。使用 **+ Add a step** 添加步骤，用箭头重新排序，用 **✕** 删除。每个步骤都会在右侧显示示例的中间值。
* **Write to** —— 第 1 步中的目标。DocBits 会写入存储值，并随后自动刷新显示值。

### 各步骤

在下面的示例中，`·` 表示一个空格，以便前导、尾随和重复的空格保持可见。请在 DocBits 中输入真实空格，而不是 `·` 符号。

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-zh.png" alt="规则构建器的步骤菜单，按用途分组列出全部步骤"><figcaption><p>按用途分组的全部步骤</p></figcaption></figure>

| 步骤 | 设置 | 示例输入 → 输出 |
| --- | --- | --- |
| **Change case** | UPPERCASE、lowercase、Title Case、Capitalise first | `inv-4711` → `INV-4711` |
| **Trim** | 侧（两侧、左侧、右侧）；字符（空白 = 空格字符） | `··4711·` → `4711`；使用字符 `0` 且侧为左侧：`004711` → `4711` |
| **Pad** | 长度、填充字符、侧 | 长度 10、`0`、左侧：`4711` → `0000004711` |
| **Truncate** | 最大长度 | 10：`ABCDEFGHIJKL` → `ABCDEFGHIJ` |
| **Affix** | 添加前缀、添加后缀、去除前缀、去除后缀；文本 | 添加前缀 `INV-`：`4711` → `INV-4711`；去除前缀 `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise** | 仅保留（字母数字、字母、数字、字母数字 + 空格）或去除指定字符 | 仅保留字母数字：`DE 123.456.789` → `DE123456789` |
| **Take a slice** | 起始、长度或结束 | 起始 0、长度 4：`2026-09-29` → `2026` |
| **Extract** | 模式、捕获组 | 模式 `PO[- ]?(\d+)`、组 1：`Order PO-45001234` → `45001234` |
| **Find & replace** | 模式、替换为、次数（0 = 全部） | 模式 `\s+`、替换为一个空格：`ACME····GmbH` → `ACME·GmbH` |
| **Map values** | 映射（从 → 到）、无匹配时的值（空白 = 保留输入）、忽略大小写 | `STK → PCE`：`stk` → `PCE` |
| **Reformat date** | 输出模式（`%d.%m.%Y`、`%m/%d/%Y`、`%Y-%m-%d`、`%d %b %Y`） | `%d.%m.%Y`：`2026-09-29` → `29.09.2026` |
| **Format number** | 区域（de\_DE、en\_US、en\_GB、fr\_FR）、最小和最大小数位 | de\_DE、2 位小数：`1234.5` → `1234,50` |
| **Fix value** | 值 | 始终写入该值，无论该字段原来包含什么 |
| **Clear** | – | 清空该字段 |

**Capitalise first** 将 `hELLO wORLD` 变为 `Hello world`；**Title Case** 将其变为 `Hello World`。两种模式都会将其余字母转为小写。

**Table rows** 规则使用两个不同的步骤，它们作用于行而不是值：

| 步骤 | 效果 |
| --- | --- |
| **Clear all rows** | 删除所有已提取的行。由后续步骤添加的行会保留。 |
| **Add a row** | 在**最后一行之后**或**第一行之前**添加一行。对每一列选择 **Value**（固定值）或 **Field**（某个 header field 的值）。您略过的列会保持为空。 |

{% hint style="info" %}
**Reformat date** 期望日期为 DocBits 内部存储的格式（`YYYY-MM-DD`）。请将其应用于字段本身，而不要应用于已经包含格式化日期的文本。
{% endhint %}

### 实时预览

实时预览会在您构建规则时对示例运行该规则：

* **Sample input** —— 输入一个如同来自文档的值。对于数据表规则，请输入已提取的行数（**Sample table**）以及新行所读取字段的值（**Row source values**）。
* **Condition values** —— 对于带条件的规则，请输入条件字段的值。预览会显示 **Conditions match — rule runs** 或 **Conditions do not match — rule is skipped**。
* 在下方，您会看到**每一步**之后的值，以及将要写入的最终结果（“invoice\_id → INV-230620-03A”，或“unchanged”）。

**示例值中的空格：** 下面的 `·` 表示一个普通空格。这些标记让输入可读；请在 **Sample input** 中输入实际空格。

| 步骤 | 示例输入（空格显示为 `·`） | 结果 |
| --- | --- | --- |
| Trim，两侧 | `··4711·` | `4711` |
| Find & replace：`\s+` 替换为一个空格 | `ACME····GmbH` | `ACME·GmbH` |

Trim 会去除两端的空格字符；它不会合并单词之间的空格。对于 Find & replace，请在 **Replace with** 中输入一个实际空格。

使用预览时不会保存任何内容。点击 **Save** 即可保存该规则。

## 示例

### 清理供应商的发票编号

Header field **Invoice Number** · 仅在 _Supplier ID is HP0000278_ 时 · Trim → Change case UPPERCASE → Affix 添加前缀 `INV-`。示例 `··230620-03a·` → `INV-230620-03A`（`·` = 一个空格）。见上文的管道截图。

### 映射单位代码

Table column **INVOICE\_TABLE / UNIT** · 始终 · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`，**Ignore case when matching** 开启，无匹配值留空（保留输入）。

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>转换编辑器中针对数据表列的值映射。</p></figcaption></figure>

### 为按总额匹配的供应商生成一行合计

Table rows **INVOICE\_TABLE** · 仅在 _Supplier ID is HP0000278_ 时 · Clear all rows → Add a row，`POSITION` = 值 `001`，`QUANTITY` = 值 `1`，`NET_AMOUNT` = 字段 _Total Net Amount_。

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>用于添加数据表行的未保存转换步骤。</p></figcaption></figure>

顺序很重要：**Clear all rows** 必须**先于** **Add a row** 运行。如果不是，构建器会向您发出警告（“Clear all rows runs after Add a row …”），并且如果某个 **Add a row** 步骤前面没有 **Clear all rows**，它也会发出警告，因为那样规则会在每次保存时再追加一份该行。请将此规则与一条对单行文档有效的按总额匹配的采购订单匹配规则配合使用。

### 从发票编号字段填充采购订单

Header field **Purchase Order** · 仅在 _Purchase Order is empty_ 时 · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE。

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>规则及其实时预览：<code>po-4711</code> 在 <code>purchase_order</code> 中变为 <code>PO-4711</code>。带有示例值的示例规则。</p></figcaption></figure>

有些供应商把订单号印在提取功能期望发票编号的位置。此时 **Invoice Number** 中存放的是 PO 编号，而 **Purchase Order** 为空，采购订单匹配器找不到可匹配的内容。该规则在匹配开始之前复制该值。一个正好存在此问题的文档在使用该规则保存后，可以从 _not matched_ 变为 _fully matched_。该规则仅在 **Purchase Order** 为空时运行，因此它绝不会覆盖已正确提取的编号。

### 让物料编号可与采购订单匹配

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · 始终 · Affix：去除前缀 `Art.-Nr.` → Sanitise：仅保留字母数字 → Change case UPPERCASE。

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>实时预览显示每一步：<code>Art.-Nr. ab-12/3</code> 变为 <code>AB123</code></p></figcaption></figure>

如果发票写的是 `Art.-Nr. ab-12/3`，而采购订单中是 `AB123`，则这些行不匹配。该规则将发票值转换为采购订单的形式。请检查您的采购订单所使用的形式，并相应调整步骤。

### 更多示例

| 目标 | 作用域 | 条件 | 步骤 |
| --- | --- | --- | --- |
| 从税号中去除空格和句点 | Header _Supplier Tax ID_ | 始终 | Sanitise：仅保留字母数字 |
| 去除商品前缀 | Column _ITEM\_NUMBER_ | 始终 | Affix：去除前缀 `Art.-Nr.` |
| 10 位供应商编号 | Header _Supplier ID_ | 始终 | Trim → Pad 长度 10，用 `0` 填充，左侧 |
| 从参考文本中取出 PO 编号 | Header _Purchase Order_，从另一个字段读取 | 仅在 _Purchase Order is empty_ 时 | Extract `PO[- ]?(\d+)`，组 1 |
| 为某供应商始终使用一种币种 | Header _Currency_ | 仅在 _Supplier ID is 10040_ 时 | Fix value `CHF` |
| 移除错误提取的值 | Header _Discount Term_ | 仅在 _Supplier ID is 20723_ 时 | Clear |
| 每单位的价格基准 | Column _UNIT\_PRICE\_PER_ | 仅在 _row.UNIT\_PRICE\_PER is empty_ 时 | Fix value `1` |
| 将供应商路由到某个子组织 | Routing | _Supplier ID is one of_ `10040, 10041` | 分配固定的子组织 |
| 去除 PO 编号中的前导零 | Header _Purchase Order_ | 始终 | Trim 字符 `0`，侧为左侧 |
| 仅保留 PO 编号中的数字 | Header _Purchase Order_ | 始终 | Sanitise：仅保留数字（`PO-45001234` → `45001234`） |
| 截断过长的 PO 参考 | Header _Purchase Order_ | 仅在 _Supplier ID is 20723_ 时 | Truncate 为 10 个字符 |
| 为 PO 编号添加您的 ERP 期望的前缀 | Header _Purchase Order_ | 仅在 _Supplier ID is 10040_ 时 | Affix：添加前缀 `4500` |
| 按您的 ERP 的读取方式写入金额 | Header _Total Amount_ | 始终 | Format number，区域 `de_DE`，2 位小数 |
| 去除物料编号内部的空格 | Column _ITEM\_NUMBER_ | 始终 | Sanitise：去除字符（空格） |
| 对物料编号使用大写 | Column _ITEM\_NUMBER_ | 始终 | Change case UPPERCASE |
| 将某个工厂的 PO 发送到某个子组织 | Routing | _Purchase Order starts with_ `4500` | 分配固定的子组织 |

## 路由规则（子组织）

**Routing** 规则不会更改字段。当它的条件匹配时，它会在文档上标记一个属性 —— 目前是**子组织**。选择 **Assign a fixed sub-organisation** 并从列表中选取，或使用 **Map from a field** 将已提取字段的值映射到子组织。该文档随即属于该子组织，并带有其用户、权限和设置。不是有效子组织的值绝不会被写入。

## 规则何时运行 <a id="when-rules-run"></a>

* **在处理过程中**，即提取之后，对于已开启 **Also run after master data lookup** 的规则，还会在主数据查找之后有一轮额外的执行。启用该选项的一次性规则会在提取后的那一轮中被暂缓；如果 lookup 被跳过，后续的某一轮仍可能应用它。脚本的相对顺序取决于其触发器。
* 在提取数据发生更改的文档的**每次保存**时。未启用 **Run only once per document** 的规则每次都会再次应用。
* 在一轮之内，规则按以下顺序运行：**Header** 和 **Field group** 规则一起（按优先级）→ **Routing** → **Table rows** → **Table column**。因此，column 规则也会应用于数据表规则刚刚添加的行。在同一作用域内，规则先按优先级、再按规则 key 运行。因此，设置页面上列表的顺序（跨所有作用域的优先级）并不是跨作用域的运行顺序。

### 当多条规则写入同一目标时 <a id="when-several-rules-write-the-same-target"></a>

DocBits 不会在第一条匹配的规则处停止。**每一条条件匹配的规则都会运行**，依次写入各自的目标。如果两条规则写入同一个字段，后运行的规则会覆盖先运行的规则的结果。请优先为每个目标只设一条规则，或者通过优先级（拖放）设置，使应当胜出的规则最后运行。

### 错误

* 如果无法评估某条规则的条件，该规则视为**不匹配**并被跳过；错误会写入日志。
* 如果 **Extract** 或 **Find & replace** 步骤中的正则表达式耗时过长，DocBits 会终止它，并使该值**保持不变**。

### 仅运行一次与幂等性

大多数步骤在其自身的输出上运行时结果相同 —— 裁剪一个已裁剪的值、再次映射 `PCE`、添加一个已存在的前缀。这些规则可以安全地在每次保存时运行。

当前编辑器将 **Take a slice**、**Extract** 和 **Find & replace** 视为位置相关的步骤，并要求 **Read from another field**，因此它们的输入与目标保持分离。**Run only once per document** 不会消除此限制。如果需求是有条件地替换前缀，请使用 [PO 前缀示例中的两个 Affix 步骤](correct-po-number-ocr-error.md)。

## 转换规则与采购订单匹配

规则在采购订单匹配**之前**运行，因此它们可以准备出匹配器所读取的确切内容：

| 匹配器读取 | 规则可以 | 示例 |
| --- | --- | --- |
| header 中的采购订单编号 | 从另一个字段复制它、从文本中提取它、去除前缀和前导零 | [从发票编号字段填充采购订单](./#cong-fa-piao-bian-hao-zi-duan-tian-chong-cai-gou-ding-dan) |
| 各行的物料编号 | 去除前缀、移除特殊字符、统一大小写 | [使物料编号可比](./#rang-wu-liao-bian-hao-ke-yu-cai-gou-ding-dan-pi-pei) |
| 单位代码 | 将供应商的代码映射为您的代码 | [映射单位代码](./#ying-she-dan-wei-dai-ma) |
| 行数 | 将各行合并为一行合计 | [一行合计](./#wei-an-zongepi-pei-de-gong-ying-shang-sheng-cheng-yi-hang-he-ji) |

数据表规则和 column 规则会改变 PO 匹配器看到的内容：

* 一条**重建**行的数据表规则（例如清空所有行并添加一行合计）只要**再次产生相同的行**，就会保留现有的采购订单匹配 —— 值按含义比较，因此 `1.0` 和 `1.00` 是同一行。这些行保持其标识，匹配在每次保存后都得以保留。
* 如果规则**替换或删除已匹配的行**，则该匹配无法保留。此时文档会记录是哪条规则丢弃了它，Purchase Order Matching 界面会将其显示为原因（"_The PO match could not be saved: the transformation rule "…" rebuilt the table_"），管理员会获得指向该规则的链接。文档的**匹配历史**会在第一个匹配阶段之前显示一个 _Transformation rules_ 步骤，其中列出已运行的规则。
* 规则之后的行数正是匹配规则的[激活条件](../more-settings/purchase-order/purchase-order-matching-rules.md#activation-conditions)所统计的内容。将发票合并为**一行**的规则，只有在配合一条对单行文档有效的按总额匹配规则时才有意义（`[[count(table_lines)]] >= 1`）。

## 日志

启用 **Log execution** 后，规则的每次应用都会写入 **Document Types → (document type) → Logs**，并带有结果（已应用、无更改、已跳过）、文档，以及（对于被跳过的规则）说明原因的条件跟踪。请参阅[规则执行日志](../rule-execution-logs.md)和[读取条件跟踪](../rule-conditions-applies-when.md#read-the-condition-trace-in-the-logs)。

## 最佳实践

* **每条规则只做一件事。** “清理发票编号”和“映射单位代码”是两条规则，而不是一条。
* **使用实时预览进行构建**，使用从文档复制的真实值，包括特殊值（空格、小写、前缀）。
* **用条件限制供应商特定的规则**，而不是让它们对所有内容运行。
* **优先使用幂等步骤。** 仅在需要时使用 run once。
* 添加数据表规则后**关注采购订单匹配**；检查几个文档的匹配历史。
* 规则正常工作后**关闭 Log execution**。

## 故障排除

| 症状 | 需要检查什么 |
| --- | --- |
| 规则没有更改任何内容 | 它是否已启用，该功能是否已为该文档类型启用？该文档的条件是否为真（精确值，包括空格和大小写）？**run once** 规则是否已应用于该文档？检查日志跟踪。 |
| 值在每次保存时都会再次更改 | 检查各步骤及其条件。位置相关的步骤在当前编辑器中需要一个单独的源字段；Run only once 不会消除该限制。 |
| 数据表在每次保存时都会多出一行 | 一个 **Add a row** 步骤前面没有 **Clear all rows**。请先添加清空步骤，或启用 run once。 |
| 保存后采购订单匹配丢失 | 某条数据表规则替换了已匹配的行。文档上的原因会指明该规则；让规则重现相同的行，或将其设置为仅运行一次。 |
| 转换之后匹配规则从不运行 | 规则更改了行数；调整匹配规则的激活条件。 |
| 规则需要供应商主数据中的值，但该值仍为空 | 启用 **Also run after master data lookup**。 |
| 某个字段的值与规则应写入的不同 | 可能是另一条规则稍后写入了同一目标。检查列表中的顺序（排名编号）和按作用域的运行顺序；后运行的规则胜出。 |
| 日期未被重新格式化 | Reformat date 期望输入为 `YYYY-MM-DD`。 |

## 相关

* [规则条件（Applies when）](../rule-conditions-applies-when.md) —— 深入探讨条件
* [自定义校验规则](../custom-validation-rules.md) —— 检查转换后的值
* [布局选择规则](../layout-manager/layout-selection-rules.md) —— 选择文档使用的布局
* [采购订单匹配规则](../more-settings/purchase-order/purchase-order-matching-rules.md)

## 详细的实操培训

[转换规则：实操示例](complete-practical-guide.md) 汇集了每个步骤经过测试的输入和结果、反例、预览的限制，以及九个简短的视频教程。

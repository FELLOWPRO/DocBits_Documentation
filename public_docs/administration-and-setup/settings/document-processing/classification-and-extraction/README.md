# 分类与提取

## 概述

**分类与提取**控制 DocBits 如何识别收到的文档属于哪种类型（分类），以及如何从中读取值和表格（提取）。管理员使用它为整个组织调整拆分、表格提取、金额比较和自动分配文档类型。更改会影响之后处理的文档。

在这些设置中，您可以：

* 控制上传的文档如何被**拆分**，以及处理多少页
* 为金额比较配置**金额格式**
* 设置**表格提取**，包括每个供应商使用的 AI 模型
* 切换是否处理不受支持的 **ZUGFeRD** 文件
* 定义可自动分配文档类型的**分类规则**
* 查看 **人工智能模型** 及其训练过的标签

该页面包含 **一般的** 和 **分类规则**，当您的组织启用了模型与标签模块时还包含 **人工智能模型**。**人工智能模型** 中的自定义分类模型和标签与 **一般的 → 提取** 下的提取层级选择器相互独立。

| 选项卡 | 内容 |
|---|---|
| 一般的 | 文档拆分、文档处理、金额格式、表格提取、电子文档 |
| 分类规则 | 按来源名称对文档分类的正则规则 |
| 人工智能模型 | 带标签、文档类型和优先级的自定义训练模型 |

## 访问分类与提取设置

前往**设置** → **文档处理** → **分类与提取**。

## 哪个设置作用于哪个处理步骤？

<figure><img src="../../../../.gitbook/assets/process-extraction-zh-20261028.png" alt="从文件到识别数据的流程：输入、文档类型、提取的值和结果"><figcaption><p>各处理步骤中的分类与提取。该图是示意性的；您组织的活动设置决定实际行为。</p></figcaption></figure>

分类回答的是 **“这是什么类型的文档？”** 这个问题。提取回答的是 **“文档中有哪些数据？”**。本页上的设置影响处理过程中的不同环节，不应把它们理解为一个统一的 AI 开关。

1. **准备输入** 对于 PDF，可以使用已有的文本或 OCR；受支持的电子文档可以提供结构化值。已启用的拆分可以根据配置的条形码或二维码条件，把收到的文档分开。
2. **确定文档类型：** 分类规则和模型把文档归入某个类型，并在必要时归入某个子类型。这一归类要与后续的字段和表格提取区分开来。
3. **提取数据** 表格可能根据配置和适用的已保存规则走不同路径。标题字段有自己的来源标示。因此，仅凭所选的 AI 模型并不能解释每一行或每一个字段值。
4. **核对结果** 在验证界面中，检查包含这些行的表格选项卡是哪一个，以及某个标题字段的来源标示是什么。如果缺少某个处理步骤，请在更改设置之前阅读文档日志。

### 区分规则路径与 AI 路径

合适的已保存表格规则可以决定相应模板或供应商的表格提取。在没有合适规则的情况下，如果已启用 AI 表格提取，就可以走 AI 路径。个别列可以有自己的 AI 选项。某个标题字段由 AI 填写，并不意味着表格也是由 AI 提取的；标题字段和表格是分别决定的。

[使用了哪条提取路径？](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) 这份诊断指南解释了选项卡、来源标识和协议。页面 [AI 模型](ai-model.md) 说明了组织标准以及与模板相关的覆盖设置。

<figure><img src="../../../../.gitbook/assets/classify-overview-zh-1231.png" alt="“一般的”选项卡下的文档拆分和文档处理设置。"><figcaption><p>在这里指定如何拆分上传的文件，以及每份文档要处理多少页。</p></figcaption></figure>


## 常规设置 <a href="#general" id="general"></a>

{% hint style="warning" %}
此处的设置适用于整个组织以及之后处理的文档。更改设置后，请重新启动文档以重新提取。
{% endhint %}

**一般的**（常规设置）选项卡把设置分为可折叠的区块。大多数控件在值发生变化时即保存。更改后的非空 **条形码图案** 使用验证功能。验证通过后，点击 **保存**，而表格提取版本变更需要确认。编辑控件前，请先了解组织情况与预期行为。

### 文档拆分 <a href="#document-splitting" id="document-splitting"></a>

**分裂**（即拆分文件）决定当上传文档的某一页出现条形码时，是否将其拆分为多个文档。下拉列表提供：

* **不拆分上传的文档** – 默认值；文档作为一个文件处理。
* **按条形码/二维码拆分** – 在每个检测到的条形码处拆分文档。

<figure><img src="../../../../.gitbook/assets/classify-split-zh-1231.png" alt="按条形码或二维码拆分文件，已选择 CODE-128 和 QR-CODE。"><figcaption><p>选择要识别的条形码类型。若只想在特定值处拆分，请在“条形码图案”中填写正则表达式。图中已遮盖该字段的内容。</p></figcaption></figure>

选择 **按条形码/二维码拆分** 时，会再出现两个字段：

* **条形码类型** – 要检测的一种或多种条形码类型，例如 *CODE-128* 或 *QR-CODE*。
* **条形码图案** – 条形码值在触发拆分前必须匹配的正则表达式。留空则对所选类型的任意条形码拆分。该模式在存储前会经过验证；无效的表达式会立即报告。

拆分成功后，父文档会被删除，各页作为独立文档继续处理，并共享同一个批次。

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="等距示意图：托盘中有八张纸，扫描仪正在读取第 6 张纸上的条形码。分隔片立在第 3 张和第 6 张纸前，将纸张分成三份文档，一根橡皮筋套住整个托盘。"><figcaption><p>以模式 <code>^INV\d{6}$</code> 为例：第 3 张和第 6 张纸上的条形码匹配，各自开始一份新文档；第 4 张纸上的条形码不匹配，不会拆分；橡皮筋代表拆分后各文档共享的批次。</p></figcaption></figure>

### 文档处理 <a href="#document-processing" id="document-processing"></a>

**待处理的页面** 限制每份文档被 OCR、分类和提取的页数。

<figure><img src="../../../../.gitbook/assets/classify-process-zh-1231.png" alt="待处理页面数设为 10，界面提示仅处理前 10 页。"><figcaption><p>此例中，只有前 10 页会进行 OCR、分类和提取。DocBits 仍会保存、显示和导出整份文档。</p></figcaption></figure>

* 留空或填 **0** 表示处理所有页面。
* 数字 *N* 将 OCR、分类和提取限制在前 *N* 页。完整文档仍会被保存、显示和导出；超出限制的页面以只读方式显示。

### 金额格式 <a href="#amount-formatting" id="amount-formatting"></a>

两个开关控制金额如何与主数据和采购订单进行比较。

<figure><img src="../../../../.gitbook/assets/classify-amount-zh-1231.png" alt="金额格式面板中的四舍五入和完全匹配开关均已关闭。"><figcaption><p>比较金额时，可以允许四舍五入，也可以要求两个金额完全一致。</p></figcaption></figure>

| 允许四舍五入 | 要求完全匹配 | 比较金额时允许的差异 |
| --- | --- | --- |
| 关 | 关 | ±0.05（默认行为） |
| 开 | 关 | ±0.5 |
| 关 | 开 | 无，金额必须完全一致 |

两个开关同时只能有一个处于启用状态；启用其中一个会禁用另一个。仅当您的主数据和采购订单中的金额精确到分且完全相同时，才选择精确匹配。

### 表格提取 <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**提取表格的前提条件**

* 文档类型具有**表格列**（设置 → 文档处理 → 文档类型 → [表格列](../../global-settings/document-types/table-columns/README.md)）。没有列就没有可提取的目标。
* 下文中为整个组织启用了 **表格提取** 或 **AI 表格提取**。
* 文档具有可读文本：已运行 OCR，或对原生数字 PDF 使用 E-Text（[OCR 设置](../ocr-settings.md)）。
* 训练和 AI 模型覆盖设置**按版式**生效，而不是按供应商名称。已训练的表格适用于 DocBits 归入该版式的所有文档。这些文档通常来自同一供应商，但也可能来自版式非常相似的其他供应商。
{% endhint %}

您可以通过启用 **表格提取** 或 **AI 表格提取** 来从文档中提取表格。已训练的表格（无论基于 AI 还是手动训练）始终与识别出的版式绑定。

<figure><img src="../../../../.gitbook/assets/classify-table-zh-1231.png" alt="“提取”面板中的表格提取和 AI 表格提取开关。"><figcaption><p>前一个开关启用基于规则的提取，后一个开关启用 AI 提取。已保存的版式规则优先。</p></figcaption></figure>

**表格提取** 启用基于规则的表格提取。表格在验证界面（*转到表格提取视图*）按版式训练。\
在此了解有关训练的更多信息： [定义表格和列](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md)。

**AI 表格提取** 使用 AI 从任何供应商提取表格，无需训练。如果某个版式的结果不够准确，请使用该版式的文档训练表格；此后已保存的规则对该版式优先于 AI。

**使用表格提取视觉（AI）** 通过四模式下拉列表选择 AI 表格提取的输入。这是模式选择，而不是单独的开关。更改所选模式会立即保存该设置：

* **关闭（仅限文本）** – 仅使用 OCR 文本。
* **仅图片** – 仅读取页面图像。
* **混合（文字和图像）** – 在同一请求中组合文本层和页面图像。
* **自动（根据文档决定）** – DocBits 为每份文档选择仅文本或混合输入。

<figure><img src="../../../../.gitbook/assets/classify-vision-zh-1231.png" alt="视觉输入下拉列表，包含仅文本、仅图片、混合和自动四种模式。"><figcaption><p>选择 AI 读取表格时使用的信息。选择“自动”后，DocBits 会根据每份文档决定是否同时使用文字和图像。</p></figcaption></figure>

**使用结构化提取（人工智能）** 该开关设置组织的结构化输出默认值。请求的列取决于三态 使用 AI 选择；模板覆盖和供应商训练也有影响。请阅读完整的 [表格结构化输出 配置、预览与示例指南](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)。

<figure><img src="../../../../.gitbook/assets/structured-output-settings-zh-20261104.png" alt="提取设置中未开启结构化输出，因此不显示架构预览。"><figcaption><p>提取设置中未开启结构化输出，因此不显示架构预览。</p></figcaption></figure>

**成本要素表提取** 启用后，DocBits 可以在行项目层面从表格中提取成本要素并相应分类。\
详细说明见 [成本要素表提取](table-extraction-for-costing-element.md)。

**自动提取税码**（界面显示为“自动提取税号”） 启用后，只要配置了税码字段，系统就会在验证界面上自动填写 **税码** 字段。\
有关此设置的更多信息见 [自动提取税码](auto-extract-tax-code.md)。

**保存提取规则（仅限管理员）** 只有管理员可以在表格训练中点击 *保存规则*。当用户不断保存破坏某供应商提取的规则时，请启用此项。

**提取隐藏字段** 字段设置中标记为隐藏的字段也会被提取。当某个值需要用于规则或导出，但不应在验证界面上显示时使用此项。

**AI 模型** 设置用于字段和表格提取的组织模型。菜单提供 Full、Fast、Nexus、Nexus Flash、Auto 和 Auto Nexus。请用有代表性的文档检查可用性、质量、运行时间和成本。某个层级并不总是对每份文档都最准确或最快。模板覆盖可以取代组织设置。选择器下方的表格显示：

* 哪些**供应商**使用哪个 AI 模型
* 它们是否使用结构化提取（AI）和 E-Text
* 删除某个条目、从而把该供应商重置为默认值的选项

此设置详见 [AI 模型](ai-model.md)。

#### 为什么每个供应商的表格看起来不同？

表格处理取决于相关供应商或模板上下文中已保存的规则和设置：

* **已保存的规则**（表格训练）：表格位置及其列在该供应商版式上的映射。
* **AI 表格标签与格式规则**：用户为该版式的 AI 表格保存的提示。
* **模板专用的 AI 模型** 在验证界面上做出的选择按组织和当前提取模板保存。它不会自动更改同一供应商的所有模板。没有覆盖时，使用适用的组织设置。

因此，具有已保存规则的供应商 A 会在验证界面的 *提取的表格* 选项卡中显示确定性表格，而没有规则的供应商 B 会得到 *AI 提取的表格*。要让供应商 B 表现得像 A，请训练一次 B 的表格。要重置某个供应商，请在验证界面上删除其规则，或在 AI 模型 表中重置其训练数据。前提是 DocBits 将 A 和 B 归入不同的版式：如果两者共用一个版式，也会共用已保存的规则，删除规则会同时影响两者。

<a id="preference-keys"></a>

#### 偏好键

本节的每个开关都会作为组织偏好保存。当您通过 API（`/preferences/set_preference`）、脚本或 DocBits MCP（`get_preference` / `set_preference`）设置该值时，请使用对应的键。

| 设置（UI 标签） | 偏好键 | 值 | 默认值 | 作用范围 |
|---|---|---|---|---|
| 分裂 | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | 组织 |
| 条形码类型 | `SPLIT_DOCUMENT_BARCODE_TYPE` | 条形码类型名称的列表 | 空 | 组织 |
| 条形码图案 | `SPLIT_DOCUMENT_BARCODE_PATTERN` | 正则字符串 | 空 | 组织 |
| 待处理的页面 | `RESTRICT_TO_PAGES` | 数字；空或 `0` = 所有页面 | `150`（见备注） | 组织 |
| 允许在金额比较时进行四舍五入 | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | 组织 |
| 要求金额比较完全匹配 | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | 组织 |
| 表格提取 | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | 组织 |
| AI 表格提取 | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | 组织 |
| 使用表格提取视觉（AI） | `TABLE_EXTRACTION_VISION_MODE` | `off`、`vision`、`hybrid`、`auto`；未设置时由旧版偏好决定模式 | 空，解析为 `off`（见备注） | 组织 |
| 使用表格提取视觉（AI） – 旧版开关 | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`；实际含义为 `vision` | `false` | 组织 |
| 使用结构化提取（人工智能） | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | 环境默认值（见说明） | 组织；可按版式覆盖 |
| 成本要素表提取 | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | 组织 |
| 自动提取税码 | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | 组织 |
| 保存提取规则（仅限管理员） | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | 组织 |
| 提取隐藏字段 | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | 组织 |
| AI 模型 | `AI_MODEL` | 层级名称：Full、Fast、Nexus、Nexus Flash、Auto、Auto Nexus（通过 AI 模型 选择器设置；存储的技术值由 DocBits 管理） | 环境默认值（见说明） | 组织；可按版式覆盖 |
| 表格提取版本（确认对话框） | `TBL_EXT_VERSION` | 版本字符串 | – | 组织 |
| OCR 设置 → 有可用的 AI 表格数据时优先使用 | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | 组织 |
| OCR 设置 → 有电子文本时优先使用 | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | 组织；可按版式覆盖 |

备注：

* 布尔偏好以字符串 `true` / `false` 保存。未设置的键使用该设置的默认值；未设置时，界面上 **提取隐藏字段** 显示为开启。不要假定每个缺失的键都表示 false。对于其中大多数键，DocBits 会将 `1` 或 `0` 转换为 `true` / `false`。但并非所有键都如此：例如 `USE_STRUCTURED_EXTRACTION`、`EXTRACT_HIDDEN_FIELDS` 和 `CHARGES_TABLE_EXTRACTION` 会按发送的内容原样保存。请始终发送 `true` 或 `false`。
* `RESTRICT_TO_PAGES`：只要您的组织尚未保存自己的值，就会使用默认值 `150` 页。已保存的空值或 `0` 表示所有页面。
* `AI_MODEL` 和 `USE_STRUCTURED_EXTRACTION` 没有固定的默认值：在您的组织保存自己的值之前，适用您所在 DocBits 环境的默认值。设置页面会显示当前生效的值。对于没有已保存表格规则的新版式，DocBits 可以自动启用结构化提取，并为该版式保存此设置，参见[表格的 结构化输出](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)。
* `TABLE_EXTRACTION_VISION_MODE` 未设置时，由旧版 `TABLE_EXTRACTION_USE_VISION` 开关决定：`true` 解析为 `vision`，其他情况解析为 `off`。
* 更改某个键后，对之后处理的文档生效。重新启动文档即可用新设置重新提取。
* `AI_MODEL`、`USE_STRUCTURED_EXTRACTION` 和 `USE_ETEXT_IF_AVAILABLE` 可以针对单个版式进行覆盖：管理员在验证界面打开该版式的文档，并在 **更多选项** 下更改设置。此后该覆盖设置优先于组织偏好，文档会重新启动。参见[供应商专属 AI 模型](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)和[表格的 结构化输出](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)。
* 通过 [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md)，`get_preference` 读取某个键，`set_preference` 写入该键。写入需要组织管理员权限。

### 电子文档 <a href="#electronic-document" id="electronic-document"></a>

**流程不支持 ZUGFeRD PDF** 是一个开关。 如果启用，不受支持的 **ZUGFeRD** 版本将作为标准 PDF 处理，嵌入的 XML 会被忽略。

受支持的 **ZUGFeRD** 版本列表见 [支持的 ZUGFeRD 版本](../../global-settings/document-types/edi/zugferd/README.md)。

<figure><img src="../../../../.gitbook/assets/classify-edoc-zh-1231.png" alt="电子文档面板中的“流程不支持 ZUGFeRD PDF”开关已开启。"><figcaption><p>启用后，如果 DocBits 不支持文件所用的 ZUGFeRD 版本，就会按普通 PDF 处理文件，并忽略嵌入的 XML。</p></figcaption></figure>

## 分类规则 <a href="#classification-rules" id="classification-rules"></a>

**分类规则** 选项卡列出了在处理过程中自动分配文档类型的规则。每条规则把**正则表达式**与文档的来源名称进行匹配，匹配时设置文档类型，并可选地设置子文档类型。

点击页面顶部的 **分类规则** 切换到该选项卡。

<figure><img src="../../../../.gitbook/assets/classify-rules-zh-1231.png" alt="分类规则列表的搜索框、“添加”按钮以及类型、模式、文档类型、子文档类型、下属组织和操作列。"><figcaption><p>使用搜索框查找已有规则，或点击“添加”来创建规则。</p></figcaption></figure>

表格每条规则一行，包含以下列：

* **类型** – 模式应用在哪里。有两种类型：**条形码** 和 **电子邮件**。
* **模式** – 为该规则存储的正则表达式。
* **文档类型** – 模式匹配时分配的文档类型。
* **子文档类型** – 模式匹配时分配的子文档类型。
* **下属组织** – 规则所限定的子组织。留空表示规则适用于所有子组织。
* **操作** – 包含 *编辑* 和 *删除* 的行菜单。

表格上方的搜索字段会筛选所有列，包括下拉列的显示标签。

### 添加新分类规则

1.  点击表格上方的 **添加**。

    <figure><img src="../../../../.gitbook/assets/classify-rule-zh-1231.png" alt="“配置分类规则”对话框中的空白模式字段、显示帮助开关和类型等下拉列表。"><figcaption><p>填写正则表达式，选择要匹配的来源类型和要分配的文档类型。需要时还可以指定下属组织和子文档类型。</p></figcaption></figure>
2. 填写各字段：
   * **模式**（必填）– 规则要查找的正则表达式。
   * **类型**（必填）– **条形码** 或 **电子邮件**。它决定模式与哪个来源名称匹配。
   * **下属组织** *（可选）* – 将规则限定到一个子组织。
   * **文档类型** – 模式匹配时分配的文档类型。
   * **子文档类型** *（可选）* – 更具体的类型；列表取决于所选的文档类型。更改文档类型会清除子文档类型。
3.  点击 **保存**。

对话框在保存前验证模式。已被其他规则使用的模式会被拒绝并提示 *模式已存在*；空模式会被拒绝并给出必填字段消息。

#### 模式帮助

模式字段下方的 **显示帮助** 开关会打开一份内联参考，说明模式所匹配的来源名称格式：

* **O365** – `共享电子邮件 + 文件夹 › 共享电子邮件 › 文件夹 › 电子邮件 › ID`
* **Gmail** – `电子邮件 + 文件夹 › 文件夹 › 电子邮件 › ID`

<figure><img src="../../../../.gitbook/assets/classify-help-zh-1231.png" alt="模式帮助面板中的 O365 和 Gmail 来源名称格式及正则表达式示例。"><figcaption><p>先检查邮箱和文件夹在来源名称中的顺序，再编写匹配规则。冒号用于分隔字段。</p></figcaption></figure>

面板中给出的示例：

* `.*@acme\.de.*` – 来自该邮箱的任意来源
* `^ap@acme\.de:.*` – 特定邮箱，任意文件夹

提示：使用 `^` / `$` 锚定以实现精确匹配，用 `\.` 转义点，用 `:` 作为字段分隔符。来源名称中出现的第一组字段生效。

如果使用 **电子邮件** 类型，模式与所导入邮件的邮箱和文件夹名称匹配，而不是与文档内容匹配。

### 编辑分类规则

1.  点击要更改的规则 **操作** 列中的三个点。
2.  选择 **编辑**。对话框会打开并显示该规则的当前值。
3. 更改模式、类型、子组织、文档类型或子文档类型。
4.  点击 **保存**。

验证规则与添加规则时相同：模式不能为空，也不能与其他规则的模式重复。

### 删除分类规则

1. 点击 **操作** 列中的三个点。
2. 选择 **删除**。

规则会立即从列表中移除。删除规则不会更改已经用它分类过的文档。

## 人工智能模型 <a href="#ai-models" id="ai-models"></a>

**人工智能模型** 选项卡显示可用于文档分类的自定义训练模型及其标签。只有当您的组织启用了模型与标签模块时才会显示。

<figure><img src="../../../../.gitbook/assets/classify-models-zh-1231.png" alt="“人工智能模型”选项卡显示“未找到记录！”。"><figcaption><p>此组织中没有可用的自定义分类模型。</p></figcaption></figure>

如果该组织没有可用的自定义模型，选项卡会显示 *未找到记录！*。

### 模型

每个模型都是一个可展开的条目，包含：

* **模型名称**，以及在没有其他模型适用时所使用的模型上的 **默认** 徽标。
* 为该模型训练的**标签**数量。
* 展开后，每个模型还会显示：**类型**、**仅第一页** 和 **版本**。

在这些信息下方，列出该模型的标签。

### 标签

标签是模型学习的内容。每个标签把模型识别的一种模式映射到一个文档类型。

* **名称** – 标签的名称。
* **下一个模型** – 继续处理该标签输出的模型。
* **文档类型** – 该标签分配的文档类型。
* **子文档类型** – 该标签更具体的类型。
* **优先级** – 标签的评估顺序；数字小的先评估。

标签表上方的搜索字段会筛选所选模型的标签。

### 编辑标签

点击标签行上的铅笔图标打开编辑对话框。对话框提供 **下一个模型** 和 **文档类型**；请设置其中一项，因为对话框要求要么有下一个模型，要么有文档类型。点击 **保存** 应用更改。

## 相关页面

* [AI 表格](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [表格结构化输出](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [AI 模型](ai-model.md) – 六个提取层级以及某个供应商如何获得自己的模型
* [自动提取税码](auto-extract-tax-code.md)
* [成本要素表提取](table-extraction-for-costing-element.md)
* [OCR 设置](../ocr-settings.md)
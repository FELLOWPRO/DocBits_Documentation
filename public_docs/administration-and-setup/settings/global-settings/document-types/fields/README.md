# 字段

文档类型的 **Field Settings**（字段设置）页面列出 DocBits 为该类型提取或存储的每个字段。在这里，您可以决定验证需要哪些字段，以及每个字段需要多高的识别置信度。请从文档类型的卡片打开该页面：**Settings → Document Processing → Document Types**，然后点击卡片上的 **Fields**。

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-zh.png" alt="发票文档类型的 Field Settings 页面：顶部为光学字符识别和匹配得分滑块及恢复默认设置按钮，下方为发票详情组，每个字段一行，列为必需的、只读、隐藏、强制验证、算作纠正、利用人工智能、光学字符识别、匹配得分和公式"><figcaption><p>发票文档类型的 <strong>Field Settings</strong> 页面。行中的开关和阈值仅适用于该单个字段。</p></figcaption></figure>

## 概览

可以调整每个字段，以优化数据采集和验证的准确性与效率。此页面上的更改仅适用于该文档类型；其他文档类型保留各自的字段设置。关于何时以及为何更改字段设置，请参阅[用途与使用](purpose-and-use.md)。

## 此页面控制什么

* **识别设置**：顶部的 **OCR** 和 **MATCH SCORE** 滑块会一次性将其值写入该文档类型**所有**字段行的 **OCR** 和 **MATCH SCORE** 单元格（滑块显示各行中的最高值）。之后您可以在各自的行中更改单个字段的值。
* **Restore defaults**（红色按钮）：重置此文档类型的**所有**字段设置，而不仅仅是滑块：Required、Read Only、Hidden、Force Validation、阈值、已更改的显示名称、Use AI 以及 Counts as correction。您自己创建的字段和组会保留。它会立即生效，没有确认提示，也无需 **Save Settings**，因此只有在您确实想放弃该文档类型的所有更改时才使用它。
* **字段组**：字段按文档区域分组，例如 *Invoice details*、*Payment details* 和 *Purchase order*。组标题中的 **Create field** 会向该组添加字段。**Create new group** 会要求输入 **Name**（不含空格）和 **Title**，并立即创建该组。您创建的组可以用其标题中的垃圾桶图标删除；默认组被锁定。
* **Search by Name**：输入时即时筛选列表；匹配显示名称、技术名称和组标题。
* **Save Settings**：写入在字段行中所做的更改（开关、阈值、显示名称）。创建字段或组会立即保存，无需它；**Restore defaults** 同样立即生效。
* **Master Data Settings**：打开该文档类型的查找主数据。

## 字段行的各列

* **Fields**：一个输入框，显示用户看到的名称（显示名称），并以小字显示字段的技术名称。您可以直接在行中编辑显示名称，并用 **Save Settings** 保存。技术名称和数据类型不能更改。
* **REQUIRED**：字段为空时，文档无法完成验证。
* **Read Only**：显示该值，但在验证期间不能编辑。
* **Hidden**：该字段不在界面中显示。开启后，该行的 **Required** 和 **FORCE VALIDATION** 也会被关闭，并且这两个复选框被锁定。
* **FORCE VALIDATION**：该值必须通过字段的验证规则，文档才能通过验证。
* **COUNTS AS CORRECTION**：关闭后，该字段值的更改不会在免干预率中计为手动更正。对普通字段请保持开启。
* **Use AI**：AI 提取是否填充该字段。**Default** 保持字段的内置行为，**Yes** 和 **No** 为该字段强制指定行为。每个选项末尾（**requested** / **not requested**）说明提取目前如何处理该字段。
* **OCR** 和 **MATCH SCORE**：仅适用于该单个字段的阈值。各行始终带有一个值（除非更改，否则为 50）；不存在“留空即使用滑块”的行为。
* 行末的图标：垃圾桶图标删除您创建的字段（默认字段被锁定；您需确认 **Are you sure?**），另一个图标为字段标签打开 **Update translation key**，信息图标显示提示。

**REQUIRED**、**Read Only**、**Hidden** 和 **FORCE VALIDATION** 列标题中的复选框会一次性为该文档类型的每个字段开启或关闭该列。如果有少数设置无法应用，会有消息提示您检查各行。

## 编辑字段

现有字段没有编辑对话框。请在行的 **Fields** 单元格中更改显示名称，在同一行中更改开关和阈值，然后点击 **Save Settings**。现有字段的名称和数据类型不能更改；若要使用其他名称或类型，请创建新字段。

若要将字段移到其他组，请勾选第一列中的字段，从表头的菜单中选择 **Reassign Field Group**，然后选择目标组。

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-zh.png" alt="Field Settings 中发票号码行的 Use AI 下拉菜单已展开，列出“默认 · 已请求”“是的，已请求”和“否 · 未请求”"><figcaption><p>字段行的 <strong>Use AI</strong> 下拉菜单提供“默认”“是”和“否”。</p></figcaption></figure>
<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-zh.png" alt="字段 invoice_id 的“更新翻译密钥”对话框，包含字段名称、标题和翻译关键词，以及后退和更新按钮"><figcaption><p>行末的翻译图标会打开 <strong>Update translation key</strong>。</p></figcaption></figure>
<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-zh.png" alt="新字段组的“文档类型详细信息”对话框，包含名称和标题，以及取消和保存按钮"><figcaption><p><strong>Create new group</strong> 要求输入不含空格的名称和标题。</p></figcaption></figure>

## 带有子类型的文档类型

为子类型打开该页面时，会显示第二个选项卡，其名称为父文档类型的名称并以 **Fields (ReadOnly)** 结尾，其中列出从父文档类型继承的字段以供参考；这些字段需在父文档类型上更改。

{% hint style="info" %}
添加字段（包括带有附加费用的字段）的分步说明见[创建含附加费用的字段](new-fields-with-charges.md)。对话框本身见[添加和编辑字段](adding-and-editing-fields.md)。
{% endhint %}

## 建议

* 只将下游确实需要的字段（例如用于导出）标记为 **Required**。每个必填字段在为空时都会阻止验证。
* 仅对关键值（如金额）使用 **Force Validation**。每个强制验证的字段都会为每份文档增加一次人工检查。
* 在发现不必要或遗漏警告的规律之前，请将 OCR 和 MATCH SCORE 保持为 50，然后仅在受影响字段的行中更改阈值。移动滑块会覆盖每个字段行的值。
* 在依赖某项更改之前，请先用该文档类型的几份真实文档测试每项更改。在客户环境中，请先在测试组织中进行更改。
* 如果某些行为不符合预期，请参阅[故障排除](troubleshooting-2.md)。

# 配置字段属性

打开 **Settings → Document Processing → Document Types**，在文档类型的卡片上选择 **Fields**。图片显示的是英文界面中的发票字段；`invoice_id` 等技术标识符保持不变。更改仅适用于此文档类型。

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-zh.png" alt="发票文档类型的字段设置，列为必需的、只读、隐藏、强制验证、算作纠正、利用人工智能、光学字符识别和匹配得分"><figcaption><p>字段属性：必填、只读、隐藏和强制验证等控件是字段行的各列。</p></figcaption></figure>

## 查找字段并更改其属性

1. 在 **Search by Name** 中输入字段名称或标签。这只会筛选列表，不会更改字段。
2. 找到该字段所在的行。例如，**Invoice number** 的技术名称为 `invoice_id`。
3. 调整该行中的控件，然后选择 **Save Settings**。表格上方和下方都有同一个保存按钮。

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-zh.png" alt="按 invoice_id 筛选的字段设置：仅剩发票号码一行，可见利用人工智能、光学字符识别和匹配得分"><figcaption><p>按 invoice_id 筛选的字段及 OCR、Match Score 阈值。</p></figcaption></figure>

| 控件 | 用途 |
| --- | --- |
| **Required** | 标记验证时必须存在的信息。更改此设置后，请检查文档的验证结果。 |
| **Read Only** | 显示字段但不允许用户编辑其值。它不会锁定该行的其他复选框。 |
| **Hidden** | 使字段不出现在常规文档视图中。开启后，**Required** 和 **Force Validation** 也会被关闭，并且这两个复选框被锁定。 |
| **Force Validation** | 要求对该字段进行明确检查。它不会创建比较规则或正则表达式；自定义验证规则需单独配置。 |
| **Counts as correction** | 关闭后，该字段值的更改不会在免干预率中计为手动更正。 |
| **Use AI** | **Default** 保持字段的内置行为，**Yes** 为该字段请求 AI 提取，**No** 则将其关闭，因此该字段不会由 AI 填充。该行会显示是否请求提取。 |
| **OCR** | 输入该字段的 OCR 置信度阈值。这是一个数字，不是开关，也不是语言设置。新行从 50 开始。 |
| **Match Score** | 输入该字段的匹配阈值。这是一个数字，不是开关。新行从 50 开始。 |

**Recognition Settings** 下的 **OCR** 和 **Match Score** 滑块会将其值写入字段列表的每一行，并替换任何按字段设置的值。列标题正下方的复选框会对整个列表应用 **Required**、**Read Only**、**Hidden** 或 **Force Validation**。选择 **Save Settings** 之前，请检查受影响的行。

{% hint style="warning" %}
**Restore Defaults** 会立即重置文档类型的所有字段设置（Required、Read Only、Hidden、Force Validation、阈值、显示名称、Use AI 和 Counts as correction），没有确认提示，也无需 **Save Settings**。您创建的字段和组会保留。只有在您确实想替换所有更改时才使用它。
{% endhint %}

## 组合属性

**Hidden** 和 **Required** 互相排斥：开启 **Hidden** 会关闭该行的 **Required** 和 **Force Validation**。**Read Only** 可以与 **Required** 组合；请确保这样的字段由提取或脚本填充，否则用户无法完成文档。

## 此视图中的其他控件

- **Create new group** 和 **Create field** 用于添加组或字段。请参阅[添加和编辑字段](adding-and-editing-fields.md)。
- **Master Data Settings** 打开[主数据配置](master-data-settings.md)。
- 最左侧的复选框用于选择字段。相邻的菜单为所选字段提供 **Reassign Field Group**。
- **info** 图标显示字段信息。垃圾桶图标在确认后删除您创建的字段，标准字段则被锁定。翻译图标为字段标签打开 **Update translation key**。
- 对于子类型，页面有第二个选项卡，其名称为父文档类型的名称并以 **Fields (ReadOnly)** 结尾，显示父文档类型的字段。

有关验证和匹配的更多信息，请参阅[设置验证和匹配分数](setting-validation-and-match-score.md)。

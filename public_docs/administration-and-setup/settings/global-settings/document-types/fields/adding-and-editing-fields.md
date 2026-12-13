# 添加和编辑字段

当文档类型需要 DocBits 默认不提取的值时（例如客户专用的参考号或附加费用），请添加字段。新字段会出现在文档类型的字段列表中，您可以在那里设置其属性。保存对话框后，字段会立即创建。

## 添加字段

1. 打开 **Settings → Document Processing → Document Types**，在文档类型的卡片上选择 **Fields**。
2. 在该字段所属的组（例如 *Invoice details*）中，点击 **Create field**。**Document field details** 对话框随即打开。
3. 填写对话框：

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207.png" alt="Document field details 对话框，包含 Name、Title 和 Select field type" width="375"><figcaption><p>Document field details 对话框。</p></figcaption></figure>

| 输入项 | 含义 |
| --- | --- |
| **Name** | 字段的技术名称。必须以字母开头，只能包含字母、数字和下划线（不含空格或其他特殊字符），最多 64 个字符，并且必须唯一。**字段创建后无法更改。** |
| **Title** | 用户在界面中看到的名称。 |
| **Select field type** | 数据类型，例如 String、Number、Amount、Date、Boolean、Currency、Dropdown、LOV、Barcode、User dropdown 或 Group dropdown。**字段创建后无法更改。** |
| **Select List of Values** | 类型为 **Dropdown** 时必填：提供选项的列表。 |
| **Barcode** 和 **Barcode Pattern** | 用于类型 **Barcode**：条码类型和要读取的模式。模式为必填。 |
| **Enable charges element** | 可选。将字段映射到成本元素，使金额作为附加费用传递。勾选后，**Please select costing mapping** 为必填。请参阅[创建含附加费用的字段](new-fields-with-charges.md)。 |

**User dropdown** 和 **Group dropdown** 类型以文本字段形式存储，向用户提供用户或用户组供选择。

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-zh.png" alt="Document field details 对话框，选择字段类型列表已展开：数量、String、日期、数字、Boolean、货币、Dropdown、LOV、Barcode、用户下拉菜单和组下拉菜单"><figcaption><p>字段类型列表。</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-zh.png" alt="Document field details 对话框，类型为 Barcode，并带有附加字段条形码和条形码图案"><figcaption><p>类型 <strong>Barcode</strong> 会增加 <strong>Barcode</strong> 和 <strong>Barcode Pattern</strong>。</p></figcaption></figure>

4. 点击 **Save**。字段会立即创建并出现在其所属的组中；创建本身不需要 **Save Settings**。**Back** 会关闭对话框而不创建字段。如果无法创建字段，对话框会提示字段名称已存在；请检查上述名称规则。

## 设置字段的属性

字段的属性（例如 **Required**、**Read Only**、**Hidden**、**Force Validation**、**Use AI** 以及 **OCR** 和 **Match Score** 阈值）不属于该对话框。您需要在字段列表中该字段所在的行中设置它们。请参阅[配置字段属性](configuring-field-properties-1.md)和[设置验证和匹配分数](setting-validation-and-match-score.md)。

## 编辑字段

现有字段没有编辑对话框。用户看到的名称是行的 **Fields** 单元格中的输入框；请在那里更改，然后点击 **Save Settings**。技术名称和数据类型不能更改。如果字段的名称或类型有误，请创建新字段并停止使用旧字段；您自己创建的字段可以在确认 **Are you sure?** 后用行中的垃圾桶图标删除（默认字段被锁定）。删除字段之前，请检查使用该字段的布局和规则。

## 组

页面标题中的 **Create new group** 会要求输入 **Name**（不含空格）和 **Title**，并立即创建该组。您创建的组可以用其标题中的垃圾桶图标删除；默认组不能删除。若要在组之间移动字段，请勾选第一列中的字段并选择 **Reassign Field Group**。

有关字段列表和搜索的更多信息，请参阅[字段](README.md)。

**在哪里添加字段？** · [字段和规则](../../../../../practice/50-cases.md#set-3) · [初级顾问 · 设置贷项通知单](../../../../../practice/50-cases.md#chat-2)

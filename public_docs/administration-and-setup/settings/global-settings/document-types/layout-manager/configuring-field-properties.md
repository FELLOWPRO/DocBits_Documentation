# 配置字段属性

**Layout Builder** 控制字段在文档布局上的显示方式：它的标签、宽度，以及用户编辑文档时它的行为。它与文档类型的[字段设置](../fields/configuring-field-properties-1.md)是分开的，后者用于配置必填值、验证、OCR 和匹配。

构建器右侧的 **Properties** 面板始终处于打开状态，并跟随您所选的内容，因此您可以逐个调整布局中的字段，而无需离开此屏幕。

## 选择要更改的字段

1. 前往 **Settings → Document Types**，在文档类型卡片上选择 **Layouts**。
2. 在要更改的布局上选择 **Edit**。Layout Builder 会在 **Fields** 选项卡上打开。
3. 在画布上选择该字段，或在 **Structure** 或 **Fields** 选项卡中选择一行。该字段会在画布上高亮显示，**Properties** 面板会显示它：标签，以及标题正下方带有复制图标的技术字段名称。

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder：画布上选中了 Invoice number 字段；右侧的 Properties 面板显示标签 Invoice number、带复制图标的技术名称 invoice_id，以及 Display 部分，其中 Element Width in Percentage 为 50，预设值为 25、33、50、66、75 和 100"><figcaption><p><em>图示语言 · 英语</em> — Properties 面板显示所选字段，这里是技术名称为 <code>invoice_id</code> 的 <strong>Invoice number</strong>。</p></figcaption></figure>

更改选项之前，请先阅读技术字段名称。两个字段可能带有相同的标签，例如两个名为 **Delivery date** 的字段，只有技术名称才能区分它们。

## Properties 面板的各个部分

面板将其选项分为可折叠的部分。只会显示适用于所选元素的部分，例如文本元素就没有 **Behaviour** 部分。选择某个部分的标题即可展开或折叠它。

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Invoice number 字段的 Properties 面板：Display 部分已展开，显示 Label、Field Name、Display Label On Left、Element Width in Percentage（预设值 25 到 100）和 Is Textarea；Behaviour 部分已展开，显示 Readonly、Hidden 和 Tab index"><figcaption><p><em>图示语言 · 英语</em> — 所选字段的 <strong>Display</strong> 和 <strong>Behaviour</strong>。</p></figcaption></figure>

| 部分 | 选项 | 更改的内容 |
| --- | --- | --- |
| **Display** | **Label**、**Field Name**、**Display Label On Left**、**Element Width in Percentage**、**Is Textarea** | 字段显示的文本、应用为其存储的名称、标签的位置、其在所在行中的宽度，以及输入框是否占多行。 |
| **Behaviour** | **Readonly**、**Hidden**、**Tab index** | 字段是否可编辑、是否在此布局中隐藏，以及用户使用 Tab 键在表单中移动时它的位置。 |
| **Values & lists** | **Select AI modeltype**、**Select list of values**、**Field length**、**Banned keywords** | 字段可以使用哪个 AI 模型和哪个值列表、最大字符数，以及字段不得接受的词语。 |
| **Automation** | **Run workflow on change**、**Run script on Change** | 字段值一发生变化就启动工作流或脚本。请先配置工作流或脚本。 |

**Element Width in Percentage** 接受一个数字；旁边的预设值 **25**、**33**、**50**、**66**、**75** 和 **100** 可一键设置。设为 **50** 的字段占其所在行的一半；两个设为 **50** 的字段可以并排放置。

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Properties 面板滚动到 Behaviour、Values & lists 和 Automation 部分：Readonly、Hidden 和 Tab index，然后是 Select AI modeltype、Select list of values、Field length 和 Banned keywords，再然后是 Run workflow on change 和 Run script on Change"><figcaption><p><em>图示语言 · 英语</em> — 同一字段的 <strong>Values & lists</strong> 和 <strong>Automation</strong>。</p></figcaption></figure>

**Banned keywords** 接受以逗号分隔的列表，例如 `_, *`。**Field length** 限制字段接受的字符数。

### 取决于元素的选项

某些选项只对特定元素显示：

| 元素 | 选项 | 作用 |
| --- | --- | --- |
| 开启了 **Display Label On Left** 的字段 | **Label Width in Percentage** | 标签占该行的比例，从 3 到 100。 |
| 文本字段 | **Enforce list of values**（选择值列表之后） | 只接受所选列表中的值。 |
| Check Box | **Field group**、**Field threshold** | 该复选框所属的组和阈值。 |
| Button | **Select Button Type** | 按钮的作用。审批布局上的按钮还有 **Select Button Appearance**。 |
| Save and go back to Dashboard 按钮 | **Enforce validation** | 在按钮保存之前先验证文档。 |
| Horizontal Separator | **Color**、**Size** | 线条的颜色和粗细（1 到 10）。 |
| Extracted Tables | **Column Header Prefix** | 放在列标题前面的文本。 |
| Group | **Is Sticky Group**、**Is Hidden Group**、组快捷键 | 粘性组会被标记为验证屏幕的粘性区域。隐藏组会被省略，见下文。通过快捷键可为该组定义组合键；如果该组合键已被占用，构建器会提示，并且 **Shift+K** 会显示现有的快捷键。 |
| Group | **Borders & spacing**：**Active Right Border**、**Active Bottom Border** | 绘制该组的哪些边框。 |
| Horizontal Separator | **Borders & spacing**：**Space From Top**、**Space From Bottom** | 线条上方和下方的间距。 |
| Table Of Checkboxes、Extracted Table | **Table** 部分 | 所选表格、行或列的设置。 |
| Button | **Translation Key** | 标签翻译，请参阅 [Layout Builder](../../../../setup/document-types/layout-builder.md)。 |

如果某个字段在[字段设置](../fields/configuring-field-properties-1.md)中被标记为隐藏，那么即使它属于布局，用户也看不到它；**Properties** 面板会提示这一点，并提供 **Make visible** 按钮。

## 隐藏组

整个组（例如 **Invoice Details**）可以在验证屏幕上隐藏。在画布或 **Structure** 选项卡中选择该组，并在 **Properties** 面板中开启 **Is Hidden Group**。新建的组默认可见。

隐藏的组只是不出现在验证屏幕上。它的字段仍保留其值，并且仍会被验证和导出。

若要按文档隐藏或显示组，请使用脚本函数 [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden)。脚本设置会覆盖该文档的开关：脚本可以显示布局隐藏的组，也可以隐藏布局显示的组。

## 保存更改

每项更改都会立即显示在画布上，在您选择构建器页眉中的 **Save** 之前保持未保存状态。其他页眉操作（包括模板生成和默认模板）请参阅[保存和应用更改](save-and-apply-changes.md)。

验证、OCR、匹配和必填值不属于此面板。请在文档类型的字段设置中配置它们，详见[配置字段属性](../fields/configuring-field-properties-1.md)。有关整个屏幕的介绍，请参阅[导航 Layout Builder](navigating-the-layout-manager.md)。

技术字段名称和已配置的来源名称不会自动翻译。请仅保存预期的更改，并使用有代表性的文档测试生成的验证屏幕。有关文档类型的验证和识别阈值，请参阅[设置验证和匹配分数](../fields/setting-validation-and-match-score.md)。

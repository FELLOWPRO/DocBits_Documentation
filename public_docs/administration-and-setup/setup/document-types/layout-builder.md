# 布局构建器

使用布局构建器来排列用户在验证或审批文档时看到的字段和控件。每个布局都属于一个文档类型和一个布局类型（Field Validation、Approval、Reject 或 Review），因此保存前请先在页面顶部确认这两项。文档使用哪个布局由[选择规则](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md)决定；只有当该文档类型的 **Manage Layouts** 关闭时，才由文档的来源决定，参见[来源布局](origin-layouts.md)。

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Layout Builder Tutorial: Create Custom Document Layouts for Faster, Cleaner Validation
{% endembed %}

## 打开布局

1. 打开 **Settings → Document Processing → Document Types**。
2. 找到该文档类型并选择其卡片上的 **Layouts**。这将打开 **Layouts & Selection Rules**，即布局列表。对于文档子类型，请从该子类型打开布局。
3. 在某个布局上选择 **Edit**，或选择 **New layout** 开始新建。**System default** 布局以只读方式打开（**View**）。
4. 检查页眉。它显示布局名称（带有用于重命名的铅笔图标），其后依次是 **Document Type**（例如 **Invoice**）和 **Layout type**（例如 **Field Validation**）。每个选择器都会打开一个列表；选择其他条目会加载该类型的布局，或提示创建一个。当 **Manage Layouts** 关闭时，左侧选择器是 **origin**，而不是布局名称，参见[来源布局](origin-layouts.md)。如果无法使用 Layout Builder，可能需要管理员为您的组织启用该模块。

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-overview.png" alt="DocBits 中一张发票的 Layout Builder，包含页眉选择器，Structure、Fields 和 Elements 选项卡，布局区域以及右侧的 Properties 面板"><figcaption><p>Layout Builder：页眉、左侧的元素列表、中间的布局区域以及右侧的 Properties 面板。</p></figcaption></figure>

## 使用页眉

* **Document Type** 和 **Layout type** 用于切换布局。如果目标类型有多个您的布局，您可以选择其一；如果没有，您可以 **Copy default** 或 **Create empty**。
* 在 **Save** 旁边，DocBits 显示 **Unsaved changes**，或布局上次保存的时间。没有任何更改时，**Save** 为灰色；**Ctrl+S**（Mac 上为 **Cmd+S**）同样可以保存。保存之前，DocBits 会检查布局并列出问题，例如缺少名称、字段被使用两次或分组为空。
* **Save** 旁边的图标按钮：**Undo** 和 **Redo**、**Edit JSON**（只读布局上为 **View JSON**）、**Copy JSON** 和 **Layout settings**。**Auto generate template** 出现在 Field Validation 布局上，并会替换现有排布，因此请在保存之前检查结果。**Edit JSON** 用于高级配置，仅在您了解模板格式时才应使用。
* 当 **Manage Layouts** 关闭时，还会显示 **Apply Default layout to Origins** 和 **Use default template**。它们会替换布局，因此请先确认所选的文档类型和布局。
* 如果在存在未保存更改的情况下离开页面，DocBits 会询问 **Discard changes?**。

所有页眉操作都在[保存并应用更改](../../settings/global-settings/document-types/layout-manager/save-and-apply-changes.md)中说明。

## 认识编辑器的各个区域

左侧有三个选项卡：

| 选项卡 | 用途 |
| --- | --- |
| **Structure** | 以树状结构查看布局。分组及其字段按其在布局区域中出现的顺序列出，并显示已放置和可用的字段数量。 |
| **Fields** | 为该文档类型配置的所有字段，按字段组分组并默认折叠。筛选器可在 **All**、**Unused** 和 **Hidden** 字段之间切换，技术字段名称以灰色显示在字段标签旁边。 |
| **Elements** | 呈现和交互控件，例如 Text、Label、Check Box、分隔符、表格、按钮和子分组。Approval、Reject 和 Review 布局有各自的一组控件，例如 Document Approver、Second Approver 和 Notes。 |

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-structure.png" alt="Layout Builder 的 Structure 选项卡，显示展开为字段的分组 Invoice details、Payment details、Purchase Order 和 Delivery Details"><figcaption><p>Structure 选项卡以分组和字段的树状结构显示已构建的布局。</p></figcaption></figure>

选择一个条目即可添加，或将其拖入布局区域。分组标题告诉验证文档的人员该部分应包含什么内容。请先在 [Document Types](README.md) 中创建或重命名可复用的文档字段。

## 在布局区域中操作

* **Main layout** 显示文档本身的布局。**Table** 显示用于行项目的表格布局。
* **Document** 打开或关闭布局区域旁的示例文档，以便将布局与真实文档对照。
* 分组绘制为卡片；分组内的字段可以排列成行，并设置不同的宽度。

## 更改元素特性

在布局区域选择一个元素或分组。右侧的 **Properties** 始终可见，并按区块组织：

* **Display** – 标签、字段名称、标签位置和元素宽度。
* **Behaviour** – 只读、隐藏和 Tab 键顺序。
* **Values & lists** – 为该元素提供的值。
* **Automation** – 填充或更改该元素的规则。
* **Borders & spacing** – 分组的边框以及水平分隔符周围的间距。
* **Table** – 表格元素的设置。

宽度请选择预设值（25、33、50、66、75 或 100 百分比），而不要手动输入数值；然后在布局区域检查效果。显示哪些区块和选项取决于所选元素。更多详情请参阅[配置字段属性](../../settings/global-settings/document-types/layout-manager/configuring-field-properties.md)。

## 翻译按钮标签

**Save Rules**、**Auto Accounting**、**PO Match**、**Export**、**Export Without Validation** 和 **Reject** 等按钮的标签由一个翻译键解析得出。查看器会以打开该布局的用户所用语言显示标签。如果该键没有对应语言的文本，DocBits 会显示布局中保存的标签。

* 独立按钮在 **Properties** 中有一个 **Translation Key** 字段。
* **Invoice Buttons** 将多个按钮归为一组。可为单个子按钮设置键，或在分组面板的列表中为每个子按钮分别设置一个键。

在此更改之前构建的布局会保留其标签：DocBits 会为它们填入每种按钮类型的默认键。保存了键的布局会保留该键，重新加载后也是如此。

## Save and go back to Dashboard

类型为 **Save and go back to Dashboard** 的按钮会像 **Save** 一样存储文档值，然后打开 Dashboard。该类型适用于审核人员依次处理文档队列的布局。

* 在布局区域添加一个按钮元素，并在其 **Properties** 中选择该类型。
* 如果保存失败，按钮会停留在验证界面，不会打开 Dashboard，因此可以先修正该问题。
* 标签的解析方式与其他任何按钮的标签相同；参见上文的*翻译按钮标签*。

## 检查并保存

排列好分组和字段，在布局区域检查布局，结果正确后使用页眉中的 **Save**。已保存的布局会应用于选择规则分配给它的每个文档，包括之前已处理的文档，只要它们再次被打开。有关特定来源的布局，请参阅[来源布局](origin-layouts.md)。

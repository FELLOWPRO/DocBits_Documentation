# 导航布局构建器

使用 **布局构建器** 排列用户在文档上看到的分组和字段。示例使用 **发票** 文档类型。

## 打开发票布局

1. 前往 **Settings → Document Processing → Document Types**。
2. 找到 **发票**，在其名称下方的链接行中选择 **布局**。
3. 在布局列表中，在要处理的布局上选择 **Edit**。此时会打开该文档类型的布局构建器。**System default** 布局显示 **View** 而不是 **Edit**，并以只读方式打开。

**布局**链接始终打开 **Layouts & Selection Rules**。如果该文档类型的 **Manage Layouts** 已关闭，布局会改为在基于来源的构建器中打开；请参阅[来源布局](../../../../setup/document-types/origin-layouts.md)。如果您在没有布局的情况下打开构建器地址，DocBits 会将您带回列表：只有在您选择 **New layout** 时才会创建布局。

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-zh.png" alt="文档类型列表中的发票卡片，以及卡片上的布局链接"><figcaption><p>在发票卡片上打开 <strong>布局</strong>。</p></figcaption></figure>

构建器的页眉显示布局名称（带有用于重命名的铅笔图标；布局需要有名称才能保存）、**文档类型**和该布局的**布局类型**。

选择另一个**文档类型**或**布局类型**即可切换到该类型的布局。如果您的组织恰好有一个目标类型的布局，则会打开它。如果有多个，DocBits 会请您选择其中一个（**Choose a layout**）。如果还没有，系统会询问是否创建：**Copy default** 复制系统默认布局，**Create empty** 则从空布局开始。新布局以文档类型和布局类型命名。系统会先检查未保存的更改，请参阅[保存和应用更改](save-and-apply-changes.md)。

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-zh.png" alt="发票审批的“选择布局”对话框，列出现有布局及其最后编辑日期"><figcaption><p>存在多个目标类型的布局时，会出现 <strong>Choose a layout</strong> 对话框。</p></figcaption></figure>

## 使用左侧面板的三个选项卡

左侧面板包含三个选项卡：**结构**、**字段** 和 **元素**。布局构建器默认打开 **字段** 选项卡。

**结构** 以树形方式展示布局，顺序与分组和字段在文档上的排列一致。点击分组前的箭头可展开，查看其中包含的字段。**搜索** 框可以过滤这棵树，选中某一行时，画布上的对应元素也会同时被选中。

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-zh.png" alt="布局构建器打开结构选项卡：分组树已展开到 Delivery Details 并选中 Supplier ID 字段，中间是画布上的发票布局，右侧是特性面板"><figcaption><p>结构树、画布与特性面板。</p></figcaption></figure>

**字段** 按分组列出该文档类型提供的所有字段。分组名称旁的计数表示其中已经放入布局的字段数量，例如 **4/14**。搜索框下方有三个图标按钮，分别用于显示全部字段、仅显示尚未放入布局的字段，以及仅显示已隐藏的字段。每一行显示字段标签，并以灰色显示技术字段名称（过长时会缩短；将鼠标悬停在字段上可查看完整名称）。**特性**面板中也会显示它，您还可以在[字段设置](../fields/configuring-field-properties-1.md)中配置字段本身。已经在布局中的字段带有绿色对勾。

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-zh.png" alt="布局构建器的字段选项卡：搜索框下方是三个过滤图标按钮，INVOICE DETAIL 分组已展开，计数 4/14，以及已放入布局的字段（灰色并带对勾）"><figcaption><p>过滤字段列表，并通过对勾识别已放入布局的字段。</p></figcaption></figure>

**元素** 提供可以拖到画布上的模块：**团体** 列出当前布局的各个分组，以及**表单元素**。表单元素取决于屏幕：

- **Field Validation** 布局：Text、Label、Check Box、Horizontal Separator、Multi Check Box、Table Of Checkboxes、Button、Extracted Tables、Invoice Buttons、Vertex Panel、QR Code Fields 和 Sub Group。
- **Approval**、**Reject** 和 **Review** 布局：另一套组件，包含 PO Tables、Quote Compare Lines、Auto Accounting、Document Approver、Second Approver、Notes 和 Button。

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-zh.png" alt="布局构建器的元素选项卡：团体部分列出该发票的各个分组，表单元素部分列出十二个表单元素"><figcaption><p>团体与表单元素两个面板。</p></figcaption></figure>

## 放置并排列元素

- 从 **字段** 中拖出字段，或从 **元素** 中拖出元素，放入它应当出现的分组。已经放入布局的字段会在 **字段** 选项卡中带有对勾标记。
- 在分组内部或不同分组之间拖动字段，即可调整顺序。
- 画布上方的 **+** 可添加一个空分组；旁边的 JSON 图标可以根据 JSON 定义创建分组。
- 在分组标题栏中，可以通过 **团体名称** 重命名分组，也可以复制其 JSON、将分组上移或下移，或将其删除。使用标题栏右侧的拖动手柄可以移动整个分组。
- 在画布中选择字段，右侧会显示它的特性。选中字段下方出现的小工具栏可将该字段从布局中移除。

## 特性面板

右侧的 **特性** 面板始终显示，并跟随当前选中的元素。其设置分为 **展示**、**行为**、**值和列表** 和 **自动化** 几个部分，此外分组和水平分隔线还有 **Borders & spacing**，表格元素还有 **Table**；只显示适用于所选元素的部分。**展示** 中包含标签、字段类型以及 **元素宽度百分比**，可从 25、33、50、66、75 和 100 这几个预设值中选择。各项设置的详细说明请参阅[配置字段属性](configuring-field-properties.md)。

验证、OCR 和匹配设置属于字段本身，而不属于布局，请在单独的[字段设置](../fields/configuring-field-properties-1.md)中进行配置。

## 预览并保存

画布会按照字段在文档上的实际效果显示布局。使用 **主要布局** 和 **表格** 选项卡可在页面视图和行项目表格之间切换，**文档** 则会在画布旁打开示例文档。详见[使用模板预览](using-the-template-preview.md)。

编辑完成后，在顶部栏中选择 **保存**（或按 **Ctrl+S**）。关于保存前的检查、撤销和重做、JSON 按钮、布局设置，以及（对于基于来源的构建器）默认模板和将布局应用到各个来源，请参阅[保存并应用更改](save-and-apply-changes.md)。

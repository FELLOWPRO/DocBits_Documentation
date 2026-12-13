# 使用模板预览

Layout Builder 在画布上显示您的布局，并且可以在旁边显示该布局所基于的**示例文档**。示例文档是模板的测试页：它让您在保存任何内容之前，就能在真实页面上检查每个字段和组所处的位置。

示例使用 **Invoice** 文档类型及其一个 **Field Validation** 布局。如何进入构建器，请参阅[导航 Layout Builder](navigating-the-layout-manager.md)；简而言之：

1. 前往 **Settings → Document Processing → Document Types**。
2. 找到 **Invoice**，在其卡片上选择 **Layouts**。这会打开 **Layouts & Selection Rules**。
3. 在要检查的布局上选择 **Edit**。若要查看 **System** 布局，请先克隆它，因为系统布局以只读方式打开。

构建器有三个区域：左侧带有 **Structure**、**Fields** 和 **Elements** 选项卡的面板、中间的画布，以及右侧的 **Properties** 面板。页眉显示布局名称，以及 **Document Type** 和 **Layout type** 选择器。

<figure><img src="../../../../../.gitbook/assets/template-preview-builder-overview-en-20261102.png" alt="Invoice Field Validation 布局的 Layout Builder：左侧面板带有 Structure、Fields 和 Elements 选项卡，中间的画布带有 Main layout 和 Table 选项卡以及 Document 按钮，右侧是 Properties 面板。"><figcaption><p><em>图示语言 · 英语</em> — Layout Builder：左侧为结构和字段，中间为布局画布，右侧为属性。</p></figcaption></figure>

## 画布：Main layout 和 Table

画布上方有两个选项卡：

- **Main layout**：布局的字段和组。可在此处在组之间拖动字段或重新排序。
- **Table**：布局的表格区域，包含 **AI Extracted table**、**Extracted table** 和 **PO Tables**。选项卡名称旁边的开关用于激活或停用该区域。

在画布上选择字段会在右侧的 **Properties** 面板中打开其设置。

## 显示示例文档

在画布选项卡栏中选择 **Document**。示例文档会在滑过 Properties 列的 **Document** 面板中打开：

- 该面板显示示例文档的页面，并在其上绘制布局区域。
- 页面旁边的**页面缩略图**：示例文档的每一页对应一张小图。选择缩略图可将预览和绘制的区域切换到该页。
- 面板页眉中的**放大**和**缩小**可使页面变大或变小。
- **关闭**（面板页眉中的 ×）会隐藏该面板并再次显示 Properties 列。

编辑时示例文档始终可用：在画布上排列布局，并在面板中对照真实页面检查结果。

### 替换示例文档

在面板页眉中选择 **Upload**（向上箭头按钮）。面板会切换为上传区域：将 PDF 拖放到 **Drag and Drop file(s) here**，或选择 **Upload** 来挑选文件。DocBits 从上传的文件中读取页面图像，因此预览始终显示一份真实文档。

请保留一份您所配置类型的典型文档作为示例，使您所见与生产文档的外观一致。只读的 **System** 布局不提供上传按钮。

<figure><img src="../../../../../.gitbook/assets/template-preview-document-upload-en-20261102.png" alt="Layout Builder 的 Document 面板，上传区域已打开：面板页眉带有放大、缩小、上传和关闭按钮，以及标有 Drag and Drop file(s) here 并带有 Upload 按钮的拖放区。"><figcaption><p><em>图示语言 · 英语</em> — 在 Document 面板中替换示例文档。</p></figcaption></figure>

## 添加元素和调整字段

- **Elements** 选项卡列出布局的 **Groups** 和 **Form Elements** 调色板，包括 Text、Label、Check Box、Horizontal Separator、Multi Check Box、Table Of Checkboxes 等。将元素拖到画布上即可添加。

<figure><img src="../../../../../.gitbook/assets/template-preview-form-elements-en-20261102.png" alt="Layout Builder 左侧面板的 Elements 选项卡，包含 Groups 部分和 Form Elements 调色板，列出 Text、Label、Check Box、Horizontal Separator、Multi Check Box 和 Table Of Checkboxes。"><figcaption><p><em>图示语言 · 英语</em> — Elements 选项卡：布局的组和 Form Elements 调色板。</p></figcaption></figure>

- 右侧的 **Properties** 面板分四个部分显示所选字段的设置：**Display**、**Behaviour**、**Values &amp; lists** 和 **Automation**。技术字段名称显示在这些部分上方。可用选项请参阅[配置字段属性](configuring-field-properties.md)。

<figure><img src="../../../../../.gitbook/assets/template-preview-field-properties-en-20261102.png" alt="画布上选中了 Invoice number 字段的 Layout Builder，右侧的 Properties 面板显示字段名称 invoice_id 以及 Display、Behaviour、Values and lists 和 Automation 部分。"><figcaption><p><em>图示语言 · 英语</em> — 所选字段的 Properties 面板。</p></figcaption></figure>

## 保存更改

画布和示例文档显示布局的当前状态，它们本身不会存储任何内容。当排列看起来合适时，请选择顶部栏中的 **Save**；在此之前，您的更改仅存在于构建器中。保存的作用，以及布局如何到达使用它的文档，请参阅[保存和应用更改](save-and-apply-changes.md)。

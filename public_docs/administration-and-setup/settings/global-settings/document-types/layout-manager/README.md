# 布局管理器

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>Invoice 文档类型的布局管理器。</figcaption></figure>

**Layout Manager** 决定文档类型在验证、审批、拒绝和审查文档的人员看来是什么样子：屏幕上显示哪些字段和分组、以什么顺序显示，以及每个字段的行为方式。每个文档类型都有自己的布局。

该页面以 **Layouts & Selection Rules** 打开：布局是可复用的字段排列方式，与文档来源无关；而规则决定文档使用哪种布局。

#### 屏幕与布局类型

验证、审批、拒绝和审查是彼此独立的屏幕，每个屏幕都有自己的布局、自己的规则和自己的默认布局——审批规则绝不会改变验证屏幕。使用 **Field Validation**、**Approval**、**Reject** 和 **Review** 选项卡切换屏幕。

#### 布局卡片

在 **Layouts** 选项卡中，所选屏幕的每个布局都是一张卡片。卡片会显示布局名称、它属于你的组织（**Custom**）还是 **System default**、最后编辑的时间，以及是否有选择规则指向它。**Edit** 会在 Layout Builder 中打开该布局，**Clone** 会以你指定的名称复制它，**Delete** 会将其删除——系统默认布局只能查看，不能更改或删除。**New layout** 会要求输入名称，并在新的空布局上打开 Layout Builder。卡片上方的筛选器可在 **All**、**My layouts** 和 **System** 布局之间切换。

#### Layout Builder

**Edit** 会打开 [Layout Builder](navigating-the-layout-manager.md)：

* 左侧的 **Structure**、**Fields** 和 **Elements**——以树形呈现的布局、文档类型的每个字段及已放置字段的计数，以及可以拖到画布上的分组和表单元素。
* 中间的**画布**按用户看到的样子显示布局。**Main layout** 和 **Table** 在页面与行项目表格之间切换，**Document** 则在旁边打开示例文档。
* 右侧的 **Properties** 面板会跟随所选元素，其设置分为 **Display**、**Behaviour**、**Values & lists** 和 **Automation** 几组。分组和水平分隔线还有 **Borders & spacing**。

标题栏中的 **Save** 用于保存布局。其他标题栏操作请参阅 [Save and Apply Changes](save-and-apply-changes.md)。

#### 文档会使用哪种布局

每个屏幕的 **Selection rules** 选项卡包含选择布局的规则，**FALLBACK** 行是没有规则匹配时使用的默认布局。请参阅 [Layout Selection Rules](layout-selection-rules.md)。

#### 相关页面

* [Purpose and Use](purpose-and-use.md)
* [Navigating the Layout Builder](navigating-the-layout-manager.md)
* [Configuring Field Properties](configuring-field-properties.md)
* [Using the Template Preview](using-the-template-preview.md)
* [Save and Apply Changes](save-and-apply-changes.md)
* [Layout Selection Rules](layout-selection-rules.md)
* [Best practices](best-practices.md)
* [Troubleshooting](troubleshooting.md)

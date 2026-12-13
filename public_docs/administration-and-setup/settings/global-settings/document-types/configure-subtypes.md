# 配置子类型

当同一文档类型的发票需要不同的字段、不同的验证布局或专属处理脚本时，请使用文档子类型。先[创建子类型](document-sub-types.md#添加子类型)，然后打开 **设置 → 文档处理 → 文档类型**，选择文档类型，再打开 **文档子类型**。在子类型行中，打开 **操作**（三个点）。菜单提供 **字段**、**布局构建器** 和 **脚本**；其中还包含[复制、编辑和删除](using-actions.md)。

<figure><img src="../../../../.gitbook/assets/subtype-actions-menu-en.png" alt="文档子类型的操作菜单，显示字段、布局构建器、脚本、复制、编辑和删除"><figcaption><p><em>图示语言 · 英语</em> — 选择您要配置的子类型部分。</p></figcaption></figure>

## 字段

选择 **字段**，以决定用户在此子类型中看到和填写哪些信息。您可以在分组中创建字段，将现有字段设为必填、只读或隐藏，也可以调整识别选项。更改完成后，选择 **保存设置**。该页面还有第二个选项卡，以上级文档类型命名并以 **Fields (ReadOnly)** 结尾，显示从上级文档类型继承的字段。有关操作步骤，请参阅[添加和编辑字段](fields/adding-and-editing-fields.md)；有关列选项，请参阅[配置字段属性](fields/configuring-field-properties-1.md)；如果字段需要使用查找数据，请参阅[主数据设置](fields/master-data-settings.md)。

<figure><img src="../../../../.gitbook/assets/subtype-fields-en.png" alt="发票子类型的字段设置，包括字段组、属性列和保存设置"><figcaption><p><em>图示语言 · 英语</em> — 发票子类型的字段设置。</p></figcaption></figure>

## 布局构建器

选择 **布局构建器**，以便在文档验证屏幕上排列分组和字段。左侧列出元素；右侧可上传示例文档以供预览。检查结果，布局就绪后选择 **保存**。[布局构建器指南](../../../setup/document-types/layout-builder.md)介绍了元素、文档预览以及如何保存布局。

<figure><img src="../../../../.gitbook/assets/subtype-layout-en.png" alt="发票子类型的布局构建器，显示分组、预览上传和保存"><figcaption><p><em>图示语言 · 英语</em> — 添加示例文档之前的子类型布局。</p></figcaption></figure>

## 脚本

选择 **脚本**，查看此子类型的脚本。如果列表为空，请选择 **创建脚本** 或 **新建** 以开始创建。搜索功能以及 **全部**、**已启用** 和 **不活跃** 筛选器可帮助查找现有脚本。按照[创建和编辑脚本](script/creating-and-editing-scripts.md)中的说明创建脚本；在启用脚本进行处理之前，请先阅读[脚本激活与管理](script/script-activation-and-management.md)。

<figure><img src="../../../../.gitbook/assets/subtype-scripts-en.png" alt="发票子类型的空脚本列表，带有创建脚本按钮和状态筛选器"><figcaption><p><em>图示语言 · 英语</em> — 没有脚本的子类型显示空列表。</p></figcaption></figure>

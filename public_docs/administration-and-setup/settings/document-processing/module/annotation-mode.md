# 注释模式

注释模式让您在验证期间直接在文档上添加备注。在下载带注释的 PDF 之前，您可以编辑、移动或删除备注。您的管理员必须先为组织启用该功能。如果文档包含注释，这些注释会在**导出到 IDM** 时一并包含在内。

## 开启注释模式

管理员打开**设置 → 文档处理 → 模块 → Document Integration → Document Type**，并开启 **Annotation Mode**。如果您在验证期间看不到注释按钮，请让管理员检查此设置以及您的访问权限。

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224104758.jpg" alt="Document Type 部分，其中 Annotation Mode 已开启"><figcaption><p>设置 → 文档处理 → 模块 → Document Integration 下的 Document Type 卡片。此示例中 Annotation Mode 处于开启状态。</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
DocBits 注释模式教程：在验证中添加备注，并下载带注释或不带注释的文档
{% endembed %}

## 在验证期间添加备注

1. 在[验证界面](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md)中打开文档。
2. 选择右侧工具栏中的**对话气泡**。其提示文字为 **Activate annotation-mode**。再次选择它即可退出注释模式。
3. 在 PDF 中需要显示备注的位置拖动鼠标进行框选。所选区域旁边会出现一个小工具栏。
4. 选择**钢笔**以打开 **Create/Edit Annotation**。在 **Annotation-Text** 中输入备注。您可以选择字体和大小，使用**粗体**或*斜体*，并设置 **Text-Color**。**Cancel** 关闭对话框且不应用文本；**Save** 将其应用到所选注释。
5. 使用注释工具栏上的**磁盘**按钮保存您的更改。如果不再需要该注释，请使用**垃圾桶**按钮将其删除。

<div align="left"><figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105047.jpg" alt="验证工具栏中用于进入注释模式的对话气泡按钮"><figcaption><p>从验证工具栏进入注释模式。</p></figcaption></figure></div>

<div align="left"><figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105556.jpg" alt="注释工具栏：钢笔用于编辑，磁盘用于保存，垃圾桶用于删除"><figcaption><p>在 PDF 上选择区域后会出现该工具栏。</p></figcaption></figure></div>

<div align="left"><figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105351.jpg" alt="Create/Edit Annotation 对话框，包含字体、大小、粗体、斜体、文本颜色、文本框、Cancel 和 Save"><figcaption><p>在注释对话框中撰写并设置备注格式。</p></figcaption></figure></div>

## 管理已有备注

在注释模式下选择一条备注即可显示其工具栏。使用**钢笔**更改文本或格式，拖动所选备注即可移动它，或使用**垃圾桶**将其删除。您可以在同一份文档中创建多条注释。注释仅在启用注释模式时可见，保存后才会显示在 PDF 上。对话气泡按钮不会显示文档是否已有备注；请开启注释模式查看。

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105935.jpg" alt="发票上已保存的示例备注，下方有编辑、保存和删除按钮"><figcaption><p>已保存的备注在注释模式下仍显示在文档上。</p></figcaption></figure>

在[文档审批](../../global-settings/document-types/more-settings/approval/README.md)期间也可以使用注释，您可以在其中查看、添加和更改注释。关于通过 Infor IDM 输出，请参阅[导出到 IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)。

## 下载原始 PDF 或带注释的 PDF

在 **Dashboard** 上，打开文档的三点操作菜单。选择 **Download** 获取原始 PDF，或选择 **Download annotated PDF** 获取带有已保存备注的版本。保存注释后才会出现带注释的选项。该菜单还提供 **Validate**（打开验证界面）、**Assign to**（选择人员）、**Document flow**（查看[文档流程](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)）、**Restart**（重新处理文档）、**Document Logs**（查看活动）和 **Delete**（删除文档）。仅在您确实要更改或查看文档时才使用这些操作。所有条目及其条件和效果请参阅[行操作](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md)。

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224115302.jpg" alt="仪表板操作菜单：Download 用于原始 PDF，Download annotated PDF 用于带已保存备注的 PDF"><figcaption><p>在文档的操作菜单中选择您需要的 PDF 版本。</p></figcaption></figure>

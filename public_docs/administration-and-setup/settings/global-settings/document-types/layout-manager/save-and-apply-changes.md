# 保存和应用更改

在 Layout Builder 中所做的更改只有保存后才会生效。保存会将布局与该文档类型关联，新文档随即使用该布局。

## 保存更改

编辑好布局后，选择页眉右上角的**保存**，或按 **Ctrl+S**（Mac 上为 **Cmd+S**）。

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-zh.png" alt="Layout Builder 页眉：左侧为布局名称、文档类型和布局类型，右侧为图标按钮（自动生成模板、撤销、重做、编辑 JSON、复制 JSON、布局设置）以及灰色的保存按钮"><figcaption><p>布局未更改时页眉的样子：<strong>保存</strong>为灰色。</p></figcaption></figure>

工作过程中，页眉会显示更改的状态：

- 只要布局未发生更改，**保存**就是灰色的：没有任何内容需要保存。
- 一旦修改布局（包括重命名），就会出现**未保存的更改**。此时**保存**可用。

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-zh.png" alt="Layout Builder 页眉在图标按钮旁显示“未保存的更改”提示，保存按钮可用"><figcaption><p>布局尚未保存时会显示未保存的更改提示。</p></figcaption></figure>

保存成功后，该提示会被上次保存的时间取代。

**System default** 布局不能更改。其页眉显示“This is a system default layout and cannot be edited.”，并且没有**保存**按钮。请在 **Layouts** 选项卡中[克隆](README.md)该布局，并编辑副本。

### 保存前的检查

在存储布局之前，DocBits 会对其进行检查。如果存在问题，对话框会列出每个问题，选择某一项即可跳转到画布上的对应元素：

- 布局**没有名称**（每个布局都需要名称，请使用名称旁的铅笔图标重命名），
- 布局中某个**字段被重复使用**，
- 某个**分组为空**，
- 布局中的某个字段在文档类型的[字段设置](../fields/configuring-field-properties-1.md)中**已不存在**，例如因为它被重命名。

对于最后一种情况，对话框提供 **Remove missing fields** 和 **Remove missing fields (and save)**。两者都会将受影响的元素从布局中移除；之后您可以用新名称重新放置该字段。请在画布上修复其他问题，然后再次选择**保存**。字段名称被重复使用的布局也会被拒绝，并显示指明该字段的消息。

### 在有未保存更改时离开

如果在存在未保存更改的情况下离开 Layout Builder，DocBits 会询问**放弃更改？**。选择**取消**可留在页面上保存更改，选择**确定**则不保存直接离开。切换文档类型、布局类型，或者（在基于来源的构建器中）切换来源时，也会出现同样的提问。如果您关闭浏览器标签页，浏览器本身会发出警告。

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-zh.png" alt="提示确认在存在未保存更改时离开 Layout Builder 的对话框"><figcaption>存在未保存更改时离开所显示的确认提示。</figcaption></figure>

## 页眉中的其他操作

其他布局操作是**保存**旁边的独立图标按钮；将鼠标悬停在图标上即可看到其名称：

- **Undo** 和 **Redo**：在构建器中逐步撤销和重做您的编辑。**Ctrl+Z** 撤销，**Ctrl+Shift+Z**（或 **Ctrl+Y**）重做；在 Mac 上请使用 **Cmd** 代替 **Ctrl**。在文本框内，适用浏览器自带的撤销。
- **编辑 JSON**（在只读布局上为 **View JSON**）：以 JSON 形式显示或编辑原始布局定义。仅当您了解布局格式时才使用。
- **复制 JSON**：将布局定义复制到剪贴板。
- **布局设置**：打开布局的常规设置，见下文。
- **自动生成模板**：根据文档类型的字段自动生成布局。仅适用于 Field Validation 布局。
- **Apply Default layout to Origins** 和 **Use default template**：仅当该文档类型的 **Manage Layouts** 已关闭时才显示（基于来源的构建器，请参阅[来源布局](../../../../setup/document-types/origin-layouts.md)）。**Apply Default layout to Origins** 会将默认布局复制到您选择的来源的布局；**Use default template** 会在您确认后将当前布局重置为默认布局。两者都会替换您所看到的排列，因此请先检查文档类型和布局，或者先克隆该布局。

{% hint style="warning" %}
**自动生成模板**和 **Use default template** 会替换构建器中的排列。选择**保存**之前，请检查结果。
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-zh.png" alt="“布局设置”对话框，包含四个复选框：显示标签索引、自动生成标签索引、禁用提取和验证时间花费计数器"><figcaption><p><strong>布局设置</strong>对话框。</p></figcaption></figure>

### 布局设置

**布局设置**会打开一个小对话框，其中包含适用于整个布局的复选框：

- **Show Tab Index**：在构建器中的字段上显示 Tab 索引编号，以便检查 Tab 键顺序。它是编辑时的辅助显示。
- **Auto generate tab index**：自动按顺序为输入字段分配 Tab 索引。
- **Disable Extraction**：隐藏字段验证屏幕上灰色的提取确认框。
- **Validation time spent counter**：在验证视图中显示耗时计数器。

更改设置后，请记得选择**保存**。

## 应用更改

布局不会被复制到文档上。每次打开文档时，以及保存文档之后，DocBits 都会根据文档的当前值检查[选择规则](layout-selection-rules.md)，从而为该文档选择布局：

- 保存后，更新后的布局会被规则分配到它的每一份文档使用，新文档和已处理过的文档都一样。
- 若要更改文档获得的布局，请更改选择规则，而不是更改布局。

## 测试更改

保存后，打开一份该文档类型的文档，确认字段和分组按预期显示。如有缺失，请返回 Layout Builder 调整布局并重新保存。

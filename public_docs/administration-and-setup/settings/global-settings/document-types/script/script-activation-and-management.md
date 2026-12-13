# 启用和管理脚本

## 视频教程：管理脚本

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/zh.mp4" %}
管理文档类型的脚本
{% endembed %}

视频演示脚本列表的筛选与排序、启用与停用、复制、版本历史，以及需确认的删除。

管理员使用 **Scripts** 管理文档类型的处理规则。本指南说明在哪里找到脚本、如何启用或停用它们，以及如何安全地更改已发布的脚本。

## 查找脚本

**前提条件：**您的组织必须启用 **Document Script** 模块（否则不会显示 **Scripts** 链接），并且编辑器需要管理员账户。没有访问权限时，编辑器会显示 **No access** 卡片。

1. 打开 **设置 → 文档处理 → 文档类型**。
2. 在要管理的文档类型上，选择 **Scripts**。该页面列出该文档类型的脚本。您也可以从验证界面中的脚本图标打开该列表。
3. 按名称、文档类型、子文档类型或触发方式搜索，或使用带计数的 **All**、**Active** 和 **Inactive** 缩小列表范围。
4. 打开**筛选**弹出框，可按 **Document type**、**Trigger event** 和 **Modified from / to** 日期范围筛选。**Apply** 应用筛选，**Clear** 重置筛选。
5. 使用排序按钮选择排序方式：**Execution order**（默认）、**A-Z**、**Z-A**，以及按修改时间从新到旧或从旧到新。

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-zh.png" alt="脚本列表中已打开的筛选弹出框：触发事件、修改自、修改为、清除筛选条件和应用"><figcaption><p>筛选弹出框：触发事件和修改日期范围。“应用”应用筛选，“清除筛选条件”重置筛选。</p></figcaption></figure>

每张卡片显示脚本名称、以数字标签表示的执行顺序、触发方式、版本、创建者和最后修改者，以及状态。**Standard** 徽章标记 DocBits 提供的默认脚本：它是只读的，不能删除。铅笔图标打开编辑器；复制图标复制脚本（对话框会建议名称“<名称> (Copy)”）；垃圾桶图标在确认后删除脚本。**New** 打开新脚本的编辑器。当还没有任何脚本时，页面会显示 **No scripts yet** 和一个创建按钮。

### 同时处理多个脚本

选择多张卡片会显示选择栏。它对所有选中的脚本提供 **Activate**、**Deactivate**、**Copy** 和 **Delete**；删除会要求确认（“Delete Multiple Scripts?”），并跳过 **Standard** 脚本。栏中可见 **Export** 按钮，但导出功能尚不可用。

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-zh.png" alt="按执行顺序排序的脚本列表；每张卡片在名称旁显示带数字的执行顺序标签"><figcaption><p>每张卡片上的数字标签就是脚本的执行顺序。</p></figcaption></figure>

## 设置执行顺序

使用 **Execution order** 控制触发方式**相同**的脚本的顺序：数字小的先运行。触发方式不同的脚本按处理步骤的顺序运行（例如 **After Extraction** 先于 **Before Validation**），与其数字无关。触发方式为 **All** 的脚本在特定触发方式的脚本之后运行。

1. 在编辑器中打开脚本。
2. 在 **Execution order** 中输入从 0 起的整数。留空则保持 0。
3. 保存脚本。输入字母、小数或负数时，字段会显示错误提示，且不会保存任何内容。

如果修改了执行顺序后再启用某个版本，DocBits 会先保存脚本，只有保存成功后才会启用该版本。

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-editor-zh.png" alt="脚本编辑器，Execution order 字段位于触发方式选择器右侧"><figcaption><p>脚本编辑器中的执行顺序。</p></figcaption></figure>

## 启用或停用脚本

使用脚本卡片上的 **Active/Inactive** 开关。更改会立即保存；列表计数会更新以显示结果。停用的脚本仍可查看或编辑，但在文档处理期间不会运行。

**创建脚本后请检查状态。**保存新脚本后，请查看其卡片上的 **Active/Inactive** 开关，如果脚本只是草稿或测试示例，请将其切换为 **Inactive**。

## 更改现有脚本

1. 选择脚本卡片或其铅笔图标。已发布的版本是只读的，因此无法直接在其上输入。
2. 在 **Version History** 中，选择要更改的版本上的铅笔图标。这会基于该版本创建一个 **Draft**。
3. 编辑草稿并选择 **Save** 图标。保存前请检查名称、文档类型、触发方式和代码。
4. 在测试环境中通过处理具有代表性的文档来测试更改后的脚本（编辑器没有 **Test** 按钮）。准备好后，在 **Version History** 中选择该草稿的对勾图标，使该版本成为活动版本。启用另一个版本时，DocBits 会提示未保存的更改将丢失。
5. 返回 Scripts 列表，并检查卡片的 **Active/Inactive** 开关。Version History 中标记为 **ACTIVE** 的版本表示被选中的版本；卡片上的开关控制脚本是否运行。

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-published-version-en.png" alt="以只读方式显示的已发布脚本版本，并提示将其克隆为草稿"><figcaption><p><em>图示语言 · 英语</em> — 已发布的版本不能直接编辑。请使用 Version History 中的铅笔图标创建草稿。</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc157-script-editable-draft-en.png" alt="Version History 中可编辑的草稿，旁边是当前活动的脚本版本"><figcaption><p><em>图示语言 · 英语</em> — 在使其成为活动版本之前，请先保存并检查草稿。</p></figcaption></figure>

### 版本历史

**Show Version History** 会打开脚本所有版本的列表。每个版本显示其状态（**DRAFT**、**ACTIVE** 或 **APPROVED**）、用户以及以下操作；使用 **Load more** 可查看更早的版本。

* **Mark as Active**（对勾图标）：使该版本成为活动版本。
* **Restore Version**：恢复较早的版本。活动版本或已批准的版本不提供此操作。
* **Create Draft**（铅笔图标）：基于该版本创建可编辑的草稿。
* **Delete Draft**：删除草稿。仅对草稿提供，并且只有当脚本有多个版本时才提供。

当您将另一个版本设为活动版本时，DocBits 会提示未保存的更改将丢失。工具栏中的 **Undo Unsaved Changes** 会放弃您尚未保存的编辑。

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-zh.png" alt="脚本编辑器：名称、文档类型、触发方式和执行顺序、代码，以及已打开的版本历史面板，列出活动的版本 2 和已批准的版本 1"><figcaption><p>已发布脚本的编辑器：带有 Execution order 字段和版本历史面板。</p></figcaption></figure>

脚本示例和可用函数请参阅 [DocBits 中的脚本编写](scripting-in-docbits/README.md)。

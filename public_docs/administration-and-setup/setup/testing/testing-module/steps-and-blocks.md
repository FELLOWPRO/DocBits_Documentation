# 步骤和现成步骤块

本页说明如何在编辑器中构建模板（[模板](templates.md)）：步骤分组、步骤的
**Advanced** 设置、现成步骤块，以及测试如何将值从一个步骤传递到下一个步骤。

## 添加步骤

在模板编辑器中，选择 **+ Add step**。菜单 **What should happen next?** 会列出各个步骤。五个
基本步骤是 **Open page**、**Click**、**Enter something**、**Wait until something is visible** 和 **Check**。
四个**分组**包含更专用的步骤。选择一个分组即可查看其步骤：

| 分组 | 步骤 |
|---|---|
| **Table** | **Check table row**、**Click table row**、**Check count**。用于列表，例如 Dashboard 中的文档列表。 |
| **Page** | **Check page address**、**Reload page**（参见 [重新加载与继续](reload-and-resume.md)）、**Hover over element**。 |
| **Document** | **Wait for document status**：等待文档达到某个状态，例如 *Ready for validation*。 |
| **Values** | **Remember value**：保存页面中的文本，供后续步骤使用。 |

**Ready-made blocks** 一次添加多个步骤（见下文）。**More …** 提供更多步骤：选择选项、上传文件、按键、
切换开关以及截图（截图步骤会被浏览器内运行器跳过）。

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-zh.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Add step 菜单，包含 Table、Page、Document 和 Values 分组；Page 分组已展开</p></figcaption></figure>

要让步骤指向页面上的某个元素，请在列表中选择它，或使用 **Pick in app**
（[在应用中拾取元素](pick-in-app.md)）。

## 步骤的 Advanced 设置

每个步骤都有一行 **Advanced**。选择它即可打开该步骤的设置。折叠的行会显示你所
更改的内容，例如 *Advanced · 120 s* 或 *Advanced · Cleanup*。

| 设置 | 含义 |
|---|---|
| **Time limit (seconds)** | 该步骤允许花费的时间，最长 120 秒。留空则使用默认值 30 秒。等待文档的步骤有自己更长的时限。 |
| **Retries** | 步骤失败时 DocBits 重复该步骤的次数（0 到 3）。 |
| **Optional step (failure does not fail the test)** | 如果步骤失败，日志会将其显示为已跳过并附带错误，测试继续进行。 |
| **Continue on failure** | 仅适用于 **Check** 步骤：检查失败后测试继续运行，并在最后判定失败。与可选步骤不同，该失败会作为本次运行的偏差保持可见。 |
| **Section** | **Prepare**、**Check** 或 **Cleanup**。默认是 **Check**。 |

**Prepare** 步骤用于设置测试。**Check** 步骤就是测试本身。**Cleanup** 步骤用于清除测试留下的
内容，例如测试上传的文档。**即使测试失败，清理步骤也会运行**，超时情况下同样如此，并且
清理步骤失败绝不会改变测试结果。它们必须是模板的最后几个步骤；如果
普通步骤出现在清理步骤之后，编辑器会报告错误。如果你停止测试或关闭标签页，它们不会运行。
带有清理步骤的模板会保存为 schema 1.3（参见 [面向开发者](for-developers.md)）。

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-zh.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>步骤的 Advanced 设置：时间限制、重试次数、可选步骤和 Section，其中选中了 Cleanup</p></figcaption></figure>

**Continue on failure** 仅提供给 **Check** 步骤，例如 **Check field**。启用它后，失败的
检查既不会停止测试，也不会阻止回归模板中的下一个文件：日志会记录失败的值，
测试最终以失败结束。如果检查失败必须在该步骤停止测试，请保持关闭。

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>带有 <strong>Continue on failure</strong> 的 <strong>Wait for document status</strong> 步骤的 Advanced 设置。</p></figcaption></figure>

## 现成步骤块

选择 **+ Add step**，然后选择 **Ready-made blocks**。块会添加常见操作序列的步骤以及它所需的
参数。之后你可以更改每个步骤。

| 块 | 增加的内容 |
|---|---|
| **Upload a document** | 打开 Dashboard，打开上传对话框，选择测试文件并确认。 |
| **Check a document field** | 打开文档并将某个字段与预期值进行比较。 |
| **Check export status** | 打开文档并比较其状态。 |
| **Upload document and wait until processed** | 上传测试文件，记住新文档并等待其状态。 |
| **Find row in table** | 检查 Dashboard 列表是否存在具有指定发票编号的行，并打开它。 |
| **Remember value** | 记住页面中的文本，供后续步骤使用。 |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-zh.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Add step 菜单中的现成步骤块</p></figcaption></figure>

### Upload document and wait until processed

当后续步骤需要测试刚刚上传的文档时，使用此块。它会自行识别新文档，
而不是依靠列表的第一行，因此绝不会误选较旧的文档。然后它从
**Field value → Validation header** 读取 `document_id`，为状态检查记住该值，并等待
文档达到预期状态（默认 *Ready for validation*，最长 10 分钟；如果
文档获得 *Error* 状态，它会立即停止）。
它会添加输入值 **fixture**（测试文件）和 **expected_status**，并将整个测试的时间提高到至少 15 分钟。

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Upload document and wait until processed 块的步骤</p></figcaption></figure>

{% hint style="info" %}
**上传位置：** 如果你的组织有子组织，并且 Dashboard 显示所有子组织，上传
对话框通常会询问文档属于哪个子组织。测试无法回答该问题。当
测试在标签页中运行时，上传会直接发送到**对话框提供的第一个子组织**，不会询问。
在测试之外，一切不变。要上传到特定的子组织，请从该
子组织的视图启动测试。
{% endhint %}

### Find row in table

该块检查 Dashboard 列表是否存在具有指定发票编号（输入值 **row_value**）的行，
并打开它。要按其他列搜索，请在步骤中更改列和值。这两个步骤都属于
**Table** 分组；**Check count** 用于统计行数或任何其他元素。

## 记住一个值并在之后使用

测试经常需要一个仅在运行时才存在的值，例如它刚刚上传的文档的 ID。

1. 添加 **Remember value**（**Values** 分组）。选择值的来源：页面文本、页面
   地址（路径的一部分或查询参数）或表格行的单元格。在 **Remember as** 下输入名称，
   例如 `document_id`。对于绝不能出现在任何位置的值，请打开 **Treat as secret (never shown)**。
2. 在后续步骤中，选择记住的值而不是手动输入。该步骤会显示一个标签，例如
   *document_id · remembered*。在模板 JSON 中，它写作 `{{vars.document_id}}`。

一个步骤中可以使用两种类型的值：

| 类型 | 写法 | 来源 | 示例 |
|---|---|---|---|
| **Input** | `{{params.name}}` | 已保存的 [输入](inputs.md)：对于该输入的每次运行都是相同的。使用值旁边的参数按钮创建它。 | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | 同一次运行中较早的 **Remember value** 步骤。 | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-zh.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value 保存文档 ID；下一步等待该文档</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-zh.png" alt="A step that uses the input value fixture"><figcaption><p>使用输入值 fixture 的步骤</p></figcaption></figure>

记住的值仅存在于当前运行中，绝不会保存到模板或日志中。除非标记为机密，
记住的值在测试内的[页面重新加载](reload-and-resume.md)后仍会保留。

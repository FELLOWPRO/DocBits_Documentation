# 标准工作流

**Standard Workflow** 构建器是用于自动化文档处理的线性卡片式编辑器。一个 Workflow 由三组卡片组成——**When**（触发器）、**And**（附加条件）和 **Then**（要执行的操作）。当文档满足 When/And 条件时，Then 操作会自动运行。

## 创建并测试 Standard Workflow <a id="standard-workflow-tutorial"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4" %}

**视频：** 构建 Standard Workflow · 1:02 · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.vtt)

<details>

<summary>中文讲解要点</summary>

**新工作流程，标准** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4#t=0.25)

选择“新工作流程”，然后选择标准工作流。

**一张“当”卡启动它** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4#t=10.216)

给工作流命名。每个标准工作流只有一张 When 卡片，决定工作流何时启动。示例中的触发条件是文档类型为发票。

**和卡：必须全部成功** · [0:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4#t=22.416)

可以添加多张 And 卡片，也可以不添加。所有条件都必须满足，工作流才能继续。

**然后卡：按顺序执行** · [0:32](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4#t=32.816)

Then 卡片依次执行操作。示例把发票分配给用户。使用 Save Workflow 保存工作流，Save Template 用于保存模板。保存后请检查启用状态。

**标准 Workflow 的限制** · [0:43](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/zh.mp4#t=43.916)

如果需要在条件不满足时走另一条路径，请使用高级工作流。标准工作流会在条件不满足时停止。

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.mp4" %}

**视频:** 在标准 Workflow 中测试卡片 · 0:46 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**测试卡：一次一张卡** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.mp4#t=0.25)

在标准 Workflow 中，一次测试一张卡。打开卡片的菜单（这里是和卡），选择测试卡。搜索一个用来测试的文档。

**结果和卡片日志** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.mp4#t=10.916)

点击在文档上测试。这张发票已准备好验证，而不是待审批，所以条件未满足。卡片日志会说明原因。

**测试动作不会改变任何内容** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.mp4#t=20.783)

动作也可以测试。结果会显示卡片将会做什么，但文档不会被更改。

**一张卡、当前设置、不做更改** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/zh.mp4#t=31.416)

测试卡使用屏幕上的设置，保存之前也可以。它只测试一张卡，而不是整个 Workflow，所以不会显示下一张卡是否会运行。要一次测试整个流程，请使用 Advanced Workflow。

</details>

在真实的 DocBits 界面中创建一个完整的 Standard Workflow：匹配发票、检查其编号以及高于 1000 的金额、分配审核人并更改状态。保存该规则，运行三个测试场景，并确认文档的实际结果。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4" %}

[通过字幕观看](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.html) · [打开视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4) · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.vtt) · [转录文本](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.txt) · 3:41

<details>
<summary>章节与转录文本</summary>

| 章节 | 开始 |
| --- | --- |
| 此 Workflow 的作用 | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=0.1) |
| 命名 Workflow | [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=14.142) |
| When：文档类型 | [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=25.517) |
| And：发票编号 | [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=37.475) |
| And：金额高于 1000 | [0:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=51.767) |
| Then：分配审核人 | [1:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=64.767) |
| Then：更改状态 | [1:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=78.809) |
| 检查并保存 | [1:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=90.309) |
| 检查已保存的规则 | [1:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=106.6) |
| 准备测试场景 | [1:58](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=118.642) |
| 运行正向测试 | [2:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=138.934) |
| 测试边界值 | [2:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=156.642) |
| 测试另一个发票编号 | [2:53](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=173.559) |
| 检查文档结果 | [3:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=190.434) |
| 启用已测试的规则 | [3:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/zh.mp4#t=206.684) |

**此 Workflow 的作用**

好的，我要为一张培训用的发票构建一个完整的 Standard Workflow。金额高于一千时，它应交给审核人并等待审批。我使用一个专用的发票编号，这样该示例就不会选中其他文档。

**命名 Workflow**

在 Workflow List 中，我点击 New Workflow。在添加卡片之前，我先给这个 Workflow 起一个清晰的名称。该组织会直接打开 Standard 构建器。

**When：文档类型**

在 When 下，我打开卡片库并选择文档类型卡片。我将运算符设置为 Is，并选择 Invoice。这定义了该规则所检查的文档类型。

**And：发票编号**

在 And 下，我添加一个文档字段条件。我选择 invoice_id，选择 Equals，并输入我们的培训发票编号。这个额外条件使演示只限于预期的那张发票。

**And：金额高于 1000**

我为 total_amount 添加另一个 And 条件。我选择 Greater Than，并输入一千。恰好等于一千不满足此条件。我使用与培训文档相匹配的金额和货币。

**Then：分配审核人**

在 Then 下，我选择 Assign document to User。我选择 Docs User A2，即我们的文档测试审核人。此操作会分配文档，但不会创建电子邮件通知。

**Then：更改状态**

我添加第二个操作，将状态更改为 Pending Approval。我将 Trigger Workflows 设置为 false。当自身操作更改状态时，此示例不需要再运行另一个 Workflow。

**检查并保存**

保存之前，我再次通读整条规则。发票、确切的培训编号以及高于一千的金额必须同时匹配。之后，两个操作会按显示的顺序运行。我点击 Save Workflow 并检查确认信息。

**检查已保存的规则**

回到列表后，我确认已保存的 Workflow 存在，并检查其激活状态。保存操作本身就可能已启用某个 Workflow。在准备测试期间，我停用这条培训规则。

**准备测试场景**

在 Test Manager 中，我添加一个场景并选择我们已保存的 Workflow。我输入一个清晰的场景名称，并上传输入 JSON 文件和预期结果 JSON 文件。输入内容包含我们的发票编号、金额一千七百八十五和 Ready for validation。预期的状态是 Pending Approval。

**运行正向测试**

我发送该场景，然后从其菜单中选择 Run Test。我重新打开列表以加载已保存的结果。Pass 会检查预期的文档状态。此沙箱的卡片详情面板无法可靠地显示各条单独的消息，因此我还会核对实际文档。

**测试边界值**

接下来我测试恰好一千的情况。发票编号和文档类型仍然匹配，但 Greater Than 必须为假。在此测试数据中，预期状态保持为 Ready for validation。我保存并运行这个单独的场景，然后检查其结果。

**测试另一个发票编号**

我再添加一个场景，使用不同的发票编号和高于一千的金额。仅凭金额不应触发这些操作。我保存并运行该场景，并将原始状态作为其预期结果。这些反向用例用于检查规则的边界。

**检查文档结果**

在 Dashboard 上，我找到我们的培训文档。它的实际状态是 Pending Approval，并且已分配给 Docs User A2。这证实了两个操作可见的结果。此更改是由手动测试引起的；它并不能证明自动处理正常。

**启用已测试的规则**

回到 Workflow List，我启用已测试的规则并检查其开关已打开。启用应出现在检查条件、接收人和测试结果之后。在演示该控件之后，我再次关闭这条培训规则。

</details>

## 如何访问

打开 **Workflow Dashboard → Workflow List**，然后点击 **New Workflow** 创建新的 Standard Workflow，或点击现有的 Workflow 进行编辑。

<figure><img src="../../../.gitbook/assets/prior-u033-zh.png" alt="在工作流列表中搜索现有规则，或选择“新工作流程”。"><figcaption><p>在工作流列表中搜索现有规则，或选择“新工作流程”。</p></figcaption></figure>

## When / And / Then 模型

<figure><img src="../../../.gitbook/assets/workflow_designer_cards.png" alt="Standard Workflow canvas with When, And and Then cards"><figcaption><p>Standard Workflow 画布。此示例对子组织中的发票触发，并将它们分配给某个用户。</p></figcaption></figure>

* **When** — 启动 Workflow 的触发器（例如 _Document type is Invoice_）。
* **And** — 还必须为真的附加条件（例如 _Document is part of sub-organization_）。留空则该 Workflow 在 When 卡片每次匹配时运行。
* **Then** — 要执行的操作（例如 _将文档分配给该用户_、创建任务、调用 API、发送电子邮件）。

## 添加卡片

点击 **Add Card** 打开卡片库。以下示例展示了三个分组的用法。

* **When** — 先选择触发事件，例如文档状态发生变化。
* **And** — 添加筛选条件，例如发票总金额大于 500。
* **Then** — 选择符合条件后执行的操作，例如创建审核任务。

使用 **Save Workflow** 保存，或使用 **Save Template** 将布局保存为可复用的模板。

## Workflow Templates

Workflow 工具栏中的 **Templates** 按钮会打开 **Workflow Templates** 库，你可以在其中管理组织内已保存的模板：

<figure><img src="../../../.gitbook/assets/workflow_templates_dialog.png" alt="Workflow Templates dialog listing templates with Name, Updated By, Last Modified On and Actions columns, with the Show default Templates option enabled"><figcaption><p><strong>Workflow Templates</strong> 对话框——已保存的模板，以及在启用 <strong>Show default Templates</strong> 时显示的内置默认模板。</p></figcaption></figure>

* 列表会显示每个模板的 **Name**、**Updated By** 和 **Last Modified On**。
* 打开 **Show default Templates**，可将内置默认模板包含在列表中。
* 使用该行的 **Actions** 菜单可 **Duplicate** 模板，或 **Delete** 已保存的模板——内置默认模板无法删除。
* 点击某个模板行，可在 **Template Designer** 中打开它；它使用与 Standard Workflow 设计器相同的 When/And/Then 画布。使用 **Save Template** 保存你的更改。
* 要从模板开始新建 Workflow，请在设计器中打开该模板，调整卡片，然后使用 **Save Workflow** 将其保存为 Workflow。

## 后续步骤

* 在 **Cards** 章节中查看每张卡片的作用。
* 使用 **Workflow Pattern Guides** 将卡片组合成经过验证的解决方案。
* 对于包含并行路径（Wait ALL / Wait ANY / OR）的分支流程，请使用 **Advanced Workflow** 构建器。

**相关指南** · [我的工作流何时运行？](../workflow-learning-path/workflow-execution-model.md) · [系统诊断工作流问题](../workflow-learning-path/workflow-troubleshooting.md)

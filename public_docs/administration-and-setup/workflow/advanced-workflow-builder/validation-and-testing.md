---
description: "验证结构，选择文档或自定义测试输入，查看节点结果并保留回归场景。"
---

# 验证与测试

## 视频：变量、测试与激活

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/zh.mp4" %}

[打开视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/zh.mp4) · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/zh.vtt) · 1:50

<details>
<summary>转录文本</summary>

使用大括号图标打开 Variables。选择 Text、Number、Yes or No 或 Document。Search 会查找变量名称。Document 变量存储由专用 Workflow 操作设置的引用。此表单不接受文档值。

选择一个唯一的名称、类型和初始值。创建、编辑和删除变量会立即对组织持久生效。其他 Workflow 可以共享这些值。保存或丢弃画布都无法撤销变量更改。

选择 Validate。在画布上方查看错误和警告。点击一条消息以聚焦其节点。检查操作、入口连接、句柄、循环和汇合。结构验证并不能证明运行时数据是正确的。

工具栏的播放按钮会打开 Select Test Document。选择一个文档、Custom Data，或对独立卡片使用 Test Without Document。Start play 会直接运行。测试使用当前画布，包括未保存的编辑，并模拟破坏性操作。

准备高于、低于和正好等于一千的单独测试，以及缺失数据的情况。运行后，检查节点消息和时长：绿色为成功，橙色为假，红色为错误，灰色为跳过。修复后重新测试；对于可重复的场景，使用 Test Manager。

自动保存在更改后大约每三十秒保留一份浏览器本地草稿。请显式保存到服务器。首次保存之前，激活开关不可用。在期望自动执行之前，请在 Workflow List 中检查启用状态。

</details>

[观看全部五章](videos.md)

**Validate** 检查图结构。**Test** 使用特定输入评估当前的图。一张有效的图或一个绿色的测试并不能证明所有生产场景都被覆盖。

## 验证

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.mp4" %}

**Video:** 验证一个 Workflow · 0:44 · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.vtt)

<details>

<summary>中文讲解要点</summary>

**验证检查 Workflow 的结构** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.mp4#t=0.25)

保存前，单击工具栏中的 Validate 检查触发卡片、节点连接和工作流结构。

**点击消息找到卡片** · [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.mp4#t=14.083)

单击提示跳转到相应卡片。示例中的分配卡片没有连接，无法执行，请先连接卡片。

**没有消息：Workflow 有效** · [0:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.mp4#t=22.916)

再次验证。解决所有提示后再保存。

**先验证，再测试** · [0:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.mp4#t=28.816)

保存时也会检查结构，但存在问题的工作流仍可能被保存。验证不会检查实际数据或卡片中的业务配置，请另行测试。

</details>

使用 **check-circle** 按钮或 **Cmd/Ctrl + Shift + V**。错误和警告显示在画布上方。点击带有节点引用的消息以聚焦该节点。

| 检查项 | 修正 |
| --- | --- |
| 入口 | 包含并连接 Start 或 When。入口节点不能作为目标。 |
| 操作 | 至少包含一个 Then。 |
| 连接 | 使用受支持的输出句柄和有效的目标输入。 |
| 循环 | 移除自连接和闭环。 |
| 汇合 | Wait ALL/ANY 至少需要两个输入；OR 需要两个不同的源。 |
| 未使用的节点 | 重新连接或移除孤立的处理节点。Notes 不需要连接。 |
| 现有 Delay | 正数时长，不超过 86,400 秒。 |
| 卡片 | 解决缺失卡片和版本兼容性警告。 |

警告可能标记出可疑的设计，例如来自同一个源的多个结果句柄指向同一个目标。请审视其含义；这并不等于测试成功。

验证无法可靠地确定每个版本专属卡片的字段都包含正确的运行时数据。请配置可见字段并测试真实输入。运行时测试可以发现结构检查无法检测到的缺失数据。

## 选择测试输入

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4" %}

**Video:** 测试一个 Workflow · 1:28 · [字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.vtt)

<details>

<summary>中文讲解要点</summary>

**启用之前先测试** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=0.25)

启用前先测试。测试使用画布上的当前配置，包括尚未保存的更改。

**测试整个 Workflow** · [0:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=12.683)

单击工具栏中的 Test Workflow，测试整个工作流。

**选择测试文档** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=20.283)

按文档名称搜索并选择测试文档。无需文档的工作流也可以直接测试。

**在画布上查看结果** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=31.55)

观察执行路径。示例发票并非待批准状态，因此 And 卡片的条件不满足，测试沿橙色路径继续。

**每张卡片的详情** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=46.95)

打开 Details 查看每张卡片的结果和消息。修改后使用 Re-test 重新测试。

**测试单张卡片** · [0:54](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=54.383)

将鼠标移到卡片上并单击播放按钮，或右键选择 Test from this node，从该节点开始测试。

**悬停徽标查看细节** · [1:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=66.75)

这时只有该卡片和后续卡片会运行。将鼠标移到标记上查看结果，修改后再次测试。

**颜色的含义** · [1:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/zh.mp4#t=78.15)

绿色表示成功，橙色表示条件不满足，红色表示错误。未运行的卡片会变淡并显示灰色标记。

</details>

点击工具栏上的播放按钮或按 **Cmd/Ctrl + Shift + T**，打开**选择测试文档**窗口。

<figure><img src="../../../.gitbook/assets/advanced_workflows_test_picker-zh.png" alt="选择测试文档窗口中的搜索框和无文件测试按钮"><figcaption><p>输入至少两个字符，选择文档后点击“测试”。仅当卡片无需读取文档字段时，才使用“无文件测试”。</p></figcaption></figure>

| 选项 | 操作 | 适用场景 |
| --- | --- | --- |
| **搜索文档** | 搜索并选择已有文档，然后点击“测试”。 | 核对卡片读取的文档字段和执行路径。 |
| **自定义数据** | 按文档的数据结构输入完整的 JSON，然后点击“测试”。 | 保留其他字段，仅修改要验证的值。 |
| **无文件测试** | 无需选择文档，直接运行。 | 检查不依赖文档的卡片和分支。 |

<figure><img src="../../../.gitbook/assets/advanced_workflows_custom_data-zh.png" alt="自定义数据选项卡中的 JSON 输入框"><figcaption><p>框内的英文注释只是占位提示。请输入包含布局信息的完整文档数据，确保 JSON 格式有效。</p></figcaption></figure>

**边界值测试** — 保留测试文档的数据结构，仅修改要验证的字段。例如对“大于 500”的条件，分别使用 499、500 和 501，仅当金额为 501 时条件才成立。再删除金额字段，检查工作流如何处理缺失值。

点击 **Start** 节点上的播放按钮会直接运行测试，不打开选择器。节点上的 **Test from here** 从该点开始。必需的下游上下文仍必须存在。部分测试不会验证被省略的触发器和上游检查。

部分测试之后，请从完整的入口点重新运行该场景，尤其是当它包含汇合节点时。从图中途开始的测试，其已完成的前驱集合可能与真实的文档事件不同。

测试使用**当前画布**，包括未保存的编辑。测试模式模拟破坏性操作并跳过实际延迟。模拟的 Export、电子邮件或任务并不能证明生产集成已完成。

## 阅读结果

查看画布上的摘要和每个节点的结果指示器。打开结果详情以查看每个节点的消息和时长。结果对话框在可用时提供 **View in Designer**、**Re-test** 和 **Close**。

| 结果 | 含义 | 检查 |
| --- | --- | --- |
| **Green — Success** | 节点成功完成。 | 预期的操作和路由。 |
| **Orange — Failed Condition** | 评估的条件为假。 | 橙色替代路径和输入值。 |
| **Red — Error** | 评估或操作失败。 | 确切的节点消息和必需数据。 |
| **Gray — Skipped** | 节点未运行。 | 前置结果、入口和分支。 |

条件为假可能导致预期的替代路径，并使 Workflow 成功。成功的错误处理器可以与整体错误并存。请同时阅读单个节点和整体徽标。

整体测试时长可能包含设置和文档加载。每个节点的时长描述各个操作；这些测量值不必须精确相加。

## 可重复的测试

使用 [Test Manager](../test-manager.md) 保存回归场景。请覆盖：

- 真、假和错误结果。
- 精确的金额/日期/容差边界。
- 缺失数据和意外的文档类型。
- 所有汇合输入都匹配、只有一个匹配以及都不匹配。
- 每个相关的事件入口和预期的下游操作。

对修正和替代方案重新测试。然后 **Save**，在 Workflow List 中检查启用状态，并在 [Workflow Logs](../workflow-logs.md) 中查看新的真实运行。

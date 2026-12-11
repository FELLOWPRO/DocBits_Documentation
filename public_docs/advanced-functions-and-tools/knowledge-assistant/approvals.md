# 审批与权限等级

DocBits 助手能做的不止回答。它可以创建智能体、设置自动化或填写表单。在修改任何内容之前，它会先询问您，除非您另行选择。本页说明三个权限等级，以及如何批准或拒绝一项修改。

助手以您的身份操作。它能看到和修改的范围，与您在空间中的角色所允许的完全一致。权限等级只会在此基础上进一步收紧，不会放宽。

## 三个权限等级

| 等级 | 助手的行为 |
| --- | --- |
| **只读** | 只查看，从不修改。 |
| **修改前确认** | 每次修改或删除之前都先询问您。 |
| **自动执行** | 直接进行可恢复的修改。删除之前仍会询问。 |

## 选择您的等级

1. 打开 **Company Brain** → **设置**，停留在 **My settings**。
2. 打开选项卡 **Assistant**。
3. 在**个人偏好**下选择**权限等级**。

您也可以在助手输入框下方随时切换等级。

<figure><img src="../../.gitbook/assets/cb-access-level-zh.png" alt="Company Brain 设置，选项卡 Assistant，My settings：提示助手只能做您本人有权限做的事，以及权限等级的选项：只读、修改前确认和自动执行"><figcaption><p>设置、Assistant 下的权限等级。在此示例中，工作空间管理员将其限制为“修改前确认”，因此无法选择“自动执行”。</p></figcaption></figure>

同一页面还可以选择助手从哪里打开（**入口位置**：**页面右侧**或**仅命令面板**）以及它的**打开方式**（**固定在右侧**或**悬浮**）。命令面板可随时打开助手。

### 管理员设定的上限

工作空间管理员在同一页面的**空间设置**下设定成员可选择的**最高权限等级**。如果管理员将其限制为“修改前确认”，则无法选择**自动执行**，页面会对此作出说明。上限为**只读**时，助手不会在工作空间中做任何修改。管理员还可以为助手设置一个所有成员都能看到的名称（**助手名称**）。

## 批准或拒绝修改

在**修改前确认**等级下，一项修改会暂停，聊天中会显示一张标题为 **Approval** 或 **Needs your review** 的审批卡片。卡片会写明助手想做什么以及相关参数。

* **Approve & run** 执行该修改。
* **Reject** 放弃该修改。
* **Allow this for the rest of the conversation** 在当前对话中批准同类修改。

多个未处理的请求会依次显示在一个带有 **Previous** 和 **Next** 的栏中。无人应答的请求会在后台等待，您可以稍后再答复。

## 自动化中的审批

自动化在无人在场时运行，因此无法提问。在**修改前确认**等级下，每项修改都会暂停运行并通知您（“Automation needs approval”）。在**自动执行**等级下，可恢复的修改直接运行，删除和类似操作仍会暂停运行。在**只读**等级下，自动化只读取。

* 字段 **Approval wait** 限制运行最多等待多久。等待超过该时间的运行会失败。
* **Standing approvals** 列出您为之后的运行所允许的调用。每一项只涵盖特定资源。当自动化的智能体设置、您的角色或权限上限发生变化、授权到期或长期未使用时，它们会失效。始终需要审批的工具不会出现在这里。

请参阅[自动化](automations.md)。

## 审批不涵盖什么

审批控制的是助手所做的修改，它不检查答案是否正确。在依据答案采取行动之前，请打开每个答案的来源。请参阅[带来源的聊天](chat-with-sources.md)。

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->

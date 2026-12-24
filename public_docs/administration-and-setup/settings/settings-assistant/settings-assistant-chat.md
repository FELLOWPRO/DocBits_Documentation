# Settings Assistant：聊天可以做什么

[Settings Assistant](README.md) 的聊天功能可以回答有关您设置的问题，在导入停止工作时向您发出警告，并在您确认后为您更改设置。当您知道自己想做**什么**但不知道设置**在哪里**，或者想知道某件事**为什么**没有发生时，它可以让您免于在“设置”菜单中搜索。

{% hint style="warning" %}
该助手可以更改您正式组织的设置，包括关闭文档类型以及删除字段或导入连接。它从不自行更改任何内容：您始终会先看到预览并进行确认。请仔细阅读预览，尤其是**当前 → 建议**的值。参见[安全地更改设置](#changing-settings-safely)。
{% endhint %}

## 它可以做什么

| 您想要…… | 示例 | 您得到什么 |
|---|---|---|
| 查找设置 | “电子邮件导入设置在哪里？” | 路径（例如 Settings / Import）以及一个 **Open setting** 按钮，可跳转到该设置并将其高亮显示 |
| 了解设置 | “如何启用条形码检测？” | 对每个匹配设置的简短说明：何时开启，何时保持关闭 |
| 检查您的配置 | “为什么 PO 匹配没有启用？” | 您组织中每个相关设置的当前值（**Current: On** 或 **Current: Off**），以及哪一项阻碍了您 |
| 发现故障的导入 | 面板顶部的红色卡片 | 哪个邮箱或 FTP 连接失败、失败次数以及可能的原因 |
| 安全地更改设置 | 发现卡片中对故障邮箱的 **Switch off** | 更改的预览。在您确认之前不会保存任何内容。 |
| 了解某个页面 | **Watch video explanation** | 针对您当前所在页面的简短视频（仅限部分页面） |

## 提问

在底部的字段（“Ask a question about your settings…”）中输入问题并按 **Enter**。助手会显示它正在做什么（“Reading configuration…”、“Searching documentation…”、“Writing answer…”），您可以随时使用 **Stop** 停止它。

当您在设置页面上打开面板时，它会针对**该页面**问候您，并提供三个与之匹配的问题。点击某个问题，它会立即发送。在对话过程中，标签 **Help with this page** 会保留在底部，并询问“What can I configure on this page?”。

| 页面 | 示例问题 |
|---|---|
| Company Information | “如何更改公司地址？”“在哪里上传我们的徽标？”“我们的组织注册了哪些域名？” |
| Import | “我们是否启用了电子邮件导入？”“我们应将文档发送到哪个电子邮件地址？”“如何设置 FTP 或 SFTP 导入？” |
| Classify & Extract | “提取使用哪个 AI 模型？”“我们是否启用了按条形码拆分文档？”“我能为某个供应商使用不同的 AI 模型吗？” |
| Users | “如何邀请新用户？”“如何将用户设为管理员？”“如何停用用户？” |
| Settings overview | “如何启用条形码检测？”“为什么 PO 匹配没有启用？”“电子邮件导入设置在哪里？” |

### 选择专家

问题字段旁的按钮在选择专家之前显示 **Automatic**。点击它会打开 **Choose an expert**：

| 专家 | 覆盖内容 |
|---|---|
| Automatic | 根据您的问题 |
| DocBits Table Expert | 行、列和训练 |
| PO-Matching | 采购订单和收货 |
| Export | 错误、映射和 Infor IDM |
| Touchless & readiness | 减少手动步骤 |
| Rules & scripts | 设计和测试验证 |
| Document types & fields | 识别、布局和必填字段 |

如果您已经知道所问的领域，请选择专家；使用 **Automatic** 时，助手会根据您的问题自行决定。选定专家且对话为空时，面板会为该专家提供一个建议问题。在您切回 **Automatic** 或开始新对话之前，该专家会一直用于您发送的问题。答案生成期间，选择器不可用。

### 示例：查找设置

您问 **“如何更改公司地址？”**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address.png" alt="助手回答公司地址的路径，并给出 Open setting 按钮（英文界面）"><figcaption><p>回答指出了位置；卡片给出确切的路径和一个 <strong>Open setting</strong> 按钮。</p></figcaption></figure>

点击 **Open setting**：DocBits 会打开该页面，滚动到该设置并将其高亮显示几秒钟。

### 示例：了解有多个名称的设置

您问 **“如何启用条形码检测？”**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode.png" alt="助手解释三个条形码设置以及何时启用每一个（英文界面）"><figcaption><p>当一个词对应多个设置时，助手会逐一列出，并附上 <strong>Enable when</strong> 和 <strong>Leave off when</strong>。</p></figcaption></figure>

“条形码检测”可能指三个不同的设置，因此助手会询问 _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ 并逐一解释：

* **QR Code Extraction**：在处理过程中自动读取受支持的条形码和二维码。当您的文档带有有用的代码时启用它。
* **Barcode Assignment**：让审核人员在验证期间手动将解码后的条形码值分配给字段。它需要先由提取功能检测到代码，并且不会使处理实现无接触。
* **Split Document on Barcode**：在分隔页处将一个上传的文件拆分为多个独立的文档。仅当分隔码可靠时才使用它。

### 示例：找出某件事为什么没有发生

您问 **“为什么 PO 匹配没有启用？”**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching.png" alt="助手显示每个 PO 匹配设置的当前值（英文界面）"><figcaption><p>对于“为什么”类问题，助手会读取您的配置，并显示每个设置及其 <strong>Current</strong> 值。</p></figcaption></figure>

在此示例中，四种文档类型的 PO Matching 均为 **On**，而设置 **Auto export if PO matched 100%** 为 **Off**，因此自动匹配和导出不会运行。每张卡片都显示 **Current: On / Off** 和一个 **Open setting** 按钮，因此您可以立即修复。有关匹配规则和容差，请参阅[采购订单匹配规则](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md)。要了解某个供应商的文档为何无法匹配，请打开 [Touchless Intelligence：PO 匹配诊断](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md)。

### 示例：自定义验证规则

在 **Settings → Document Types → Custom Validation Rules** 上，面板会针对该页面建议问题，例如 **Which validation rules exist for this document type?** 和 **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules.png" alt="自定义验证规则页面（英文界面）：中间为规则列表，右侧为带有三个建议问题的 Settings Assistant"><figcaption><p><strong>Custom Validation Rules</strong> 页面，右侧为助手。</p></figcaption></figure>

请在此使用助手来查找正确的设置并了解规则的作用。要创建或更改规则，请在页面本身上操作：参见[自定义验证规则](../global-settings/document-types/custom-validation-rules.md)和[复制自定义验证规则](../global-settings/document-types/duplicate-a-custom-validation-rule.md)。不要混淆 **Custom Validation Rules**（文档类型字段的规则）与 **E-Invoice Validation**（对 XRechnung、ZUGFeRD 和 Factur-X 文件的检查）。

### 回答中的链接和截图

* 回答可以包含 **View documentation** 链接。它们只指向 docs.docbits.com，并在新标签页中打开。当您的环境提供文档搜索时才会出现。
* 回答可以显示来自文档的**截图**。点击缩略图可将其放大。
* **Copy answer**（回答旁边的小复制图标）会复制文本。

如果问题超出了设置范围，或者助手在其拥有的 DocBits 信息中找不到相关内容，它会明确说明（_I can't find anything about … in the DocBits information available here_），并链接到最接近的页面。它不会猜测。

## 发现：助手向您发出警告

当您的设置中有某项功能停止工作时，面板顶部会出现一张**红色卡片**。您不必提问。每当您打开面板以及返回浏览器标签页时，助手都会重新检查。

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded.png" alt="展开的发现卡片：一个邮箱在三次失败尝试后被关闭（英文界面）"><figcaption><p>展开的发现：邮箱、其状态（<strong>Switched off</strong>）、失败尝试次数和原因。</p></figcaption></figure>

目前有两项检查：

| 检查 | 卡片标题 | 统计内容 |
|---|---|---|
| 电子邮件导入 | “Email import: 1 mailbox affected” | 登录失败的邮箱 |
| FTP 导入 | “FTP import: 2 connections affected” | 连接或登录尝试失败的连接 |

每张卡片都有三个按钮：

* **Show errors**（然后是 **Hide**）最多列出十个受影响的邮箱或连接，以及状态（**Switched off** 或 **Retrying**）、失败尝试次数和原因。
* **Open import settings** 打开 **Settings → Import**。
* **Help me fix this** 启动一个聊天，助手会在其中引导您了解原因。

摘要行告诉您问题有多严重：_Switched off: nothing is being imported from here._ 表示没有任何内容到达；_Still being retried, but imports are probably failing._ 表示 DocBits 仍在尝试，但登录不起作用；两者混合时显示为，例如，_1 switched off, 2 still being retried._

### 您可能看到的原因

| 显示的原因 | 处理方法 |
|---|---|
| 登录被策略阻止（例如基本身份验证已禁用，或需要应用密码/MFA） | 向您的邮件管理员索取应用密码，或将邮箱切换为现代身份验证 |
| 登录被拒绝（请检查用户名和密码） | 密码已更改。请在导入设置中输入新密码 |
| 找不到邮箱或路径 | 邮箱已被重命名或删除。请检查地址或文件夹 |
| 无法连接到服务器 | 检查服务器名称和您的防火墙 |
| 连接超时 | 服务器较慢或被阻止。请稍后再试 |
| 证书或 TLS 连接失败 | 检查加密设置和服务器证书 |
| 无法确定原因 | 打开导入设置并测试连接 |

### 关闭或删除故障连接

在展开的行上，您可以使用 **Switch off**（仅在连接处于开启状态时显示）或 **Delete**。两者都会先要求确认。**Switch off** 之后，会出现一条带有 **Undo** 按钮的结果行。**Delete 是永久性的**：_It is removed permanently and cannot be undone_，结果行没有 **Undo**。如果在此期间其他人更改了该邮箱，您会看到 _This mailbox was changed in the meantime. Please check it and try again._，并且不会更改任何内容。

## 安全地更改设置 <a href="#changing-settings-safely" id="changing-settings-safely"></a>

助手从不自行更改任何内容。每次更改都遵循相同的步骤：

1. **预览**：您会看到设置、其范围（**Organization**）以及**当前 → 建议**的值。此时尚未保存任何内容。
2. **您的确认**：您点击 **Confirm**（或 **Yes**）。只有组织管理员才能这样做。
3. **结果行**：聊天显示 **Changed: (setting) → (value)**。
4. **撤销**：对于可以撤销的更改，带有倒计时的按钮（例如“14 min left”）允许您在 15 分钟内撤回。该更改也会记录在日志中。

如果该值在您打开对话框之后发生了变化，您会看到 _This setting changed since you opened this dialog. Preview it again._，并且不会应用任何内容。

**示例（仅作说明）。** **Auto export if PO matched 100%** 的建议卡片在 **Open setting** 旁边显示一个 **Apply** 按钮。您点击 **Apply**；对话框 **Apply this change?** 显示 _Current: Off → Proposed: On_；您点击 **Confirm**；随后出现 **Setting updated.** 以及一个 **Undo** 按钮。没有 **Apply** 按钮的卡片仅用于导航：请使用 **Open setting** 并自行更改该值。

### 助手可以更改什么

| 更改 | 示例请求（仅作说明） |
|---|---|
| 单个组织设置（建议上的 **Apply**） | “开启自动 PO 匹配和导出” |
| 开启或关闭文档类型 | “停用文档类型 Delivery Note” |
| 重命名访问组 | “将组 Buyers 重命名为 Purchasing” |
| 查找字段的搜索模式（Auto 或 Manual） | “手动搜索供应商，而不是自动搜索” |
| 删除字段 | “删除字段 Cost Center” |
| 从目录创建未激活的验证规则 | 打开 **Custom Validation Rules** 并描述该检查 |
| 创建未激活的转换规则 | “创建一条从供应商增值税号中删除连字符的规则” |
| 关闭或删除导入连接 | 使用发现卡片中的按钮 |

关闭文档类型、删除字段和删除导入连接会影响正在运行的处理。请反复检查预览。删除导入连接无法撤销，对于其他更改，也不要假定会提供 **Undo**。

### 规则草稿

如果您请求一条**转换规则**，助手会先显示 **Rule preview**：规则名称和一句通俗的话（“Remove dashes from the supplier VAT number”）、目标（头部字段、表格的列、表格的行、文档属性），以及在示例文档上的测试，例如 **Applies to 4 of 5 samples**（数字仅为示例），每个文档标记为 **Applies**、**Does not apply** 或 **Applies, no change**。

使用 **Create rule** 保存它。规则创建后处于**未激活**状态：请在检查之后自行激活。您可以在 15 分钟内撤销该创建；之后，请在规则列表中删除该规则。

## 分步指南

对于较大的任务，助手会逐步引导您：

* [挽救失败的导出](rescue-failed-exports.md)：`/export`
* [逐步上线](go-live-step-by-step.md)：`/golive`
* [改进供应商](improve-a-supplier.md)：`/suppliers`
* [将设置转移到另一个组织](bring-settings-to-another-organisation.md)：`/transport`
* [为什么我无法查看或更改单据？](ask-for-document-access.md)：适用于所有用户，在仪表板和单据中使用

## 视频讲解

在选定的页面上（目前为 **Layouts**、**Users** 和 **Sub-Organizations**），助手提供 **Watch video explanation**。视频在面板中播放，带有字幕和文字稿（**Show transcript**），并且在存在相应版本时使用您的语言。

## 限制和消息

一个问题最多可包含 4000 个字符，一次对话会在您的浏览器中保留最近 50 轮，并且通过助手每小时最多可创建 10 条规则。

| 消息 | 含义 |
|---|---|
| Too many requests. Please wait a moment. | 您在短时间内发送了很多问题。稍等片刻后，**Retry** 会变为可用。 |
| Available to administrators only. | 您的账户不是组织管理员。 |
| The assistant is temporarily unavailable. | 请在几分钟后重试。 |
| The assistant is taking too long to respond. | 回答没有及时开始。点击 **Retry**。 |
| Something went wrong. Please try again. | 一般性错误。可以复制 **Error ID** 提供给支持团队。 |
| The assistant is being set up | 该功能在您的环境中尚不可用。 |
| You've switched organizations — this response no longer applies here. | 在回答或更改尚未完成时，您切换了组织。 |

## 提示

* 一次只问**一件事**。“电子邮件导入在哪里，它是否已开启？”拆成两个问题效果更好。
* 说明**您想要达成的目标**，而不是设置的名称。“我希望发票无需任何人查看就能导出”可以找到正确的设置。
* 不确定？请使用 **Open setting** 并查看该页面。

## 相关页面

* [Settings Assistant](README.md)
* [分析仪表板](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**如何核对建议的更改？** · [运维和交接](../../../practice/50-cases.md#set-9) · [组织管理员 · 更改二维码提取设置](../../../practice/50-cases.md#chat-5)

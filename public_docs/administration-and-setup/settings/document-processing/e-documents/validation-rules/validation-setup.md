# 验证设置和已接受的版本

本页介绍[电子发票验证](./)页面（**设置 → 文档处理 → 电子文档 → 电子发票验证**，**规则和政策**选项卡）中的设置向导、已接受的 XRechnung 版本和已接受的 ZUGFeRD / Factur-X 规范配置。只有组织管理员可以更改这些设置。

通过这些卡片，您可以决定**究竟接受哪些电子发票**以及 **DocBits 以多严格的标准评判它们**。在一开始就完成这项设置，可以避免两个极端：拒绝您想保留的供应商的发票，或者放行您的流程无法处理的发票。

## 验证设置 <a id="validation-setup"></a>

**验证设置**卡片显示当前的验证规范配置及其状态（例如 **Saved** 和 _B2G — Public sector receiver_）。点击**编辑答案**即可启动设置向导。向导分为两步：**Setup** 和 **Review**。

在 **Setup** 步骤中，您可以选择五种快速配置之一：

| 快速配置 | 业务场景 | 设置内容 |
| --- | --- | --- |
| **B2G — Public sector receiver** | 您作为德国公共机构接收 XRechnung 发票。 | 最严格的检查，接受 XRechnung 2.2 及更新版本，且仅接受 XRECHNUNG 规范配置，阻止无效发票并通知供应商。 |
| **B2B Domestic**（默认） | 德国国内的常规企业对企业发票。 | 标准（KoSIT 默认）严重级别，接受 XRechnung 2.x 及更新版本以及符合 EN 16931 的规范配置，不阻止。 |
| **B2B EU Cross-border** | 来自其他欧盟国家供应商的发票。 | 更严格的身份识别和税务检查，放宽银行检查（非德国 IBAN），不阻止。 |
| **Migration / Testing** | 您刚开始使用电子发票，希望供应商在不丢失发票的情况下进行调整。 | 所有违规都只是警告，不阻止任何内容。 |
| **Custom** | 以上都不合适。 | 以 B2B Domestic 为基线，并引导您回答详细问题（文档格式、银行、税务、身份识别、行为）。 |

在 **Review** 步骤中，您可以查看保存后验证器将执行的内容：规则类别、已接受的版本和规范配置，以及阻止和通知行为。选择 **Save & apply** 即可激活。

{% hint style="warning" %}
向导所做的不只是设置严重级别。它还会**替换已接受的版本和规范配置、阻止设置以及供应商通知设置**，并且会**替换您在[规则表](validation-rule-severities.md)中手动做出的每一项严重级别更改**。保存前，DocBits 会显示警告。如果希望之后恢复，请先记下您的手动更改。已保存的[验证报告](validation-report.md)不会改变。
{% endhint %}

如果不确定，请从 **B2B Domestic**（不阻止任何内容）开始，之后再按文档类型开启**阻塞**，参见[按文档类型验证](validation-per-document-type.md)。

## 已接受的 XRechnung 版本

**Accepted XRechnung versions** 卡片列出 XRechnung 版本。每个版本都带有 **current**、**deprecated** 或 **EOL**（生命周期结束）徽章、发布日期和一条说明。勾选您接受的版本，然后选择 **Save**。

* **用途：**排除您的流程或 ERP 无法处理的版本，或已过时的版本。
* **效果：**版本未被勾选的发票会在执行任何其他检查之前被拒绝，结果代码为 `VAL-VERSION-NOT-ALLOWED`。此检查适用于发票文档类型。
* **匹配：**版本按主版本号和次版本号比较（例如 3.0）。XRechnung 发票不注明补丁号，因此勾选 `3.0.2` 也会接受 3.0 系列的发票。
* **Accept all：**接受所有版本，也包括之后新增的版本。它会立即保存，无需 **Save**。如果您从未配置过政策，这是默认设置。
* **至少一项：**无法保存空的选择。如果要接受所有版本，请使用 **Accept all**。
* **预览版本**（例如 4.0 Preview）会列出，但不会被勾选。仅在与已经发送新版本的供应商进行测试时才勾选它们。
* **风险：**如果您移除了供应商仍在发送的版本，他们的发票将被拒绝。取消勾选 **current** 版本之前，请先检查您的供应商群体。

## 已接受的 ZUGFeRD / Factur-X 规范配置

**Accepted ZUGFeRD / Factur-X profiles** 卡片的工作方式与版本卡片相同。规范配置描述发票包含多少数据，从最少到扩展：

| 规范配置 | 含义 |
| --- | --- |
| **MINIMUM** | 仅包含基本的抬头数据。徽章 **not EN 16931**。 |
| **BASIC WL** | 不含发票行的抬头数据。徽章 **not EN 16931**。 |
| **BASIC** | 抬头数据和发票行。 |
| **EN 16931 / COMFORT** | 完整的欧洲标准。 |
| **EXTENDED** | 标准加扩展。 |
| **XRECHNUNG (CIUS)** | 德国公共部门变体。 |

声明了您所选范围之外的规范配置的文档，会以 `VAL-PROFILE-NOT-ALLOWED` 被拒绝。纯 XRechnung UBL 文件不受影响。选择 **Accept all**，或勾选规范配置后选择 **Save**。请接受您的供应商实际发送且您的流程能够处理的规范配置。标有 **not EN 16931** 的规范配置不包含欧洲标准的全部数据，因此这些规范配置的文档可能需要手动补全。

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-zh-20261104.png" alt="接受的 XRechnung 版本"><figcaption><p>接受的 XRechnung 版本。</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-zh-20261104.png" alt="接受的 ZUGFeRD 和 Factur-X 规范配置"><figcaption><p>接受的 ZUGFeRD 和 Factur-X 规范配置。</p></figcaption></figure>

## 严重级别 <a id="severities"></a>

每条验证规则都有一个**严重级别**，用于决定规则触发后的处理方式。页面上的 **What do these severities mean?** 卡片显示相同的名称：

| 严重级别 | 效果 |
| --- | --- |
| **Fatal error** | 立即停止验证，不再执行后续检查。是否阻止文档，还取决于文档类型的**阻塞**设置。 |
| **Error** | 文档被拒绝。同一文档的其他校验问题仍会显示，如果开启了通知，供应商会收到通知。如果该文档类型的**阻塞**已关闭，则不会停止文档。 |
| **Warning** | 显示在验证报告中，但文档会照常通过流程处理。 |
| **Information** | 仅作信息记录。不会拒绝或阻止文档。 |

下一步：[规则严重级别](validation-rule-severities.md)和[按文档类型验证](validation-per-document-type.md)。

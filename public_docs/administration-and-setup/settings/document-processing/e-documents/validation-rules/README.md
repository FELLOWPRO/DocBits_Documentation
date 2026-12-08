# 电子发票验证

演示视频使用英语；本页的操作说明与截图使用中文。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/en.mp4" %}

**电子发票验证**页面用于控制 DocBits 如何验证收到的电子发票，使违反标准的发票不会在不知不觉中进入您的记账流程。该功能基于官方 **KoSIT XRechnung + ZUGFeRD** 规则集，以及 DocBits 的额外检查，并允许您为所在组织调整每条规则的严重级别。在**设置 → 文档处理 → 电子文档 → 电子发票验证**下打开（早期称为 _验证规则_）。侧边栏组**电子文档**还包含**行动**和**税法映射**。

该页面有两个选项卡：**规则和政策**（所有设置）和**变更日志**（谁更改了什么）。只有组织管理员可以更改这些设置。

> 此页面适用于**电子发票**（XRechnung、ZUGFeRD、Factur-X）。它不同于**Data Validation Rules**，后者用于检查提取出的文档字段。

## 此页面包含的内容

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-zh-20261104.png" alt="按文档类型设置验证与阻止处理"><figcaption><p>按文档类型设置验证与阻止处理。</p></figcaption></figure>

**规则和政策**选项卡从上到下包含：**Validation for each document type** 表格、**验证设置**卡片、**Accepted XRechnung versions** 和 **Accepted ZUGFeRD / Factur-X profiles** 卡片、**What do these severities mean?** 说明，以及包含所有规则的规则表。

| 主题 | 功能 | 适用对象 |
| --- | --- | --- |
| [验证设置和接受的版本](validation-setup.md) | 设置向导、接受的 XRechnung 版本、接受的规范配置，以及各严重级别的含义。 | 组织管理员 |
| [规则严重级别](validation-rule-severities.md) | 规则表：更改所在组织每条规则的严重级别。 | 组织管理员 |
| [按文档类型验证](validation-per-document-type.md) | 启用验证（**已启用**），并决定检查失败时是否停止文档（**阻塞**）。每次更改都需要确认。 | 组织管理员 |
| [变更日志](validation-change-log.md) | 每次设置变更的记录：时间、操作人、规则以及变更前 → 变更后。 | 组织管理员 |
| [被拒绝电子发票的错误界面](validation-error-screen.md) | 上传错误 XML 时显示的内容：说明、出错行和后续步骤。 | 所有处理发票的人员 |
| [验证报告](validation-report.md) | 发票验证失败时用户看到的内容：以通俗语言说明各项校验问题。报告从文档中打开，而不是从此页面打开。 | 所有处理发票的人员 |
| [下一步操作与拒绝文档](validation-next-step-and-reject.md) | 阅读报告后的操作、报告下载，以及 **Reject document**。 | 所有处理发票的人员 |

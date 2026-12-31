# 电子发票验证

报告里有一个错误和四条警告，应该先查哪一行？跟着中文演示核对验证设置，区分文件结构错误和卖方标识缺失，再从报告跳到对应的 XML 行。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4" %}

[在视频库中观看中文字幕版](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/f65e15b061064c6e/index.html?v=einvoice-validation) · [下载中文字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.vtt) · [打开视频文件](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4)

* [0:00　启用验证与阻塞](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4#t=0.0)
* [0:39　版本、配置文件和规则](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4#t=39.875)
* [1:00　从错误报告定位到具体行](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4#t=60.333)
* [1:39　更正发票、拒绝文件与下载报告](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/einvoice-validation/d63ee527a803/zh.mp4#t=99.542)

如果报告中有错误，发票却仍在继续处理，请检查该文档类型的**阻塞**开关。关闭此开关后，DocBits 会记录错误并继续处理发票。

[按文档类型验证](validation-per-document-type.md) · [验证报告中的错误代码](validation-findings.md)

## 使用 KoSIT 规则验证电子发票

对于 XRechnung，DocBits 使用 [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung) 提供的 XML 架构和业务规则检查 UBL 或 CII 文件。除了欧洲标准 EN 16931 的要求，还会检查德国的特定要求，例如买方参考号（`BR-DE-15`）。

对于 ZUGFeRD 和 Factur-X，DocBits 还会检查 PDF 格式和 XML 的嵌入方式。没有嵌入发票 XML 的扫描件按普通 PDF 处理。您的组织还可以设置 IBAN 校验条件和金额舍入容差。

**设置 → 文档处理 → 电子文档 → 电子发票验证**

启用阻塞之前，请在测试环境中准备一张正确的发票和一份带有错误的副本。测试时请关闭供应商通知。对比两份报告，并确认验证使用的规则版本。

[验证向导中的十二个问题](validation-questions.md) · [通知路由](../notification-routing.md)

如果报告显示 `BR-CO-26`，请在 XML 中查找卖方标识符。如果标识符只出现在 PDF 页面上，请让供应商将其补充到 XML 中，再重新发送发票。

[验证报告](validation-report.md)

该页面有两个选项卡：**规则和政策**（所有设置）和**变更日志**（谁更改了什么）。只有组织管理员可以更改这些设置。

> 此页面适用于**电子发票**（XRechnung、ZUGFeRD、Factur-X）。它不同于**Data Validation Rules**，后者用于检查提取出的文档字段。

## 此页面包含的内容

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-zh.png" alt="电子发票验证页面，规则和政策选项卡，包含“对每种文档类型进行验证”表格以及已启用和阻塞开关"><figcaption><p>按文档类型设置验证与阻止处理。</p></figcaption></figure>

**规则和政策**选项卡从上到下包含：**对每种文档类型进行验证** 表格、**验证设置**卡片、**已接受的 XRechnung 版本** 和 **已接受的 ZUGFeRD / Factur-X 配置文件** 卡片、**这些严重程度意味着什么？** 说明，以及包含所有规则的规则表。

| 主题 | 功能 | 适用对象 |
| --- | --- | --- |
| [验证设置和接受的版本](validation-setup.md) | 设置向导、接受的 XRechnung 版本、接受的规范配置，以及各严重级别的含义。 | 组织管理员 |
| [规则严重级别](validation-rule-severities.md) | 规则表：更改所在组织每条规则的严重级别。 | 组织管理员 |
| [按文档类型验证](validation-per-document-type.md) | 启用验证（**已启用**），并决定检查失败时是否停止文档（**阻塞**）。每次更改都需要确认。 | 组织管理员 |
| [变更日志](validation-change-log.md) | 每次设置变更的记录：时间、操作人、规则以及变更前 → 变更后。 | 组织管理员 |
| [被拒绝电子发票的错误界面](validation-error-screen.md) | 上传错误 XML 时显示的内容：说明、出错行和后续步骤。 | 所有处理发票的人员 |
| [验证报告](validation-report.md) | 发票验证失败时用户看到的内容：以通俗语言说明各项校验问题。报告从文档中打开，而不是从此页面打开。 | 所有处理发票的人员 |
| [下一步操作与拒绝文档](validation-next-step-and-reject.md) | 阅读报告后的操作、报告下载，以及 **Reject document**。 | 所有处理发票的人员 |

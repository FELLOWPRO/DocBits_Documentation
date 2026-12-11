# 被拒绝电子发票的错误界面

在报告中搜索代码并打开对应的 XML 行。请先解决文件读取错误，否则后续检查可能无法执行。 [验证报告中的错误代码](validation-findings.md)

被校验器拒绝的电子发票带有自己的电子发票校验状态，而不是简单的 **Error**。仪表板上的状态徽章会附加一个工具提示，说明文档停止的原因，因此在筛选文档列表时可以把被拒绝的发票与其他错误区分开。错误界面和下方的报告在两种情况下相同。

## 示例 1：XML 文件已损坏

供应商发送的 XML 文件中，结束标签与开始标签不匹配。该文件无法读取，因此 DocBits 会在第一个检查 **L1 · Well-formedness**处停止。

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-zh.png" alt="损坏 XML 文件的错误界面。XML 中出错的行已被标记。"><figcaption><p>虚构 XML 文件的错误界面；结束标签已被故意损坏。</p></figcaption></figure>

界面分为两部分：

* **左侧：XML 文件。** DocBits 会显示带行号的文件。出现问题的行会标为红色。使用文件上方的按钮复制 XML 或在新标签页中打开。
* `XML-PARSE`。检查提示中的行号和列号。如果 XML 标签有误，请发送方更正。

选择 **View validation details**，打开完整的[验证报告](validation-report.md)。

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-zh.png" alt="损坏文件的报告：第 1 层语法的一个错误，包含技术消息和位置"><figcaption><p>损坏文件的报告：第 1 层语法的一个错误，包含技术消息和位置。</p></figcaption></figure>

报告会指出准确位置（此处为第 5 行、第 4081 列），并提供 XML 解析器的技术消息。选择 **Show in XML** 可跳转到该行。**How to fix** 提示建议您向发送方索取修正后的文件。

## 示例 2：发票违反业务规则

XML 本身没有问题，但缺少必填字段。例如，发票中没有卖方标识符、没有注册标识符，也没有增值税号，因此无法识别卖方（规则 `BR-CO-26`）。解决办法是向供应商索取至少包含其中一项的发票。

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-zh.png" alt="业务规则错误的错误界面：层级 L3 · Business Rules、规则代码和下一步"><figcaption><p>完全虚构的示例发票的错误界面：层级 L3 · Business Rules、规则代码和一个下一步。</p></figcaption></figure>

卡片会显示层级 **L3 · Business Rules** 和代码 `BR-CO-26`。报告中列出了该发票的所有校验问题，请参阅[验证报告](validation-report.md)。

## 当 DocBits 无法检查该文档时

并非每个错误都是拒绝。如果校验器根本无法读取文件，消息会以 _could not check this document_ 开头，并指明使其停止的检查，例如损坏的 XML 文件为 `XML-PARSE`，无法打开的 PDF 为 `PDF-UNREADABLE`。DocBits 显示的说明卡片与被拒绝的发票相同，包含检查名称、代码和技术消息。

这是技术故障，而不是对发票的判定：

* DocBits 不会将文档标记为已拒绝。
* 如果怀疑是临时故障，请重新启动处理。如果文件损坏，请索取修正后的文件。

## Next step 框和按钮

对于无效的电子发票，页面以 **Next step** 框开头，其中包含在此情况下有帮助的操作。**Reject**、下载和打印的说明见[下一步操作与拒绝文档](validation-next-step-and-reject.md)。

该框下方有以下按钮：

| 按钮 | 功能 |
| --- | --- |
| **Restart Processing** | 重新处理文档，例如在您更改设置之后；检查会使用当前设置。重启未更改的文件也会以同样方式失败。 |
| **View DocFlow** | 显示文档的工作流。 |
| **Copy Details** | 复制错误详情，例如用于向管理员发送消息。 |
| **Create ticket** | 创建包含错误详情的支持工单。 |

在卡片上选择 **Show technical details**，查看原始技术信息。

## 接下来该怎么做

* 如果修改了设置，请重新处理原发票。如果供应商更正了发票，请将新文件作为单独的文档处理。
* 如果验证未完成，请先查看代码，再决定是否需要供应商更正发票。警告也可能表示缺少规则。

## 相关页面

* [验证报告](validation-report.md)：按级别列出所有校验问题。
* [下一步操作与拒绝文档](validation-next-step-and-reject.md)
* [按文档类型验证](validation-per-document-type.md)：启用验证并将其设为阻止。

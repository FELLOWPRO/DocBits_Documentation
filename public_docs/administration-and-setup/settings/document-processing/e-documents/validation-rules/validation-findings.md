# 验证报告中的错误代码

在报告中搜索代码并打开对应的 XML 行。请先解决文件读取错误，否则后续检查可能无法执行。

[验证报告](validation-report.md)

## 文件和 XML 附件

| 代码 | 处理方法 |
| --- | --- |
| `PDF-UNREADABLE` | 打开原始 PDF。如果文件已损坏，请索取新的副本。 |
| `PDFA-NOT-A3` | 检查 PDF/A 版本。必要时请供应商重新导出 PDF/A-3 文件。 |
| `FX-AF-MISSING` | 请供应商重新生成 PDF，并将发票 XML 嵌入其中。 |
| `XML-PARSE` | 检查提示中的行号和列号。如果 XML 标签有误，请发送方更正。 |
| `XSD-VALIDATION-ERROR` | 文件结构不符合架构要求。请将元素名称和 XML 路径提供给供应商。 |

## 版本与检查范围

| 代码 | 处理方法 |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | 对照此文档类型允许的版本，检查发票声明的版本。 |
| `VAL-PROFILE-NOT-ALLOWED` | 请与管理员确认是否接受该 ZUGFeRD 或 Factur-X 规范配置。 |
| `VAL-VERSION-NO-BUNDLE` | 缺少此版本的规则。系统未检查 XML 架构和业务规则。使用 XRechnung 4.0 Preview 时可能出现此提示。 |
| `VAL-FORMAT-UNSUPPORTED` | 未找到与此格式匹配的规则。仅此项不会阻止后续处理。请联系管理员确认格式。 |
| `VAL-RULES-NOT-CHECKED` | 系统未能应用业务规则。请将格式、规范配置和检查时间告知管理员。 |

## 标识符和金额

| 代码 | 处理方法 |
| --- | --- |
| `BR-CO-26` | 请供应商在 XML 中提供至少一种卖方标识符（BT-29、BT-30 或 BT-31）。 |
| `BR-DE-15` | 缺少买方参考号（BT-10）。请将约定的参考号告知供应商。 |
| `VAL-BUYER-REFERENCE-MISSING` | 您的组织要求此格式填写买方参考号。请检查向导中的设置。 |
| `VAL-AMOUNT-SUM-MISMATCH` | 将发票总额与计算结果对比，并检查舍入容差。 |

## 银行信息和增值税

| 代码 | 处理方法 |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | 校验位不匹配。请供应商核实 IBAN。 |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | 请对照允许的国家代码检查 IBAN 前缀。 |
| `VAL-BIC-MISSING` | 转账所需的 BIC 缺失。请核实付款方式。 |
| `VAL-BIC-INVALID` | 请供应商核实 BIC 的格式。 |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | 请确认是否接受反向征税（`AE`）。 |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | 请检查欧盟内部跨境供货（`K`）的接收设置。 |

如果修改了设置，请重新处理原发票。如果供应商更正了发票，请将新文件作为单独的文档处理。

[下一步操作与拒绝文档](validation-next-step-and-reject.md)

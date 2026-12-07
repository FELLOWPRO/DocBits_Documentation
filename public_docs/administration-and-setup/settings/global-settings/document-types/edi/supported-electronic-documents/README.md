---
description: "在测试文档处理之前，先确定已配置的 eDocs 格式系列、语法、版本和业务规范。"
---

# eDocs 格式、版本和国家指南

电子发票以多种格式到达。本页面和各国家指南可帮助您了解 DocBits 是否为您收到的格式提供了配置、有哪些版本可用，以及在设置中的哪里可以找到它们。请从源文档和对应的国家指南开始。仅凭国家名称无法确定文件格式。

{% hint style="info" %}
这些指南说明有哪些规则和配置组件可用，并不代表对所有文件、法律要求或生产部署的认证。您的组织可以覆盖默认规则。
{% endhint %}

## 正确理解支持矩阵

一种格式有四个相互独立的属性。示例：

* **格式系列：**电子文档格式，例如 XRechnung、Factur-X、KSeF 或 CFDI。
* **语法：**实际的数据载荷，例如 CII XML、UBL XML 或内嵌 XML 的 PDF。扫描 PDF、JSON 导出文件或二维码图片并不等同于 XML 数据载荷。
* **版本：**文档声明的发布版本或架构版本，例如 XRechnung 的 3.0.2。通用的格式系列名称不能证明所有版本均受支持。
* **业务规范：**业务或数据的一个子集，例如 BASIC、EN16931、EXTENDED 或买方代开票。业务规范不是发布版本。

国家指南中的每种格式都附有其**组件**。每个组件是一个独立的配置步骤：

| 组件 | 作用 |
| --- | --- |
| 识别 | DocBits 将文件识别为此格式和业务文档。 |
| 转换 | 将源 XML 转换为结构化的 XML 树。 |
| 预览 | 定义文档的可读视图。 |
| 提取路径 | 根据转换后的 XML 填充 DocBits 字段和表格列。 |

已配置的业务规范不一定有独立的识别规则。国家指南中显示的文档类型是查找配置时所用的类型；转换仍可通过发票映射对贷项通知单进行分类，因此请测试一份贷项通知单并检查已保存的类型。此外，呈现或提取文件本身并不能验证所有法律规则、签名、税务核准或网络送达情况。

## 重要说明

* 目录条目描述的是可用的配置。在依赖某种格式之前，请检查贵组织中实际生效的规则，并测试有代表性的源文件。
* 文件处理、法律验证和网络传输需要分别检查。
* **Chorus Pro** 是传输平台。处理 Factur-X 或 Peppol XML 并不意味着已与 Chorus Pro 建立连接或已获得税务核准。请单独确认所需的连接器、环境和传输流程。
* 如有额外需求，请保留原始样例，并确定其格式、语法、版本、业务规范和业务文档类型。将其与国家指南进行比较，然后在贵组织中测试所需的提取和导出。
* 版本参考：[ZUGFeRD 2.5](zugferd-2-5.md)、[Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)。

## 国家指南

下表链接到每个国家或地区的指南以及一份国际指南。每份指南列出 DocBits 中显示的准确格式名称、文档类型以及可用的组件。

| 国家 / 地区 | 格式系列和版本范围 |
| --- | --- |
| [奥地利](austria.md) | ebInterface 4.3、5.0、6.0 和 6.1 各有独立条目。 |
| [丹麦](denmark.md) | OIOUBL 2.1 是明确列出的丹麦条目。 |
| [芬兰](finland.md) | Finvoice 1.3、2.0、2.01 和 3.0 各有独立条目。TEAPPSXML 属于另一个格式系列。 |
| [法国](france.md) | Factur-X 既有通用条目，也有具体发布版本的条目，包括 1.0.05、1.08 和 1.09。VRBL FR CIUS 1.0 为独立条目。 |
| [德国](germany.md) | XRechnung 从 1.0 到 3.0.2 共有十三个版本名称，每个版本均有 CII 和 UBL 条目。ZUGFeRD 包含早期业务规范，以及 2.5 的 CII 和 UBL 条目。 |
| [意大利](italy.md) | FatturaPA 是已配置的意大利格式系列。 |
| [荷兰](netherlands.md) | SI-UBL 2.0 有专用条目。 |
| [挪威](norway.md) | 目录列出了 EHF Invoice 3.0，以及 EHF Order、Order Response 和 Despatch Advice。 |
| [波兰](poland.md) | KSeF 有通用、FA2 和 FA3 条目。 |
| [斯洛文尼亚](slovenia.md) | e-SLOG 1.6 和 2.0 各有独立条目。 |
| [西班牙](spain.md) | Facturae 有通用、3.2、3.2.1 和 3.2.2 条目。 |
| [瑞典](sweden.md) | Svefaktura 1.0 是明确列出的瑞典条目。 |
| [澳大利亚](australia.md) | PINT A-NZ 有与新西兰共用的发票和贷项通知单规则条目。 |
| [新西兰](new-zealand.md) | PINT A-NZ 有与澳大利亚共用的发票和贷项通知单规则条目。 |
| [印度](india.md) | India GST E-Invoice 和 GST CreditNote 各有独立条目。 |
| [印度尼西亚](indonesia.md) | Indonesia E-Faktur 是已配置的格式系列。 |
| [中国](china.md) | 目录包含 Fapiao、E-Fapiao、General VAT Invoice 和 Special VAT Invoice。 |
| [日本](japan.md) | JP PINT 和 JP PINT Self-Billing 是独立条目。 |
| [韩国](korea.md) | Korea E-Tax Invoice 和 Korea NTS 是已配置的格式系列。 |
| [马来西亚](malaysia.md) | MyInvois 有发票和贷项通知单规则条目。 |
| [菲律宾](philippines.md) | Philippines EIS 是已配置的格式系列。 |
| [新加坡](singapore.md) | InvoiceNow 有发票和贷项通知单条目；InvoiceNow SG 是另一个已配置的名称。 |
| [台湾](taiwan.md) | Taiwan eGUI 是已配置的格式系列。 |
| [泰国](thailand.md) | Thailand E-Tax Invoice 是已配置的格式系列。 |
| [越南](vietnam.md) | Vietnam E-Invoice 是已配置的格式系列。 |
| [阿根廷](argentina.md) | Argentina AFIP 和 Factura Electronica 是已配置的名称。 |
| [巴西](brazil.md) | 巴西有 NF-e、NFC-e、CT-e、NFS-e 和 SPED NFS-e 条目。NFS-e 包含版本 1.00 和 2.00 至 2.04；SPED 包含 1.00.02 和 1.01。 |
| [智利](chile.md) | Chile DTE 有发票、贷项通知单和发货单条目。 |
| [哥伦比亚](colombia.md) | Colombia Factura Electronica 和 Documento Soporte 各有独立条目。 |
| 哥斯达黎加 | 目前没有配置哥斯达黎加专用的格式条目。当前内置处理未经确认：在上线之前，请联系支持团队核实已部署的映射，并使用有代表性的源文件进行测试。 |
| [厄瓜多尔](ecuador.md) | Ecuador SRI 有通用、1.0.0、1.1.0、2.0.0 和 2.1.0 条目。预扣税是独立的文档类型。 |
| [墨西哥](mexico.md) | Mexico CFDI 3.3 和 4.0 各有独立条目。 |
| [巴拉圭](paraguay.md) | Paraguay DTE、SIFEN 和 SIFEN 150 是已配置的名称。 |
| [秘鲁](peru.md) | Peru CPE 有通用、UBL 2.0 和 UBL 2.1 条目。Factura Electronica 是另一个名称。 |
| [乌拉圭](uruguay.md) | Uruguay CFE 有通用、24 和 25 条目。目录还列出了 E-Factura 和 E-Nota Credito。 |
| [哈萨克斯坦](kazakhstan.md) | Kazakhstan ESF 是已配置的格式系列。 |
| [沙特阿拉伯](saudi-arabia.md) | ZATCA Fatoorah、Reporting、Simplified 和 Tax Invoice 各有独立条目。 |
| [土耳其](turkey.md) | Turkey E-Fatura 和 E-Arsiv 是独立配置的格式系列。 |
| [阿拉伯联合酋长国](united-arab-emirates.md) | UAE VAT Invoice 是已配置的名称。 |
| [国际](international.md) | 国际条目包括 Peppol BIS 3.0、UBL 2.1、纯 CII、EDI、INVOIC02、cXML、OCI、BOD 和 SPS Commerce RSX 7.7.4。 |

## Factur-X / ZUGFeRD：不要臆测发布版本

协调统一的 CII Guideline ID 可以标识格式系列和业务规范，但多个发布版本可能使用相同的 1p0 标记。Factur-X XMP Version 1.0 是架构标记，并非 1.08 或 1.09 这样的发布版本。ZUGFeRD XMP 可以声明其版本。如果缺少权威元数据，请保留通用格式系列的识别结果，并向发送方确认原始文件。

MINIMUM 和 BASIC WL 可能不包含后续处理所需的行项目信息。BASIC、EN16931/COMFORT 和 EXTENDED 涵盖的数据范围各不相同。数据更全面的业务规范可能包含提取映射未使用的字段。请用真实样例检查必需字段。

## 阅读国家页面上的组件矩阵

每份国家指南列出准确的格式名称、它们适用的文档类型，以及存在哪些配置组件：

* **C** = 分类（将文件识别为此格式），**T** = 转换，**P** = 预览，**E** = 提取路径。
* 短横线表示检查未报告此确切格式和文档类型的专用组件。这并不排除存在共享或后备映射。在依赖它之前，请使用有代表性的文件验证实际生效的映射。
* 文档类型是规则的查找键（例如 `INVOICE` 或 `CREDIT_NOTE`）。它不保证最终保存的发票类型：转换可以通过 `INVOICE` 映射对贷项通知单进行分类。

## 检查组织中的格式

1. 保留原始 XML 或内嵌 XML 的 PDF。查看命名空间、架构或自定义标识，以及声明的版本和业务规范。
2. 打开 **设置 → 文档处理 → 文档类型**，选择适用的业务文档（例如 **发票**）并打开 **电子文档**。搜索指南中所示的准确电子文档格式。
3. 检查实际生效的默认或自定义来源及其活动配置版本。查看转换、预览和提取路径。保存草稿不会将其激活。
4. 针对所需的每一种语法、版本和业务文档，测试有代表性的源文件。验证关键字段、金额、税额、发票或贷项通知单分类，以及 ERP 导出结果。
5. 单独确认验证策略和传输方式。保留自定义映射，并在重新启动现有文档之前检查审批和导出历史。

有关显示为发票的贷项通知单以及安全激活更改，请参阅[验收检查](../credit-note-recognized-as-invoice.md)。

如需借助 AI 助手查看或更改格式，请参阅[使用 Claude 或 Codex 配置 DocBits](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md)。其中涵盖连接、可复制的提示词、预览、版本化更改、检查和回退。

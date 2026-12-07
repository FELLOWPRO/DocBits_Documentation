# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 是 Peppol 网络上使用的欧洲电子发票格式。它是遵循欧洲标准 EN 16931 的 UBL XML 发票。DocBits 直接从其 XML 中读取此类发票，将发票数据提取到 DocBits 字段中，并生成可读的 PDF 预览，因此无需手动录入数据，也无需从扫描件中识别数据。

请使用本页面了解 DocBits 读取哪些 Peppol 元素，以及可以在何处调整它们。

{% hint style="info" %}
DocBits 处理的是 Peppol 发票**文件**。从 Peppol 网络接收文件需要接入点或其他将 XML 交付给 DocBits 的方式（例如电子邮件或上传）；这是一项单独的集成。请参阅[国际指南](../supported-electronic-documents/international.md)。
{% endhint %}

## 在哪里找到

**设置 → 文档处理 → 文档类型 → Invoice → 电子文档**，然后打开格式 **PEPPOL BIS 3.0**（列在 International 下）。该格式有三个步骤：**转换**、**提取路径** 和 **预览**；它们如何协同工作，请参阅[电子单据和 EDI 配置](../README.md)。

* 此格式的转换及其 XML 映射记录在[转换文件和映射](transformation-file-and-mapping.md)中，其中包括标准转换文件的下载。
* 要更改某个步骤，请使用铅笔图标创建草稿，用有代表性的文档测试，然后通过勾号激活。

## DocBits 读取的内容

标准配置涵盖 Peppol 发票的以下区域：

| 区域 | UBL 元素 | 内容 |
| --- | --- | --- |
| 供应商 | `cac:AccountingSupplierParty` | 电子地址（`cbc:EndpointID`）、名称、法定注册号（`cbc:CompanyID`）、街道、城市和邮政编码 |
| 买方 | `cac:AccountingCustomerParty` | 电子地址、名称、法定注册号、街道、城市和邮政编码 |
| 发票详情 | `cbc:ID`、`cbc:IssueDate`、`cbc:DueDate`、`cbc:InvoiceTypeCode` | 发票号、开具日期、到期日和发票类型 |
| 发票行 | `cac:InvoiceLine` | 行号、开票数量、行金额、说明、项目名称、供应商的项目编号、单价和基准数量 |
| 付款说明 | `cac:PaymentMeans` | 付款方式代码（`cbc:PaymentMeansCode`）和付款标识符（`cbc:PaymentID`） |
| 税 | `cac:TaxTotal` | 税额总计以及各税额小计的详细信息（`cac:TaxSubtotal`） |

转换会将这些元素逐一映射到结构化 XML 树，随后由提取路径将其分配给 DocBits 字段和表格列。完整的元素列表见[转换文件和映射](transformation-file-and-mapping.md)。

## 预览

DocBits 使用标准版式根据导入的字段生成 PDF，使用户有可读的文档可供参考。该版式在格式的 **预览** 步骤中定义，并可在那里调整。

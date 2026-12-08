# Infor LN 和 CSD 导出映射

本指南用于检查映射本身。先选择 LN 发票 API 或约定的 ION/BOD 路径。以下仅为不完整的结构示例，不是可直接上传的配置文件。

## LN 发票 API 映射

API 使用 ExternalInvoiceRegistration。字段必须同时出现在对应的字段列表中并具有映射项。SF_ 提供固定值；HF_ 读取 DocBits 头部字段。ITF_、IRF_ 和 ICF_ 分别映射税、收货和成本行。TF_ 指向相应的已准备行数据。

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency

InvoiceTaxFields=TaxCode,TaxCountry,TaxBaseAmount,TaxAmount
ITF_TaxCode=TF_tax_code
ITF_TaxCountry=TF_tax_country
ITF_TaxBaseAmount=TF_net_amount
ITF_TaxAmount=TF_tax_amount

InvoiceReceipt=invoice_table
InvoiceReceiptFields=Order,OrderPosition,Receipt,ReceiptLine,InvoicedQuantity
IRF_Order=TF_purchase_order
IRF_OrderPosition=TF_line_number
IRF_Receipt=TF_delivery_number
IRF_ReceiptLine=TF_delivery_line
IRF_InvoicedQuantity=TF_quantity

InvoiceCost=cost_lines
InvoiceCostFields=LedgerAccount,Amount,Dimension1
ICF_LedgerAccount=TF_ledger_account
ICF_Amount=TF_amount
ICF_Dimension1=TF_dimension_1
```

检查财务公司、供应商、税码/国家/计税基础/税额、完整订单及收货引用、科目和维度。确认每个目标金额需要净额还是含税额，以及贷项通知单的表示方式。不要未经核对就复制其他实施的公司值或金额选择。

旧映射档案可能使用 TaxSummaryFields/TSF_。本指南所述 API 路径使用 InvoiceTaxFields/ITF_。旧文件应作为迁移输入，并验证实际税数据。DocBits 中可见的字段，或未列入 HeaderFields 的 HF_ 项，不能证明字段已发送。

## 通过 ION/BOD 集成 CSD 和 LN

DocBits BOD 映射与接收方 ION 转换是两个独立映射。DocBits 发送 Sync.CaptureDocument，约定的转换生成目标 ERP 接受的消息。请与 Infor 管理员确认 CSD 发票接收所用的 SupplierInvoice 路径。以下别名只是 CaptureDocument 字段示例，不是 CSD 字段模式。

```properties
Static_Fields=LogicalID
SFP_LogicalID=SyncCaptureDocumentType\\ApplicationArea\\Sender\\LogicalID
SFV_LogicalID=<DOCBITS_LOGICAL_ID>

Index_Fields=supplier_id,invoice_id,invoice_date,currency,total_amount
IF_COMMON_PATH=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField
IF_Elements=name,value
IFP_name=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Name
IFP_value=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Value
IF_supplier_id=SupplierID
IF_invoice_id=InvoiceNumber
IF_invoice_date=InvoiceDate
IF_currency=Currency
IF_total_amount=TotalAmount
```

### 约定目标字段契约

记录 DocBits 来源、输出别名或表列、准确的目标 XPath 或 API 字段、类型、必填要求及转换方式，并与实际批准的 ION 转换包核对。例如：

| DocBits 来源 | 示例输出别名 | 须确认的目标含义 |
| --- | --- | --- |
| supplier_id | SupplierID | 目标公司中的现有供应商 |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | 发票标识及约定日期格式 |
| currency / total_amount | Currency / TotalAmount | 币种及约定金额含义 |
| purchase_order | PurchaseOrder | 完整采购订单引用 |
| 税及会计行 | 约定的表列 | 税码、国家、计税基础、税额、科目及维度 |

行数据使用 Tables、Table_COMMON_PATH、TableColumn_MappedFields/TCP_ 及 `TN_<table>_TC_<column>`。列名由接收转换决定；M3 会计别名不会自动成为 CSD 字段。BOD 映射指南说明表和会计行配置。

此片段不定义完整发票、税及行映射，也不是可直接使用的 CSD 客户配置。Logical ID、公司、凭据及批准的转换版本必须对应目标环境。

## 验证实际输出

在非生产环境导出已授权发票：有效订单发票、所需的无订单发票及支持的多税行发票。比较 DocBits、输出 XML、每个转换和 ERP 记录或拒绝，并检查所用 IDM 引用。重试前查找已有 ERP 记录。实际标识及客户映射保存在受保护的实施记录中，共享内容仅使用中性示例。

字段约定及验收请参阅: [LN 映射示例](ln/example-export-ln/README.md) · [BOD 映射指南](creating-a-bod-mapping-file.md) · [集成检查清单](integration-checklist.md).

# 在 DocBits 中映射 XRechnung

本页显示在标准配置中，DocBits 将 XRechnung 的哪些元素读取到哪些 DocBits 字段中。您可以借此检查 XRechnung 发票上的某个值为何缺失或错误，并判断是否需要更改映射。关于 E-Doc 管理本身（Transformation、Preview、Extraction Paths），请参阅 [XRechnung 配置](../configuration.md)。

**在哪里找到：** **Settings → Document Processing → Document Types → Invoice → E-Doc**，然后在 **Germany** 下打开对应版本的 XRECHNUNG 格式。此映射位于 **Extraction Paths** 步骤中：左侧是 DocBits 字段 ID，右侧是转换后 XML 中的路径。

## 映射的工作方式

XRechnung 有两种 XML 语法：**CII**（跨行业发票）和 **UBL**（通用商业语言）。DocBits 对所有列出的版本都支持这两种语法（参见[德国指南](../../supported-electronic-documents/germany.md)）。标准 Transformation 会将收到的 XML 转换为 Extraction Paths 所读取的结构。提取之后，这些值会经过验证，再进入您的 ERP 导出（例如 Infor ERP / SAP）。

* **文档类型：** 发票和贷项通知单使用相同的映射；DocBits 如何区分它们，请见下文。
* **字段 ID：** 表中的字段名称是标准配置中的 DocBits 字段 ID。如果您重命名或添加了字段，请在 **Settings → Document Processing → Document Types → Invoice → Fields** 下检查 ID。
* **未列出即不填充：** 下表中未出现的 DocBits 字段（例如 `due_date`、`charges`、`payment_method` 或自定义字段）在标准配置中不会从 XRechnung 填充。您可以在 Extraction Paths 的草稿中添加它们。

## 如何区分发票和贷项通知单

DocBits 不通过普通的路径查找读取 `invoice_type`。默认 Transformation 会将源 `TypeCode` 元素中的数字 UN/CEFACT 1001 代码替换为可读的标签：

| 源 `TypeCode` | UNCL 1001 含义 | DocBits `invoice_type` |
|---|---|---|
| `381` | 贷项通知单 | **Credit Note** |
| `261` | 自开票贷项通知单 | **Credit Note** |
| `380`、`383`、`384`、`386`、`389`、`325`，以及任何其他值 | 发票 / 借项通知单 / 形式发票等 | **Invoice** |

替换发生在：

- **CII 变体**：`<ram:ExchangedDocument><ram:TypeCode>`
- **UBL 变体**：`<cbc:InvoiceTypeCode>`（发票业务规范）或 `<cbc:CreditNoteTypeCode>`（贷项通知单业务规范）

XRechnung 不设置 `invoice_sub_type`。关于子类型行为，请参阅 [ZUGFeRD 概览](../../zugferd/README.md)。

## CII 映射：抬头字段

| DocBits 字段 | XRechnung CII 元素 | 说明 |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | 供应商的识别号。 |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | 供应商名称。 |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | 供应商地址第一行。 |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | 供应商的税务识别号。 |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | 公司的识别号。 |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | 公司名称。 |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | 公司地址第一行。 |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | 公司的邮政编码。 |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | 公司的增值税号。 |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | 发票号码。 |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | 发票开具日期。 |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | 实际交货日期。 |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | 供应商的 IBAN。 |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | 付款条件说明。 |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | 对采购订单的引用。 |
| `currency` | `<ram:InvoiceCurrencyCode>` | 发票所用的币种。 |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | 税前净额。 |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | 税额。 |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | 适用的增值税率。 |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | 税前净额。 |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | 税额。 |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | 适用的增值税率。 |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | 税前净额合计。 |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | 税额合计。 |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | 发票总额。 |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | 买方的识别号。 |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | 买方名称。 |

## CII 映射：发票行

行字段填充发票表格的各列。

| DocBits 字段 | XRechnung CII 元素 | 说明 |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | 发票中的行位置编号。 |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | 采购订单引用。 |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | 卖方分配的物品编号。 |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | 供应商分配的全球物品编号。 |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | 物品描述。 |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | 开票数量。 |
| `UNIT` | `<ram:BilledQuantity>unitCode` | 数量的计量单位。 |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | 物品单价。 |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | 适用于该行项目的增值税率。 |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | 行项目总额。 |

## UBL 映射

XRechnung 的 UBL 变体支持预览、字段提取和 Transformation（参见[德国指南](../../supported-electronic-documents/germany.md)中的各版本页面）。其元素与上述 CII 元素不同（例如使用 `cac:AccountingSupplierParty` 而不是 `ram:SellerTradeParty`）。逐字段的 UBL 映射是 E-Doc 中每种 UBL 格式的 Extraction Paths 的一部分；请在那里打开，以查看您所用版本的准确路径。

## 实际生效的规则与激活

如果电子贷项通知单显示为发票，请遵循[分类故障排除指南](../../credit-note-recognized-as-invoice.md)。它涵盖实际生效的自定义/默认来源、类型代码、Extraction Paths 以及安全激活。更改会先保存为草稿；请使用有代表性的文档测试该草稿，并用对勾将其激活。

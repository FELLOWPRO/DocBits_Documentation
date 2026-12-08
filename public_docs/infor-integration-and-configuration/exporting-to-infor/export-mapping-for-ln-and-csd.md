# Export Mappings for Infor LN and CSD

Use this guide to review the mapping itself. First choose the LN invoice API or the agreed ION/BOD route. The examples below are partial structural extracts, not complete files to upload.

## LN invoice API mapping

The API route uses ExternalInvoiceRegistration. Each field must be included in its section list as well as having a mapping entry. SF_ supplies a static value; HF_ reads a DocBits header; ITF_, IRF_ and ICF_ map tax, receipt and cost lines. TF_ refers to the relevant prepared line data.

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

Check the financial company and supplier identifier, tax country/code/base/amount, complete order/receipt references, accounts and dimensions. Confirm whether each target amount expects net or gross values and how credit notes are represented. Do not copy company values or amount choices from another implementation.

Older mapping archives may contain TaxSummaryFields/TSF_ blocks. The API mapping described here uses InvoiceTaxFields/ITF_; treat an old file as a migration input and verify the resulting tax payload. A field visible in DocBits or an HF_ entry absent from HeaderFields does not prove that the field is sent.

## CSD and LN through ION/BOD

The DocBits BOD mapping and the receiving ION transformation are separate mappings. DocBits sends Sync.CaptureDocument; the agreed transformation produces the message accepted by the receiving ERP. For CSD inbound invoice processing, confirm the applicable SupplierInvoice route with the Infor administrator. The aliases in this extract are examples of CaptureDocument field names, not a CSD field schema.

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

### Agree the receiving field contract

Record the DocBits source, outgoing alias/table column, exact receiving XPath or API field, data type, requiredness and transformation. Verify these against the actual approved ION package. For example:

| DocBits source | Illustrative outgoing alias | Receiving meaning to confirm |
| --- | --- | --- |
| supplier_id | SupplierID | Existing vendor/supplier in the target company |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Invoice identity and agreed date format |
| currency / total_amount | Currency / TotalAmount | Currency and agreed amount meaning |
| purchase_order | PurchaseOrder | Full purchase-order reference |
| Tax and accounting lines | Defined table columns | Tax code/country/base/amount, accounts and dimensions |

For line data, use Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ and `TN_<table>_TC_<column>`. The receiving transformation determines the column names; M3 accounting aliases are not automatically CSD fields. See the BOD mapping guide for table and accounting-line configuration.

The extract does not define the complete invoice, tax or line mapping and is not a ready-made CSD customer configuration. Keep Logical ID, company, credentials and approved transformation versions specific to the intended environment.

## Validate the actual output

Export authorised non-production invoices with a purchase order, without one if required, and with multiple tax lines where supported. Compare the DocBits values, outgoing XML, each transformation and receiving ERP record or rejection. Check IDM references if used. Search for an existing ERP record before retrying. Keep real identifiers and customer mappings in protected implementation records; share only neutral examples.

For the concrete field conventions and acceptance checks, see: [LN mapping example](ln/example-export-ln/README.md) · [BOD mapping guide](creating-a-bod-mapping-file.md) · [Integration checklist](integration-checklist.md).

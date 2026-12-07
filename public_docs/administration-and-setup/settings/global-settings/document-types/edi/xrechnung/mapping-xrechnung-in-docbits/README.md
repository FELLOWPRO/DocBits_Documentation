# Mapping XRechnung in DocBits

This page shows which XRechnung elements DocBits reads into which DocBits fields in the standard configuration. Use it to check why a value is missing or wrong on an XRechnung invoice, and to decide whether you need to change the mapping. For the E-Doc administration itself (Transformation, Preview, Extraction Paths) see [XRechnung Configuration](../configuration.md).

**Where to find it:** **Settings → Document Processing → Document Types → Invoice → E-Doc**, then open the XRECHNUNG format of your version under **Germany**. The **Extraction Paths** step holds this mapping: the left side is the DocBits field ID, the right side is the path in the transformed XML.

## How the mapping works

XRechnung exists in two XML syntaxes: **CII** (Cross Industry Invoice) and **UBL** (Universal Business Language). DocBits supports both for all listed versions (see the [Germany guide](../../supported-electronic-documents/germany.md)). The standard Transformation turns the incoming XML into a structure that the Extraction Paths read. After extraction the values go through validation and, from there, to your ERP export (for example Infor ERP / SAP).

* **Document types:** Invoice and credit note use the same mapping; see below how DocBits tells them apart.
* **Field IDs:** The field names in the tables are the DocBits field IDs of the standard configuration. If you renamed or added fields, check the IDs under **Settings → Document Processing → Document Types → Invoice → Fields**.
* **Not listed means not filled:** DocBits fields that do not appear in the tables below (for example `due_date`, `charges`, `payment_method` or the custom fields) are not filled from XRechnung in the standard configuration. You can add them in a draft of the Extraction Paths.

## How invoice and credit note are told apart

DocBits does not read `invoice_type` with a plain path lookup. The default Transformation replaces the numeric UN/CEFACT 1001 code in the source `TypeCode` element with a readable label:

| Source `TypeCode` | UNCL 1001 meaning | DocBits `invoice_type` |
|---|---|---|
| `381` | Credit note | **Credit Note** |
| `261` | Self-billed credit note | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, any other value | Invoice / debit note / proforma / etc. | **Invoice** |

The substitution happens on:

- **CII variant**: `<ram:ExchangedDocument><ram:TypeCode>`
- **UBL variant**: `<cbc:InvoiceTypeCode>` (invoice profile) or `<cbc:CreditNoteTypeCode>` (credit-note profile)

`invoice_sub_type` is not set for XRechnung. For sub-type behaviour see the [ZUGFeRD Overview](../../zugferd/README.md).

## CII mapping: header fields

| DocBits field | XRechnung CII element | Description |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Supplier's identification number. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Supplier's name. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Supplier's address line one. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Supplier's tax identification number. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Company's identification number. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Company's name. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Company's address line one. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Company's postal code. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Company's VAT number. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Invoice identification number. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Date when the invoice was issued. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Date of actual delivery. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | Supplier's IBAN number. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Payment terms description. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Reference to the purchase order. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Currency used in the invoice. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Net amount before tax. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Amount of tax. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | VAT rate applied. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Net amount before tax. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Amount of tax. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | VAT rate applied. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Total net amount before tax. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Total tax amount. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Total invoice amount. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Buyer's identification number. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Buyer's name. |

## CII mapping: invoice lines

The line fields fill the columns of the invoice table.

| DocBits field | XRechnung CII element | Description |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Line position number in the invoice. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Purchase order reference. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Item number assigned by the seller. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Global item number assigned by the supplier. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Description of the item. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Quantity of items billed. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Unit of measure for the quantity. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Unit price of the item. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | VAT rate applied to the line item. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Total amount for the line item. |

## UBL mapping

The UBL variants of XRechnung are supported for preview, field extraction and transformation (see the version pages in the [Germany guide](../../supported-electronic-documents/germany.md)). Their elements are different from the CII elements above (for example `cac:AccountingSupplierParty` instead of `ram:SellerTradeParty`). The field-by-field UBL mapping is part of the Extraction Paths of each UBL format in E-Doc; open it there to see the exact paths for your version.

## Effective rules and activation

If an electronic credit note appears as Invoice, follow the [classification troubleshooting guide](../../credit-note-recognized-as-invoice.md). It covers the effective custom/default source, type codes, Extraction Paths and safe activation. Changes are saved as a draft first; test the draft with a representative document and activate it with the checkmark.

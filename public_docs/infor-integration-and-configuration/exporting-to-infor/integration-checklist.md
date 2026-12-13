---
description: "Review mappings, test invoice delivery and trace errors for an agreed Infor LN or Infor CSD integration."
---

# LN and CSD Integration Checklist

Use this checklist with the [LN integration guide](ln/README.md) or [CSD integration guide](csd/README.md). It helps the DocBits and Infor administrators agree the mapping and verify the receiving business result.

The selected interface determines the required fields, message names and target operations. An LN API mapping, an ION BOD mapping and a Supplier Portal writeback mapping serve different purposes.

## Record the integration scope

Complete this handover template in your protected implementation records. The values below are placeholders, not an API payload or an importable configuration.

| Item | Value to record |
| --- | --- |
| ERP and environment | LN or CSD; test or production |
| DocBits scope | `<DOCBITS_ORG_ID>`, optional `<SUB_ORG_ID>`, document type and export configuration |
| Target scope | `<TARGET_COMPANY>`; financial/logistic company where applicable |
| Interface | LN invoice API or approved ION/BOD route; IDM if included |
| Mapping versions | DocBits mapping and any ION transformations, with their versions |
| Existing supplier/vendor | `<SUPPLIER_ID>` in both systems |
| Test reference | `<INVOICE_NUMBER>`, `<CORRELATION_ID>` and the target record reference |
| Result handling | Who checks DocBits, ION, IDM and the receiving ERP; how rejections are handled |

Keep credentials and actual supplier, invoice, tax, address and payment data in access-controlled operational records. Use placeholders in shared examples. Do not copy production documents or tenant screenshots into general documentation.

## Review the mappings

| Area | Check before testing |
| --- | --- |
| Supplier/vendor | The identifier exists in the target company and resolves to the same party in DocBits. A number valid in one company may not identify the intended party in another. |
| Company and routing | Check the DocBits organisation/sub-organisation and the target company. For LN, confirm the required financial and logistic companies. |
| Vendor groups | If a CSD vendor group participates in routing, define its relationship to DocBits sub-organisations and the route for unmatched values. Do not assume the two structures are equivalent. |
| Invoice identity | Agree invoice number, invoice type and duplicate rules, including how credit notes are represented if supported by the agreed process. |
| Dates | Compare the source date, the interpreted DocBits value and the outgoing value. Agree day/month order and the target format; a date such as `03/04` is ambiguous without that agreement. |
| Currency and amounts | Compare currency, net, tax and gross amounts, rounding and any required exchange-rate fields. |
| Tax | Check tax code, tax country, taxable base and tax amount in the actual outgoing header/lines. A value visible in DocBits is not proof that the mapping sends it. |
| Purchase orders and receipts | Compare the full order, line and receipt references, including any suffixes required by the agreed interface. Confirm that the referenced records are available in DocBits and the ERP. |
| Cost invoices | Check the required ledger accounts, dimensions and non-PO process. For CSD, review the [vendor setting for invoices without purchase orders](csd/README.md#cost-invoices-without-a-purchase-order). |
| Document link | If IDM is used, check the document type, metadata, reference and access from the intended ERP record. |
| Result | Define which ERP record/status proves successful registration and how any acknowledgement or rejection is correlated. |

## Run acceptance checks

Use authorised test records in a non-production environment. Include only scenarios supported by the agreed interface.

| Scenario | Expected evidence |
| --- | --- |
| Invoice with a valid purchase order | Correct supplier/vendor, company, invoice amounts, order/line/receipt references and receiving ERP record. |
| Cost invoice without a purchase order, if required | Correct invoice type, accounts and dimensions; the target permits the agreed non-PO process. |
| Multiple tax lines, if required | Every required tax code, country, base and amount reaches the correct target line. |
| Invalid or missing supplier/vendor | A visible rejection or validation result; no unintended supplier or invoice is created. |
| Target rejection | The responsible operator can find the cause and correlate the message to the DocBits document. |
| Corrected retry | Check for an existing ERP record first, then verify the approved retry produces the intended result without an unintended duplicate. |
| IDM storage, if included | The correct document and metadata can be opened from the intended record. |

Record the observed result and target reference for each scenario. Saving the configuration, uploading to IDM or receiving HTTP success from ION is not by itself evidence that the ERP accepted the invoice.

Supplier Portal creation/update requires separate acceptance checks for creation, later changes, duplicates and rejected writes. Invoice acceptance does not verify that capability. See [LN portal scope](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) or [CSD portal scope](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

## Diagnose a failed or incomplete transfer

| Symptom | First checks |
| --- | --- |
| Authentication or connection error | Correct environment, configured endpoint, credential validity and required permissions. |
| Tax visible in DocBits but absent in the ERP | Inspect the actual exported tax fields/lines, then each ION transformation and the receiving ERP validation result. |
| Incorrect date | Compare the source, interpreted DocBits date and outgoing format before changing extraction or mapping. |
| Wrong supplier or destination | Check company scope, supplier identifier, selected export configuration and any sub-organisation/vendor-group routing. |
| Missing or invalid purchase order | Check the complete order/line/receipt reference and master-data import. For a cost invoice, check the agreed non-PO process instead. |
| ION accepted the message but no ERP invoice appears | Follow the transformation and receiving connection point; inspect the target rejection or acknowledgement and search for an existing ERP record before retrying. |
| ERP invoice exists but DocBits still reports a problem | Correlate the target record with the export attempt and configured return path before repeating the export. |

For LN HTTP 500 responses, also see the [LN export-error guide](../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Keep a trace for each test

Follow the same invoice through the DocBits export attempt, ION message and transformation where used, IDM document where used, and the final ERP record or rejection. Record timestamps with timezone, configuration/mapping version, correlation identifiers, observed status and the responsible system.

Use the identifiers provided by the configured interfaces; this checklist does not require a particular log field or promise an automatic callback. Confirm the result handling for your implementation before go-live.

**Which connection is missing?** · [Infor and export](../../practice/50-cases.md#set-7)

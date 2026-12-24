# Line Items in Export

What happens to the line-item table when a document is approved and exported depends on the export method. This page explains which columns leave DocBits, which ones are mandatory, and why an export can show fewer lines than the validation screen.

## Two kinds of export

The export method names in the table are the technical identifiers of the export types you configure under [Export](./). JSON/XML methods (webhook, SFTP) send the table as it is. The Infor methods send what DocBits derives from it for the ERP.

| Export method                                                                                                                                       | What is sent for the table                                                                                                                                                                                                                                |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **webhook**, **watcher**, **sftp**, **infor\_sftp** (JSON / XML)                                                                                    | The table as it is on the validation screen: every non-hidden [table column](../../global-settings/document-types/table-columns/) of every row, with value, formatted value and confidence.                                                               |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-**\*, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (Infor ERP / SAP BODs) | Not the raw table. DocBits builds **receipt lines** and **cost lines** from it (see below) and maps them onto the BOD fields with the mapping configured under [Exporting to Infor](../../../../infor-integration-and-configuration/exporting-to-infor/). |

## Receipt lines and cost lines (Infor exports)

An ERP invoice line is either a **receipt line** that settles a purchase-order receipt, or a **cost line** that books an amount to a ledger account with dimensions. DocBits decides per invoice line:

* **Receipt lines** come from **PO matching**. Every invoice line that was matched to a PO line (Dashboard → PO Match, or automatically with _PO auto match_) becomes a receipt line carrying the PO number, PO line, receipt line and the matched quantity and amount. An invoice with no PO match has **no receipt lines**, the export preview then shows `receipt_lines: []`, which is correct, not a bug.
* **Cost lines** come from the **accounting record** that the cost-accounting step (or Auto Accounting) creates: ledger account, dimensions, amount, quantity per line. An invoice without an accounting record has no cost lines.
* **Tax lines** are built from the header tax amounts, not from the table.

So for Infor exports, the line-item table is the _input_ to PO matching and accounting; what the ERP receives is the result of those two steps. A line that is neither PO-matched nor accounted does not reach the ERP.

{% hint style="warning" %}
For PO matching to work, the table must have the default columns **item number, unit price, quantity and total amount**. If one of them is hidden, the validation screen shows _Line Item Table is missing Mandatory column for PO_ and no receipt lines can be built.
{% endhint %}

## Mandatory columns and the approval dialog

Before a document can be approved, DocBits checks the table:

1. Every column marked **Is Required** (**Settings → Document Types → Table Columns**) must have a value in every row.
2. Every row must pass the **line-total check**: `total = quantity × unit price + charges − discount` within the allowed tolerance. The supplied validation rules allow 0.02; the built-in check, which runs when validation rules are switched off, allows 0.05 by default. Failing rows are marked; the message names the expected and the actual value.
3. The **sum of the line totals** is compared with the net amount in the header. A difference raises a warning. It holds the document back until you select **Acknowledge**.

The approval dialog lists what is still missing. With **Skip table validation** (Document Types → More settings) an admin can treat the table of a document type as valid; line totals and required columns then no longer block the document, although their messages can still appear in the rows. The header checks stay.

Details of the messages: [Table Extraction Troubleshoot](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#messages-on-the-table).

## Empty table

* **JSON / XML exports** leave out a table that has no rows. If the document has no other table, the standard JSON contains `tables: []`. The receiving system must handle a missing table.
* **Infor exports** with no receipt lines and no cost lines send only the header and tax lines. Most ERPs reject an invoice without lines, configure Auto Accounting or a default cost line for such document types, or route them to a different export.
* A document type **without a table** (no table configured) never sends line data; that is expected for document types such as order confirmations that are matched at header level.

## Checking before you approve

If the ERP reports missing lines, check the two inputs first: was the invoice line matched to a purchase order line, or does it have an accounting record? Support or your DocBits partner can also read the export preview of the document.

For partners with API or MCP access: the MCP tool `get_export_preview(doc_id)` returns a summary. It is not the file that is sent to the ERP.

| Part of the preview | What it contains |
| --- | --- |
| `fields` | The header fields with value and formatted value |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Filled only from invoice lines that were matched to a purchase order. Without a PO match all three are empty. |
| `invoice_data` → `header_charges` | Charges at header level that result from the purchase order match |
| `invoice_data` → `cost_lines` | The key is present, but always empty for the invoice. DocBits builds the cost lines from the accounting record during the export. |
| `debit_note_data`, `credit_note_data` | The same structure for debit and credit notes. Here `cost_lines` can be filled, with differences from the purchase order match. |

Empty `cost_lines` in the preview therefore do not prove that the accounting record is missing, and empty `tax_lines` do not prove that the export has no tax lines. The preview has no `tables` entry. For JSON or XML exports, read the table with `get_extracted_tables(doc_id)`.

## Related pages

* [Export](./): export configurations and methods
* [Table Columns](../../global-settings/document-types/table-columns/)
* [Exporting to Infor](../../../../infor-integration-and-configuration/exporting-to-infor/): BOD field mappings for receipt, cost and tax lines

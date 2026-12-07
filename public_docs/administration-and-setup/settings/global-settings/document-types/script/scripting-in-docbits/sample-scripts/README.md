# Sample Scripts

These examples show typical script tasks for document processing. Each one has a short description, the trigger it is meant for, the full script, an explanation and the functions it uses.

{% hint style="warning" %}
**Adapt before you use them.** The examples are starting points, not finished solutions. Field names (for example `supplier_id`, `purchase_order`, `net_amount`), table and column names, lookup tables, user groups, thresholds, currencies and tax codes are placeholders that you have to match to your own document type and organization. Test every script in a test organization with representative documents before you activate it for live documents.
{% endhint %}

## Where scripts are created

Scripts belong to a document type. Open **Settings → Document Types** (group **Document Processing**), select **Scripts** on the document type and use **New**. The **Trigger** you choose there decides when the script runs. See [Script Activation and Management](../../script-activation-and-management.md) and [Testing Scripts](../../testing-scripts.md).

## Triggers

The trigger names below are the ones the script editor offers, with one exception: `ON_AUTO_LOOKUP_POPULATION` is started by the system when a lookup fills fields and **cannot be selected** in the editor. The examples use mainly `AFTER_FORMATTING` and `ON_FIELD_CHANGE`.

| Trigger | When the script runs |
| --- | --- |
| `AFTER_EXTRACTION` | After the values were extracted from the document. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Before or after the transformation step. |
| `BEFORE_PO_MATCHING` | Before PO matching. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Before or after the validation step. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Before or after the values are formatted (dates, amounts). `AFTER_FORMATTING` is the usual choice for checks and calculations on freshly processed documents; it runs once per processing run. |
| `ON_FIELD_CHANGE` | Whenever a user changes a field in the validation screen, so rules such as "required if" stay up to date while people work. |
| `ON_TABLE_CHANGE` | Whenever a user changes a table. |
| `ON_AUTO_LOOKUP_POPULATION` | When a lookup populates fields automatically. Not selectable in the editor. |
| `ON_SAVE` | When a user saves the document. |
| `APPROVAL` | In the approval step. |
| `ALL` | At most trigger points, and always after the scripts of the specific trigger. Use with care, because the script then runs very often. |

## Examples by use case

### Data validation
- [Supplier Lookup Validation](lookup-supplier-validation.md) — Validate the supplier against master data
- [Table Sum Validation](table-sum-validation.md) — Check that the line totals match the net amount

### Automation
- [Auto PO Matching](auto-po-matching.md) — Start automatic PO matching
- [Auto-Export Based on Conditions](status-auto-export.md) — Skip validation for low-risk invoices (use with care)
- [Due Date Calculation](due-date-calculation.md) — Calculate payment terms and skip weekends

### Business rules
- [Tax Code Detection](tax-code-detection.md) — Derive a tax code from the document text and amounts
- [Task for High Amount](task-high-amount.md) — Create an approval task for large invoices
- [Dynamic Required Fields](dynamic-required-fields.md) — Change required fields depending on the currency

### Fulltext and vector search
These examples need fulltext search to be enabled for your organization (see [Fulltext & Vector Search Functions](../fulltext-search-functions.md)).
- [Duplicate Invoice Detection](duplicate-invoice-detection.md) — Find possible duplicate invoices
- [Similar Document Detection](similar-document-detection.md) — Show a hint for very similar documents
- [Compliance Text Search](compliance-text-search.md) — Use the archive to find suppliers that used a compliance phrase before
- [ERP Vendor Validation](erp-vendor-validation.md) — Validate the vendor against ERP master data
- [Fill Missing Fields from History](fill-missing-fields-from-history.md) — Suggest a supplier name from earlier documents

### More examples
- [Calculating Total Charges](calculating-total-charges-script-for-docbits-1.md) — Add freight and packaging amounts
- [Delete Empty Lines](delete-lines-with-empty-quantity-and-amount.md) — Remove empty rows and check the net amount
- [Format and Combine Fields](more-examples.md) — Pad reference numbers, build extended invoice numbers
- [USD Default Currency](usd-as-default-currency.md) — Set and check a default currency

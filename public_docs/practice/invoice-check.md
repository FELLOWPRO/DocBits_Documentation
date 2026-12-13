# Check an invoice in 5 minutes

Use a test organisation with automatic approval, delivery and production exports disabled. Without access, check the PDF offline.

{% file src="../.gitbook/assets/transformation-training-invoice-en-20261028.pdf" %}

[Intake](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Processing](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Check](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Purchase order](../end-user-and-partner-section/end-user-section/purchase-order-matching.md) → [Approval](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Export](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Manual Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Upload once and record the document ID. If processing takes longer, check the history first. [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Validation Screen](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Compare both lines with the original. Save any corrections and reopen the invoice.

**Expected** · `001` 10 × 200 + `002` 5 × 100 = 2 500 USD

| Invoice number | Purchase order | Net | Tax | Total |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 206.25 | **2,706.25 USD** |

## 3–5 min · [Purchase Order Matching Screen](../end-user-and-partner-section/end-user-section/purchase-order-matching.md)

Check the order number, units and goods received. Change one value at a time in the example.

| Purchase order · 001 | Example · 10 × 200 USD | Result |
| --- | --- | --- |
| Quantity | 11 × 200 | +200 |
| Price | 10 × 205 | +50 |
| Partial delivery | 6 × 200 | 1 200 · 4 × 200 = 800 open |
| Discount | 2 000 − 5 % | 1 900 (−100) |
| Tolerance ±20 | 2 025 − 2 000 | +25 > 20 → Check |

## [Approve or reject an invoice](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Check who owns the next approval step. For a configured test export, match the external ID in the target system. Allow extra time for processing.

[Approval History](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Troubleshoot by symptom](diagnosis.md) · [Your first invoice in 15 minutes](first-invoice.md)

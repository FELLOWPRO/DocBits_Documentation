# 20 search examples

Use Ctrl/Cmd + K for pages and the dashboard for documents. Combine filters with AND or OR. Extracted fields require full-text search.

[Global Quick Search](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Quick Search](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Task | Search |
| --- | --- | --- |
| 1 | Filename | `filename=inv` |
| 2 | Filename · PDF | `filename:.pdf` |
| 3 | Ready for validation | `status=ready_for_validation` |
| 4 | Error | `status=error` |
| 5 | Finished | `status=finished` |
| 6 | Status ≠ finished | `status!=finished` |
| 7 | Date · Today | `created_on=today()` |
| 8 | Date · ≥ −7 | `created_on>=today()-7` |
| 9 | Export | `status=exported` |
| 10 | Ready for validation / Error | `status=ready_for_validation OR status=error` |
| 11 | Invoice number | `invoice_number=inv-4711` |
| 12 | Supplier | `supplier_name=Test` |
| 13 | Purchase order | `purchase_order=PO-45001234` |
| 14 | Amount > 5000 | `total_amount>5000` |
| 15 | Amount · 100–200 | `total_amount between 100 and 200` |
| 16 | Due date < Today | `invoice_due_date<today()` |
| 17 | Credit note · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Full | `po_match_status=full_matched` |
| 19 | Partial | `po_match_status=partial_matched` |
| 20 | Amount + Due date | `total_amount>5000 AND invoice_due_date<today()` |

[Troubleshoot by symptom](diagnosis.md) · [Check an invoice in 5 minutes](invoice-check.md)

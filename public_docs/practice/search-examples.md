# 20 zoekvoorbeelden

Gebruik Ctrl/Cmd + K voor pagina’s en het dashboard voor documenten. Combineer filters met AND of OR. Voor geëxtraheerde velden is zoeken in volledige tekst vereist.

[Globale Snelzoek](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Snel zoeken](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Taak | Zoeken |
| --- | --- | --- |
| 1 | Bestandsnaam | `filename=inv` |
| 2 | Bestandsnaam · PDF | `filename:.pdf` |
| 3 | Te valideren | `status=ready_for_validation` |
| 4 | Fout | `status=error` |
| 5 | Afgerond | `status=finished` |
| 6 | Status ≠ finished | `status!=finished` |
| 7 | Datum · Vandaag | `created_on=today()` |
| 8 | Datum · ≥ −7 | `created_on>=today()-7` |
| 9 | Export | `status=exported` |
| 10 | Te valideren / Fout | `status=ready_for_validation OR status=error` |
| 11 | Factuurnummer | `invoice_number=inv-4711` |
| 12 | Leverancier | `supplier_name=Test` |
| 13 | Inkooporder | `purchase_order=PO-45001234` |
| 14 | Bedrag > 5000 | `total_amount>5000` |
| 15 | Bedrag · 100–200 | `total_amount between 100 and 200` |
| 16 | Vervaldatum < Vandaag | `invoice_due_date<today()` |
| 17 | Creditnota · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Volledig | `po_match_status=full_matched` |
| 19 | Gedeeltelijk | `po_match_status=partial_matched` |
| 20 | Bedrag + Vervaldatum | `total_amount>5000 AND invoice_due_date<today()` |

[Hulp per probleem](diagnosis.md) · [Een factuur in 5 minuten controleren](invoice-check.md)

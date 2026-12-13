# 20 Suchbeispiele

Suchen Sie Seiten mit Strg/Cmd + K und Belege im Dashboard. Kombinieren Sie dort Bedingungen mit AND oder OR. Extrahierte Felder erfordern die Volltextsuche.

[Globale Schnellsuche](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Schnellsuche](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Aufgabe | Suche |
| --- | --- | --- |
| 1 | Dateiname | `filename=inv` |
| 2 | Dateiname · PDF | `filename:.pdf` |
| 3 | Zu prüfen | `status=ready_for_validation` |
| 4 | Fehler | `status=error` |
| 5 | Erledigt | `status=finished` |
| 6 | Status ≠ finished | `status!=finished` |
| 7 | Datum · Heute | `created_on=today()` |
| 8 | Datum · ≥ −7 | `created_on>=today()-7` |
| 9 | Export | `status=exported` |
| 10 | Zu prüfen / Fehler | `status=ready_for_validation OR status=error` |
| 11 | Rechnungsnummer | `invoice_number=inv-4711` |
| 12 | Lieferant | `supplier_name=Test` |
| 13 | Bestellung | `purchase_order=PO-45001234` |
| 14 | Betrag > 5000 | `total_amount>5000` |
| 15 | Betrag · 100–200 | `total_amount between 100 and 200` |
| 16 | Fällig < Heute | `invoice_due_date<today()` |
| 17 | Gutschrift · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Vollständig | `po_match_status=full_matched` |
| 19 | Teilweise | `po_match_status=partial_matched` |
| 20 | Betrag + Fällig | `total_amount>5000 AND invoice_due_date<today()` |

[Fehlerhilfe nach Symptom](diagnosis.md) · [Rechnung prüfen in 5 Minuten](invoice-check.md)

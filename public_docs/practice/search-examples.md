# 20 przykładów wyszukiwania

Użyj Ctrl/Cmd + K do stron, a pulpitu do dokumentów. Łącz filtry przez AND lub OR. Wyodrębnione pola wymagają wyszukiwania pełnotekstowego.

[Globalne Szybkie Wyszukiwanie](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Szybkie wyszukiwanie](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Zadanie | Wyszukiwanie |
| --- | --- | --- |
| 1 | Nazwa pliku | `filename=inv` |
| 2 | Nazwa pliku · PDF | `filename:.pdf` |
| 3 | Do weryfikacji | `status=ready_for_validation` |
| 4 | Błąd | `status=error` |
| 5 | Zakończone | `status=finished` |
| 6 | Status ≠ finished | `status!=finished` |
| 7 | Data · Dzisiaj | `created_on=today()` |
| 8 | Data · ≥ −7 | `created_on>=today()-7` |
| 9 | Eksport | `status=exported` |
| 10 | Do weryfikacji / Błąd | `status=ready_for_validation OR status=error` |
| 11 | Numer faktury | `invoice_number=inv-4711` |
| 12 | Dostawca | `supplier_name=Test` |
| 13 | Zamówienie | `purchase_order=PO-45001234` |
| 14 | Kwota > 5000 | `total_amount>5000` |
| 15 | Kwota · 100–200 | `total_amount between 100 and 200` |
| 16 | Termin płatności < Dzisiaj | `invoice_due_date<today()` |
| 17 | Nota kredytowa · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Pełne | `po_match_status=full_matched` |
| 19 | Częściowe | `po_match_status=partial_matched` |
| 20 | Kwota + Termin płatności | `total_amount>5000 AND invoice_due_date<today()` |

[Diagnostyka według objawów](diagnosis.md) · [Sprawdź fakturę w 5 minut](invoice-check.md)

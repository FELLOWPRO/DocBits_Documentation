# 20 esempi di ricerca

Usare Ctrl/Cmd + K per le pagine e il dashboard per i documenti. Combinare i filtri con AND o OR. I campi estratti richiedono la ricerca a testo completo.

[Ricerca Rapida Globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Ricerca rapida](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Attività | Ricerca |
| --- | --- | --- |
| 1 | Nome file | `filename=inv` |
| 2 | Nome file · PDF | `filename:.pdf` |
| 3 | Da validare | `status=ready_for_validation` |
| 4 | Errore | `status=error` |
| 5 | Completato | `status=finished` |
| 6 | Stato ≠ finished | `status!=finished` |
| 7 | Data · Oggi | `created_on=today()` |
| 8 | Data · ≥ −7 | `created_on>=today()-7` |
| 9 | Esportazione | `status=exported` |
| 10 | Da validare / Errore | `status=ready_for_validation OR status=error` |
| 11 | Numero fattura | `invoice_number=inv-4711` |
| 12 | Fornitore | `supplier_name=Test` |
| 13 | Ordine | `purchase_order=PO-45001234` |
| 14 | Importo > 5000 | `total_amount>5000` |
| 15 | Importo · 100–200 | `total_amount between 100 and 200` |
| 16 | Scadenza < Oggi | `invoice_due_date<today()` |
| 17 | Nota di credito · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Completo | `po_match_status=full_matched` |
| 19 | Parziale | `po_match_status=partial_matched` |
| 20 | Importo + Scadenza | `total_amount>5000 AND invoice_due_date<today()` |

[Diagnosi per sintomo](diagnosis.md) · [Verificare una fattura in 5 minuti](invoice-check.md)

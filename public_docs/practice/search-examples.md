# 20 ejemplos de búsqueda

Use Ctrl/Cmd + K para páginas y el panel para documentos. Combine filtros con AND u OR. Los campos extraídos requieren búsqueda de texto completo.

[Búsqueda Rápida Global](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Búsqueda rápida](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Tarea | Búsqueda |
| --- | --- | --- |
| 1 | Nombre de archivo | `filename=inv` |
| 2 | Nombre de archivo · PDF | `filename:.pdf` |
| 3 | Listo para validar | `status=ready_for_validation` |
| 4 | Error | `status=error` |
| 5 | Finalizado | `status=finished` |
| 6 | Estado ≠ finished | `status!=finished` |
| 7 | Fecha · Hoy | `created_on=today()` |
| 8 | Fecha · ≥ −7 | `created_on>=today()-7` |
| 9 | Exportación | `status=exported` |
| 10 | Listo para validar / Error | `status=ready_for_validation OR status=error` |
| 11 | Número de factura | `invoice_number=inv-4711` |
| 12 | Proveedor | `supplier_name=Test` |
| 13 | Pedido | `purchase_order=PO-45001234` |
| 14 | Importe > 5000 | `total_amount>5000` |
| 15 | Importe · 100–200 | `total_amount between 100 and 200` |
| 16 | Vencimiento < Hoy | `invoice_due_date<today()` |
| 17 | Nota de crédito · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Completo | `po_match_status=full_matched` |
| 19 | Parcial | `po_match_status=partial_matched` |
| 20 | Importe + Vencimiento | `total_amount>5000 AND invoice_due_date<today()` |

[Diagnóstico por síntoma](diagnosis.md) · [Revise una factura en 5 minutos](invoice-check.md)

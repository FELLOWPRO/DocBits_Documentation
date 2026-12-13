# 20 exemplos de pesquisa

Utilize Ctrl/Cmd + K para páginas e o painel para documentos. Combine filtros com AND ou OR. Os campos extraídos exigem pesquisa de texto integral.

[Pesquisa Rápida Global](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Pesquisa rápida](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | Tarefa | Pesquisa |
| --- | --- | --- |
| 1 | Nome do ficheiro | `filename=inv` |
| 2 | Nome do ficheiro · PDF | `filename:.pdf` |
| 3 | A validar | `status=ready_for_validation` |
| 4 | Erro | `status=error` |
| 5 | Concluído | `status=finished` |
| 6 | Estado ≠ finished | `status!=finished` |
| 7 | Data · Hoje | `created_on=today()` |
| 8 | Data · ≥ −7 | `created_on>=today()-7` |
| 9 | Exportação | `status=exported` |
| 10 | A validar / Erro | `status=ready_for_validation OR status=error` |
| 11 | Número da fatura | `invoice_number=inv-4711` |
| 12 | Fornecedor | `supplier_name=Test` |
| 13 | Encomenda | `purchase_order=PO-45001234` |
| 14 | Montante > 5000 | `total_amount>5000` |
| 15 | Montante · 100–200 | `total_amount between 100 and 200` |
| 16 | Vencimento < Hoje | `invoice_due_date<today()` |
| 17 | Nota de crédito · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | Completo | `po_match_status=full_matched` |
| 19 | Parcial | `po_match_status=partial_matched` |
| 20 | Montante + Vencimento | `total_amount>5000 AND invoice_due_date<today()` |

[Diagnóstico por sintoma](diagnosis.md) · [Verificar uma fatura em 5 minutos](invoice-check.md)

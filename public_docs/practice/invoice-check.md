# Verificar uma fatura em 5 minutos

Utilize uma organização de teste sem aprovação automática, envio ou exportação para produção. Sem acesso, consulte o PDF offline.

{% file src="../.gitbook/assets/transformation-training-invoice-pt-20261028.pdf" %}

[Receção](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Processamento](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Verificação](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Encomenda](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Aprovação](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Exportação](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Importação Manual](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Carregue uma vez e anote o ID do documento. Se houver demora, consulte primeiro o histórico. [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Ecrã de validação](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Compare as duas linhas com o original. Guarde as correções e volte a abrir a fatura.

**Esperado** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Número da fatura | Encomenda | Líquido | Imposto | Total |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 575,00 | **3.075,00 EUR** |

## 3–5 min · [Tela de Correspondência de Ordem de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Verifique número, unidade e receção de mercadorias. Altere um valor de cada vez.

| Encomenda · 001 | Exemplo · 10 × 200 EUR | Resultado |
| --- | --- | --- |
| Quantidade | 11 × 200 | +200 |
| Preço | 10 × 205 | +50 |
| Entrega parcial | 6 × 200 | 1 200 · 4 × 200 = 800 aberto |
| Desconto | 2 000 − 5 % | 1 900 (−100) |
| Tolerância ±20 | 2 025 − 2 000 | +25 > 20 → Verificação |

## [Aprovar ou rejeitar uma fatura](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Verifique quem deve aprovar. Para uma exportação de teste configurada, compare o ID externo no destino. Acrescente o tempo de processamento.

[Histórico de Aprovação](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Diagnóstico por sintoma](diagnosis.md) · [A primeira fatura em 15 minutos](first-invoice.md)

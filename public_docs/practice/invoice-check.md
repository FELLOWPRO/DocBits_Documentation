# Een factuur in 5 minuten controleren

Gebruik een testorganisatie zonder automatische goedkeuring, verzending of export naar productie. Zonder toegang kunt u de PDF offline controleren.

{% file src="../.gitbook/assets/transformation-training-invoice-nl-20261028.pdf" %}

[Ontvangst](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Verwerking](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Controle](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Inkooporder](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Goedkeuring](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Export](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Handmatige Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Upload één keer en noteer de document-ID. Controleer bij vertraging eerst de geschiedenis. [Documentstroom](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Validatiescherm](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Vergelijk beide regels met het origineel. Sla correcties op en open de factuur opnieuw.

**Verwacht** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Factuurnummer | Inkooporder | Netto | Belasting | Totaal |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 525,00 | **3.025,00 EUR** |

## 3–5 min · [Inkooporder Matching Scherm](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Controleer nummer, eenheid en goederenontvangst. Wijzig één waarde per test.

| Inkooporder · 001 | Voorbeeld · 10 × 200 EUR | Resultaat |
| --- | --- | --- |
| Aantal | 11 × 200 | +200 |
| Prijs | 10 × 205 | +50 |
| Deellevering | 6 × 200 | 1 200 · 4 × 200 = 800 open |
| Korting | 2 000 − 5 % | 1 900 (−100) |
| Tolerantie ±20 | 2 025 − 2 000 | +25 > 20 → Controle |

## [Een factuur goedkeuren of afwijzen](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Controleer wie moet goedkeuren. Vergelijk bij een ingestelde testexport de externe ID in het doelsysteem. Houd rekening met extra verwerkingstijd.

[Goedkeuringsgeschiedenis](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Hulp per probleem](diagnosis.md) · [Uw eerste factuur in 15 minuten](first-invoice.md)

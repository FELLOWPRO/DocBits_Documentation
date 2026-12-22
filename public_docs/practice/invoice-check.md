# Verificare una fattura in 5 minuti

Usare un’organizzazione di prova senza approvazione automatica, invii o esportazioni in produzione. Senza accesso, controllare il PDF offline.

{% file src="../.gitbook/assets/transformation-training-invoice-it-20261028.pdf" %}

[Ingresso](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Elaborazione](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Verifica](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Ordine](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Approvazione](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Esportazione](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Importazione Manuale](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Caricare una volta e annotare l’ID del documento. In caso di ritardo consultare prima la cronologia. [Flusso del documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Schermo di validazione](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Confrontare entrambe le righe con l’originale. Salvare le correzioni e riaprire la fattura.

**Atteso** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Numero fattura | Ordine | Netto | Imposta | Totale |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 550,00 | **3.050,00 EUR** |

## 3–5 min · [Schermata di Abbinamento Ordini di Acquisto](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Controllare numero, unità e ricevimento merci. Cambiare un solo valore alla volta.

| Ordine · 001 | Esempio · 10 × 200 EUR | Risultato |
| --- | --- | --- |
| Quantità | 11 × 200 | +200 |
| Prezzo | 10 × 205 | +50 |
| Consegna parziale | 6 × 200 | 1 200 · 4 × 200 = 800 aperto |
| Sconto | 2 000 − 5 % | 1 900 (−100) |
| Tolleranza ±20 | 2 025 − 2 000 | +25 > 20 → Verifica |

## [Approvare o rifiutare una fattura](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Verificare il responsabile dell’approvazione. Per un’esportazione di prova configurata, confrontare l’ID esterno a destinazione. Considerare anche i tempi di elaborazione.

[Storia dell'approvazione](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Diagnosi per sintomo](diagnosis.md) · [La prima fattura in 15 minuti](first-invoice.md)

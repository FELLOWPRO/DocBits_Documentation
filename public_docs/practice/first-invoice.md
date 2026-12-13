# La prima fattura in 15 minuti

Usa un ambiente di prova senza approvazioni automatiche, invii o esportazioni in produzione. Senza permesso di caricamento puoi controllare il file e i risultati salvati offline.

## 0–3 min · Pacchetto di formazione sui workflow

Scarica il pacchetto di formazione e apri la fattura di esempio. Verifica numero e valuta. La fattura è fittizia e non va pagata.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Pacchetto di formazione sui workflow](../administration-and-setup/workflow/workflow-training-kit.md)

[Cliente · mancano delle fatture](50-cases.md#chat-1)

## 3–6 min · Importazione Manuale

Importa il PDF una sola volta nell’organizzazione di prova. Annota l’ID. Se l’elaborazione tarda, controlla la cronologia e cerca il numero prima di un altro caricamento.

[Importazione Manuale](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Stato dei documenti](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Flusso del documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Consulente junior · configurare le note di credito](50-cases.md#chat-2)

## 6–10 min · Schermo di validazione

Confronta le due righe con l’originale. Se trovi differenze, verifica in ordine il testo OCR, la mappatura del campo e la regola di convalida.

| Righe | Netto | Imposta | Totale |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Controllo dei campi di intestazione: da dove provengono i dati](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Controlli automatici nella schermata di validazione](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Testo mancante nell'estrazione OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Consulente senior · verificare una regola](50-cases.md#chat-3)

## 10–15 min · Caso Advanced: instradamento delle fatture

Leggi le risposte salvate. Gli importi superiori a 1.000 EUR richiedono una verifica, inclusa questa fattura. La simulazione non dimostra l’approvazione né la registrazione nell’ERP.

[Amministratore dell’organizzazione · modificare l’estrazione dei codici QR](50-cases.md#chat-5)

[Caso Advanced: instradamento delle fatture](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Configurare e testare le approvazioni delle fatture](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Storia dell'approvazione](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Test di accettazione

Convalida la struttura prima di provare la logica. Ogni caso JSON varia separatamente i dati in ingresso. Controlla i sette risultati salvati con lo script incluso.

| JSON | EUR | Risultato atteso |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Pacchetto di formazione sui workflow](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Video breve · [Convalidare un Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/d6b72f78d768a04b/index.html?v=short-workflow-validate) · [Sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/it.vtt)

* `00:00` · Convalida controlla la struttura
* `00:16` · Clic sul messaggio: ecco la scheda
* `00:29` · Nessun messaggio: il Workflow è valido
* `00:36` · Prima convalidare, poi testare

## Controllare la destinazione dopo l’approvazione

**M3** · Confronta azienda, numero di fattura, importo e risposta della transazione. [Guida diagnostica all'esportazione dell'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Controlla la mappatura di imposte e righe e il numero esterno. [Configurazione LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Cerca nell’archivio per tipo e chiave. La presenza del documento non dimostra la contabilizzazione. [Esportazione in IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Checklist delle integrazioni LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Mappatura dell'esportazione dei documenti](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Passo successivo · [50 casi pratici per attività](50-cases.md) · [Cosa vuoi fare in DocBits?](README.md)

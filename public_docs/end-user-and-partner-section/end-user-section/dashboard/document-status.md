# Stato dei documenti

Le responsabilità sono indicative. Etichette e stati visibili dipendono dai moduli e dal flusso di lavoro.

| Stato | Verifica | Responsabile | Passaggio successivo |
| --- | --- | --- | --- |
| `new` · `classified` · `running` · `validating` · `restarted` · `restart_in_progress` | Elaborazione | Amministrazione | [Flusso del documento](document-flow.md) |
| `ready_for_review` · `in_review` · `ready_for_validation` | Da validare | Contabilità | [Schermo di validazione](../validation-screen/README.md) |
| `workflow` · `pending_workflow_execution` · `pending_data_fetch` | Elaborazione | Amministrazione | [Flusso di lavoro](../../../administration-and-setup/workflow/README.md) |
| `on_hold` · `pending_confirmation` | In attesa di risposta | Utenti | [Flusso del documento](document-flow.md) |
| `Pending Input` | In attesa di risposta | Utenti | [Pending Input](../pending-input.md) |
| `validated_pending_approval` · `approved_pending_second_approval` · `pending_erp_approval` | Approvazione | Utenti | [Storia dell'approvazione](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `rejected` | Errore | Contabilità | [Storia dell'approvazione](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `validated_pending_export` · `approved_pending_export` · `pending_export` · `pending_watcher_export` · `pending_watcher_alternate_export` | Esportazione | Amministrazione | [Esportazione](../../../administration-and-setup/settings/document-processing/export/README.md) |
| `exporting` · `ai_exporting` · `restart_export` | Esportazione | Amministrazione | [Flusso del documento](document-flow.md) |
| `pending_vertex_verification` · `vertex_invoice_verification` | Imposta | Contabilità | [Flusso del documento](document-flow.md) |
| `vertex_tax_rejected` | Errore | Contabilità | [Flusso del documento](document-flow.md) |
| `error` · `export_error` | Errore | Amministrazione | [Vista di errore](../error-page.md) |
| `finished` · `exported` · `archived` | Completato | Contabilità | [Checklist delle integrazioni LN e CSD](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |

Confrontare destinazione, ora e ID esterno prima di inviare di nuovo. [Diagnosi per sintomo](../../../practice/diagnosis.md)

## Tre domande sullo stato invece di un'unica catena di stato

<figure><img src="../../../.gitbook/assets/process-status-it-20261028.png" alt="Classificare correttamente lo stato del documento: Elaborazione, approvazione ed esportazione sono stati diversi."><figcaption><p>Elaborazione, approvazione ed esportazione sono stati diversi. Il diagramma è schematico; le impostazioni attive della tua organizzazione determinano il comportamento effettivo.</p></figcaption></figure>

Un documento potrebbe ancora attendere una decisione di approvazione aziendale anche se il riconoscimento è terminato. Leggere lo stato visualizzato nel contesto della fase di elaborazione e del processo di approvazione.

| Domanda | Significato | Prossimo passo |
| --- | --- | --- |
| **L'elaborazione è completa?** | OCR, classificazione ed estrazione preparano il documento per la revisione. "Pronto per la convalida" non è un'approvazione aziendale. | Apri il documento, confronta le informazioni con l'originale e modifica gli errori dei campi obbligatori. |
| **La decisione di approvazione è stata completata?** | Un'approvazione può avere diversi livelli. L'approvazione iniziale non completa automaticamente tutte le fasi. | Controlla il livello attuale, il revisore responsabile e la cronologia delle approvazioni. |
| **Il documento è stato trasferito?** | Lo stato dell'esportazione e il feedback descrivono la consegna tecnica. Un valore memorizzato o una voce di approvazione non dimostra l'elaborazione ERP. | Leggere i dettagli dell'esportazione e, se necessario, riprodurre il processo nel sistema di destinazione. |

Il grafico organizza queste domande in tre tracce. Non è un elenco esaustivo di codici di stato tecnico e non stabilisce un ordine universale. Le transizioni effettive dipendono dal tipo di documento, dal flusso di lavoro e dal percorso di esportazione.

### Se si verificano errori, iniziare dal passaggio interessato

Aprire lo stato dell'errore e leggere il messaggio. Se manca un valore richiesto, controllarlo e correggerlo rispetto all'originale. Se il destinatario segnala un errore di esportazione, risolvine la causa prima di riprovare. Utilizza [Flusso di documenti](document-flow.md) per le fasi di elaborazione e la guida [Approvazione](../approve-or-reject-invoices.md) per le decisioni di approvazione aziendale.

Gli stati di elaborazione indicano passaggi come OCR, classificazione o esportazione. **Pronto per la convalida** indica che il documento può essere verificato. Gli stati di approvazione indicano un’approvazione in attesa. **Esportato** indica che l’esportazione del documento è terminata. Fai clic sullo stato **Errore** per consultare i dettagli disponibili.

Se sono disponibili i tempi di elaborazione, passa il puntatore sullo stato per vedere le fasi e la loro durata. Per i documenti con possibili duplicati compare un’icona arancione dei duplicati (suggerimento **Mostra duplicati**): aprila per confrontare i documenti correlati.

Un documento può anche attendere la risposta di un collega. In quel caso mostra lo stato **Pending Input** e resta fuori dalla coda attiva finché la persona interpellata non ha risposto e la persona assegnata non chiude la richiesta. Vedi [Pending Input](../pending-input.md).

Apri una riga per lavorare nella schermata di convalida. Il menu delle azioni offre le operazioni consentite, come assegnazione, download, cronologia o riavvio dell’elaborazione. Le varianti di download dipendono dal documento e possono includere annotazioni o formati di fattura elettronica. Ogni voce del menu, con condizioni ed effetti, è spiegata in [Azioni di riga](row-actions.md).

Seleziona più documenti con le caselle e apri il menu nell’intestazione per le azioni collettive consentite: assegnazione, unione, riavvio, riavvio dell’esportazione o eliminazione. Controlla selezione e conferme. Queste azioni possono modificare i documenti; salvare una vista cambia solo la presentazione dell’elenco.

La [guida alla dashboard](README.md) descrive ricerca, azioni e viste salvate.

## Video tutorial: Gestire le fatture bloccate

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/it.mp4" %}
Gestire le fatture bloccate
{% endembed %}

[Guarda con sottotitoli e capitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/it.html)

Alcune etichette native possono rimanere in un’altra lingua. Gli identificatori tecnici dei campi sono conservati.

Apro la fattura nella validazione dei campi. In questo esempio, manca il numero di fattura. Gli altri valori sono già compilati. Li confronto con l'originale prima di modificare qualsiasi cosa.

Ora inserisco il numero di fattura e lascio il campo. Dopodiché, salvo la fattura. Aspetto il riscontro e ricarico il documento. In questo modo vedo se la correzione viene davvero mantenuta.

Il numero è ancora presente dopo averlo riaperto. L'errore del campo obbligatorio è risolto. Tuttavia, il salvataggio non significa che la fattura sia stata approvata o esportata nell'ERP.

Per una seconda fattura, l'elenco mostra un errore di esportazione. Apro lo stato e leggo i dettagli. Il destinatario di test ha rifiutato i dati trasmessi con il codice di errore 422. Qui è necessario verificare la mappatura tecnica. Non mi limito a riavviare l'esportazione più volte.

<figure><img src="../../../.gitbook/assets/customer-error-it-recovery-export-v1.png" alt="Errore di esportazione e risposta del destinatario"><figcaption><p>Errore di esportazione e risposta del destinatario</p></figcaption></figure>

Tra le attività del documento, creo un’attività precisa per il nostro amministratore di test. Indico il codice di errore e gli chiedo di verificare il numero di fattura nella mappatura. Per questa formazione, l’invio di e-mail rimane disattivato.

Dopo aver ricaricato, verifico che l'attività sia salvata e assegnata alla persona giusta. L'attività rimane aperta finché la causa non viene chiarita. Creare un'attività non equivale ancora a un'esportazione riuscita.

<figure><img src="../../../.gitbook/assets/customer-verify-it-recovery-export-v1.png" alt="Attività salvata e assegnata all’amministratore"><figcaption><p>Attività salvata e assegnata all’amministratore</p></figcaption></figure>

**Cosa significa lo stato attuale?** · [Importazione e ricerca](../../../practice/50-cases.md#set-1)

---
description: "Riferimento di tutte le azioni di riga della dashboard: l'icona dei duplicati e ogni voce del menu delle azioni, con scopo, effetto, visibilità e rischi."
---

# Azioni di riga

La colonna delle azioni della dashboard contiene due elementi per ogni documento: un'icona che segnala possibili duplicati e il menu delle azioni (tre puntini). Questa pagina spiega ogni voce: a cosa serve, cosa fa esattamente al documento, chi la vede e a cosa prestare attenzione.

Le voci visibili dipendono dalle autorizzazioni, dallo stato del documento, dalle impostazioni dell'organizzazione e dai moduli attivi. Una voce che non si applica a un documento non viene mostrata. Se manca una voce che ti aspetti, controlla prima le condizioni nella tabella qui sotto, poi chiedi all'amministratore.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-it.png" alt="Azioni per una fattura PDF da convalidare" width="255"><figcaption><p>Apri il menu con i tre puntini nella riga. Per questa fattura sono disponibili dieci azioni. Le opzioni del flusso di lavoro dipendono dalle condizioni descritte più avanti.</p></figcaption></figure>

## Tutte le voci in sintesi

| Voce | Cosa fa | Quando è visibile |
| --- | --- | --- |
| Icona dei duplicati (arancione) | Apre il pannello dei duplicati per confrontare i documenti correlati. Non modifica nulla. | Il documento ha possibili duplicati. |
| **Convalidare** | Apre il documento nella schermata di convalida. | Puoi modificare il documento e questo non è in elaborazione, in un workflow, in riavvio, completato, in uno stato di errore o in attesa di conferma della qualità. |
| **Assegnare a** | Assegna il documento a un utente o a un gruppo. | Puoi aggiornare il documento, questo non è completato, in un workflow, in elaborazione o in riavvio e l'impostazione **Assegna a** te lo consente. |
| **Flusso dei documenti** | Mostra le fasi di elaborazione come schede numerate. | Sempre. |
| **Scaricare** | Salva il file originale. | Puoi visualizzare il documento e questo non è in elaborazione né in riavvio. |
| **Scarica i file di anteprima** | Salva il PDF di anteprima leggibile di un documento elettronico. | Il documento ha un file di anteprima. |
| **Riavvio** | Elabora di nuovo il documento dal file originale. Scarta i dati estratti. | Amministratori, oppure utenti a cui l'impostazione **Riavvia** lo consente, a seconda dello stato. |
| **Riavvia con le pagine** | Come **Riavvio**, limitato alle prime pagine. | Come **Riavvio**, ma non mentre il documento è in attesa di conferma della qualità. |
| **Riavvia i flussi di lavoro** | Esegue di nuovo i workflow dello stato attuale. Conserva tutti i dati. | Amministratori, con i workflow attivi e solo in determinati stati. |
| **Registri dei documenti** | Mostra la cronologia registrata del documento. | Sempre. |
| **Registri del flusso di lavoro** | Mostra le esecuzioni dei workflow del documento. | Amministratori, con i workflow attivi. |
| **Registri di esecuzione delle regole** | Mostra cosa hanno fatto le regole al documento. | Amministratori, se il tipo di documento usa una funzione di regole. |
| **Analizzare** | Apre l'analisi del documento da parte dell'assistente. | L'**assistente di convalida** è attivato. |
| **Cancellare** | Elimina il documento dopo la conferma. | Puoi eliminarlo e questo non è completato, esportato, in un workflow, in elaborazione o in riavvio. |

Altre voci compaiono solo in situazioni particolari, vedi [Voci condizionali](#voci-condizionali).

## Mostra duplicati (icona arancione)

**Scopo:** scoprire se un documento è già stato importato o inserito in precedenza.

L'icona arancione dei duplicati compare accanto al menu delle azioni di un documento con possibili duplicati. Il suo suggerimento dice **Mostra duplicati**. Selezionala per aprire sotto la tabella il pannello dei duplicati e confrontare i documenti correlati. L'icona mostra solo informazioni e non modifica alcun documento.

Il modo in cui DocBits trova i duplicati si imposta per tipo di documento, vedi [Rilevamento dei duplicati](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). L'icona è un controllo diverso dal punto esclamativo rosso dopo il menu, che segnala che il documento deve essere riavviato.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-it.png" alt="Possibile duplicato con nome del file, numero di pagine, data di importazione e stato" width="640"><figcaption><p>Confronta il file indicato con il documento selezionato. La presenza di un risultato non basta per confermare che si tratti di un duplicato.</p></figcaption></figure>

## Convalidare

**Scopo:** controllare e correggere il documento.

**Convalidare** apre il documento nella schermata di convalida, esattamente come selezionando la sua riga. La voce è visibile se puoi modificare il documento e il suo stato lo consente. Non è offerta per documenti in elaborazione, in un workflow, in riavvio, completati, in uno stato di errore o in attesa di conferma della qualità.

## Assegnare a

**Scopo:** affidare un documento alla persona o al team che deve elaborarlo.

**Assegnare a** apre una finestra di dialogo. Se vuoi, seleziona prima una sotto-organizzazione, scegli se il documento va a un **utente** o a un **gruppo**, poi seleziona l'utente o il gruppo e conferma. Al termine l'elenco viene aggiornato.

La voce è visibile se puoi aggiornare il documento, questo non è completato, in un workflow, in elaborazione o in riavvio, e l'impostazione **Assegna a** della tua organizzazione te lo consente: **Solo per Admin** (solo gli amministratori, valore predefinito) oppure **Tutti gli Utenti**. Vedi [Impostazioni della dashboard](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-it.png" alt="Scelta della sotto-organizzazione e del destinatario" width="400"><figcaption><p>Scegli un utente o un gruppo e controlla il destinatario prima di salvare.</p></figcaption></figure>

## Flusso dei documenti

**Scopo:** capire quali fasi di elaborazione ha attraversato un documento e dove si è fermato.

**Flusso dei documenti** è disponibile per ogni documento e apre la cronologia di elaborazione in una pagina dedicata, come schede numerate con modulo, stato, durata e log per ogni fase. Vedi [Flusso del documento](document-flow.md) per come leggere le schede.

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-it.png" alt="Avanzamento della fattura nel flusso del documento" width="320"><figcaption><p>Su 15 passaggi, 12 sono completi e 3 sono in attesa. Il processo ha quindi raggiunto l’80%.</p></figcaption></figure>

## Scaricare

**Scopo:** riottenere il file originale.

**Scaricare** salva il file originale del documento. La voce è visibile se puoi visualizzare il documento e questo non è in elaborazione né in riavvio. Altre voci come **Download ZUGFeRD**, **Download Peppol** o **Download annotated** compaiono solo se il documento ha quel formato; vedi [Voci condizionali](#voci-condizionali).

## Scarica i file di anteprima

**Scopo:** leggere un documento elettronico (ad esempio una fattura elettronica) in una forma leggibile.

**Scarica i file di anteprima** salva il PDF di anteprima leggibile che DocBits ha creato per un documento elettronico. La voce è mostrata solo per i documenti che hanno un file di anteprima; i documenti scansionati o i normali PDF di solito non lo hanno.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-it.png" alt="Menu delle azioni di una fattura XML con due opzioni di download" width="255"><figcaption><p>«Scaricare» salva il file XML originale. Per leggere la fattura in formato PDF, scegli «Scarica i file di anteprima».</p></figcaption></figure>

## Riavvio

**Scopo:** elaborare di nuovo un documento da zero, ad esempio dopo aver modificato impostazioni che influiscono sull'estrazione, oppure quando l'elaborazione si è conclusa con un errore.

**Riavvio** elabora di nuovo il documento a partire dal file originale. DocBits scarta i dati estratti, lo stato del PO matching, gli avvisi, l'assegnazione al gruppo e il log di esportazione del documento ed esegue di nuovo l'intera elaborazione. Le correzioni che hai apportato non vengono conservate.

**Chi la vede:** gli amministratori, oppure altri utenti se l'impostazione **Riavvia** dell'organizzazione lo consente (**Solo per Admin**, **Solo Admin e Assegnatario**, **Tutti gli Utenti**) e se possono aggiornare il documento. Per gli utenti non amministratori lo stato deve essere **Pronto per la convalida**, uno stato di errore oppure un errore di esportazione, oppure il documento deve essere contrassegnato come bisognoso di riavvio. I documenti completati non possono essere riavviati.

**Limiti:** un documento già in elaborazione non può essere riavviato, a meno che non sia contrassegnato come bisognoso di riavvio. Se la tua organizzazione blocca i documenti completati, un documento bloccato viene rifiutato. Un documento in attesa di conferma della qualità viene solo confermato, non viene estratto di nuovo.

{% hint style="warning" %}
Il riavvio scarta i dati estratti e le tue correzioni. Controlla prima i messaggi di elaborazione (vedi [Flusso del documento](document-flow.md)) e usa invece [Riavvia i flussi di lavoro](#riavvia-i-flussi-di-lavoro) se devono essere eseguiti di nuovo solo i workflow.
{% endhint %}

## Riavvia con le pagine

**Scopo:** elaborare solo le prime pagine di un documento molto lungo, oppure tutte le pagine di un documento che era stato troncato.

**Riavvia con le pagine** fa lo stesso di **Riavvio**, ma prima chiede quante pagine elaborare. Scegli **Tutte le pagine** per elaborare l’intero file. Se scegli **Gamma da**, inserisci l’ultima pagina nel campo a destra. La prima pagina è sempre la 1 e l’ultima è impostata su 5 per impostazione predefinita. Seleziona **Riavvio**. Il documento viene elaborato di nuovo dal file originale, solo con le pagine fino a quel numero. Il limite viene memorizzato con il documento, quindi i successivi riavvii semplici lo mantengono finché non scegli **Tutte le pagine**. I valori non validi vengono rifiutati.

Valgono le stesse regole di visibilità di **Riavvio**, e la voce non è disponibile mentre un documento è in attesa di conferma della qualità. Vale lo stesso avviso sui dati scartati.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-it.png" alt="Intervallo limitato alla prima pagina" width="420"><figcaption><p>L’intervallo inizia sempre dalla pagina 1. Per elaborare solo questa pagina, inserisci 1 nel campo a destra.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-it.png" alt="Selezione di tutte le pagine" width="420"><figcaption><p>Seleziona tutte le pagine per rimuovere il limite precedente al prossimo riavvio.</p></figcaption></figure>

## Riavvia i flussi di lavoro

**Scopo:** eseguire di nuovo i workflow di un documento senza estrarlo di nuovo.

**Riavvia i flussi di lavoro** conserva i dati acquisiti così come sono. I workflow che appartengono allo stato attuale del documento vengono eseguiti di nuovo. Una finestra di conferma mostra quanti documenti sono interessati; poi un messaggio indica quanti workflow sono stati avviati, saltati o falliti. Un documento è considerato fallito se non è stato possibile eseguire alcun workflow, ad esempio durante un periodo di attesa o quando si applica un limite di esecuzione.

La voce è mostrata agli amministratori se i workflow sono attivi, e solo per i documenti in attesa di verifica o approvazione, rifiutati o in uno stato di errore. I documenti esportati sono esclusi di proposito per evitare una doppia esportazione. I risultati compaiono nei [Registri dei flussi di lavoro](../../../administration-and-setup/workflow/workflow-logs.md).

In **Tutti i flussi di lavoro corrispondenti**, togli la spunta ai flussi che vuoi escludere dal riavvio. Prima di confermare, controlla il numero di flussi sul pulsante. Seleziona **Annulla** per chiudere la finestra senza riavviare alcun flusso.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-it.png" alt="Due flussi selezionati per una fattura, «Approvazione fattura» e «Verifica scadenza»" width="560"><figcaption><p>In questo esempio il numero 1 nella domanda indica che hai selezionato un documento. Il numero 2 sul pulsante indica quanti flussi di lavoro verranno riavviati.</p></figcaption></figure>

## Registri dei documenti

**Scopo:** vedere cosa è successo a un documento e chi ne ha cambiato lo stato.

**Registri dei documenti** apre un popup con le voci registrate (**Modificato Da/A**, **Descrizione**, **Stato Precedente**, **Stato Attuale**). Per i dettagli del popup vedi [Registri dei documenti](README.md#registri-dei-documenti) nella guida della dashboard. La voce è sempre mostrata.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-it.png" alt="Intestazioni del registro del documento" width="800"><figcaption><p>Confronta le ultime due colonne per vedere come è cambiato lo stato. A sinistra trovi chi ha apportato la modifica, la data e la descrizione.</p></figcaption></figure>

## Registri del flusso di lavoro

**Scopo:** verificare quali workflow sono stati eseguiti per il documento e con quale risultato.

**Registri del flusso di lavoro** apre un pannello laterale accanto alla tabella con le esecuzioni dei workflow del documento; può essere aperto come pagina intera. La voce è mostrata agli amministratori quando i workflow sono attivi. Vedi [Registri dei flussi di lavoro](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-it.png" alt="Esecuzione riuscita del flusso «Approvazione fattura» con data, ora e durata" width="635"><figcaption><p>La spunta verde indica che il flusso si è concluso correttamente. Seleziona la freccia a sinistra del nome per vedere i dettagli di questa esecuzione.</p></figcaption></figure>

## Registri di esecuzione delle regole

**Scopo:** capire perché una regola di convalida, di trasformazione o di selezione del layout è scattata, ha modificato un valore o è rimasta silenziosa.

**Registri di esecuzione delle regole** apre il log delle regole del documento in una finestra a schermo intero; il documento e il suo tipo sono già compilati. La vista è di sola lettura. La voce è mostrata agli amministratori quando il tipo di documento usa Gestisci layout, Regole di trasformazione o Regole di convalida personalizzate. Vedi [Log di esecuzione delle regole](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-it.png" alt="Filtri per l’esecuzione delle regole" width="508"><figcaption><p>Scegli il tipo di regola e verifica se è stata eseguita e con quale risultato.</p></figcaption></figure>

## Analizzare

**Scopo:** ottenere una spiegazione di come il documento è stato elaborato, compresi i tempi.

**Analizzare** apre l'analisi del documento da parte dell'assistente in un pannello accanto alla tabella; nelle finestre strette il pannello si sovrappone alla tabella. Selezionando di nuovo **Analizzare** per lo stesso documento, l'analisi riparte da capo. La voce è disponibile quando un amministratore ha attivato l'**assistente di convalida** in **Impostazioni → Organizzazione e accesso → Informazioni sulla società → Assistenti**; vedi [Informazioni aziendali](../../../administration-and-setup/settings/global-settings/company-information/README.md). La stessa analisi si apre dal popup dello stato. Se per il documento non sono stati registrati tempi di elaborazione, il pannello lo segnala.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-it.png" alt="Durata delle fasi di elaborazione" width="380"><figcaption><p>L’estrazione ha richiesto 4,46 secondi. I tempi di attesa sono riportati separatamente. Alcune fasi tecniche hanno nomi in inglese.</p></figcaption></figure>

## Cancellare

**Scopo:** rimuovere i documenti che non servono, come i caricamenti di prova o i duplicati.

**Cancellare** rimuove il documento dalla dashboard dopo che hai confermato l'avviso **Il documento verrà eliminato**. Serve l'autorizzazione a eliminare il documento. I documenti già esportati o completati e quelli in elaborazione (in esecuzione, in un workflow, in riavvio) non possono essere eliminati.

L'eliminazione contrassegna il documento come eliminato (soft delete); vedi [Scadenza dei documenti](../../../administration-and-setup/settings/document-processing/documents-expiry.md) per sapere per quanto tempo i documenti eliminati vengono conservati. Se elimini più documenti insieme e alcuni non possono essere eliminati, un messaggio ne indica i motivi.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-it.png" alt="Conferma prima di eliminare il documento" width="453"><figcaption><p>Annulla l’operazione per conservare il documento.</p></figcaption></figure>

## Voci condizionali

Queste voci compaiono solo in situazioni particolari.

| Voce | Visibile quando | Effetto |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | Valgono le condizioni di **Scaricare** e il documento ha quel formato. | Salva il file in quel formato. |
| **Go to export** | Il documento ha un risultato di esportazione con un indirizzo. | Apre l'indirizzo di esportazione in una nuova scheda del browser. |
| **Restart export** | Puoi aggiornare il documento e il suo stato è un errore di esportazione, oppure è contrassegnato come bisognoso di riavvio. | Avvia di nuovo l'esportazione. |
| **Retry failed export** | Stato di errore di esportazione. | Ripete l'esportazione solo per le destinazioni che hanno fallito. |
| **Return to validation** | Sei amministratore e l'opzione dell'organizzazione **Return to Validation (Exported Docs)** è attiva. | Riporta in convalida un documento esportato. |
| **Unarchive** | Il documento è archiviato e puoi aggiornarlo. | Ripristina il documento dall'archivio. |
| **Export history** | Lo stato è errore di esportazione, **Completato** o **Esportato**. | Mostra i tentativi di esportazione del documento. |

Prima di ripetere più volte un'esportazione, leggi l'errore di esportazione: la causa di solito si trova nella mappatura o nel sistema ricevente.

## Pagine correlate

* [Dashboard](README.md)
* [Stato dei documenti](document-status.md)
* [Flusso del documento](document-flow.md)

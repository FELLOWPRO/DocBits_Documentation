---
description: "Distinguere eventi, condizioni, ordine di esecuzione, test e attivazione dei workflow."
---

# Quando viene eseguito il mio workflow?

Un workflow richiede un motivo di esecuzione e condizioni corrispondenti. **Document type is Invoice** seleziona i documenti; non significa che ogni modifica a una fattura avvii automaticamente una nuova esecuzione.

<figure><img src="../../../.gitbook/assets/workflow-execution-it-v3.png" alt="Esempi concettuali: una sequenza standard lineare esegue le azioni solo quando le sue condizioni sono soddisfatte; altrimenti la sequenza si interrompe. Un nodo di condizione avanzato può utilizzare percorsi di risultato configurati separatamente. Un percorso prosegue solo se esiste un collegamento. Le diramazioni standard facoltative sono omesse; non è una schermata dell’interfaccia DocBits."><figcaption>Esempi concettuali: una sequenza standard lineare esegue le azioni solo quando le sue condizioni sono soddisfatte; altrimenti la sequenza si interrompe. Un nodo di condizione avanzato può utilizzare percorsi di risultato configurati separatamente. Un percorso prosegue solo se esiste un collegamento. Le diramazioni standard facoltative sono omesse; non è una schermata dell’interfaccia DocBits.</figcaption></figure>

## Dall’evento all’azione

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4" %}

**Video:** Quando si avvia un workflow · 0:42 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.vtt)

<details>

<summary>Trascrizione</summary>

**Un cambio di stato avvia i workflow** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=0.25)

I workflow si avviano quando cambia lo stato di un documento. La prima volta è quando un nuovo documento diventa pronto per la validazione. I workflow vengono eseguiti in background e, mentre sono in esecuzione, il documento è bloccato.

**Workflow In Progress: the document is locked** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=15.583)

Nel dashboard dei documenti il documento mostra Workflow In Progress. Non può essere aperto, così nessuno lo modifica mentre un workflow ci lavora.

**Done: the status is back** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=26.683)

Quando i workflow sono terminati, il dashboard si aggiorna da solo: il documento mostra di nuovo il suo stato e si apre come al solito. Per vedere cosa hanno fatto i workflow, apri il menu del documento e scegli Workflow logs.

</details>

1. Controllare organizzazione, autorizzazioni e modulo Workflow, oltre all’abilitazione Advanced quando necessaria.
2. Individuare il motivo: elaborazione del documento, chiamata manuale esplicita o trigger di evento supportato. Usare solo i trigger realmente disponibili nel catalogo della propria versione.
3. In Standard Workflow devono risultare vere When e tutte le condizioni And. Una condizione falsa interrompe quella sequenza lineare.
4. In Advanced Workflow, ingresso e uscite dei risultati collegate determinano il percorso. Una condizione And falsa può proseguire tramite arancione; rosso gestisce un errore di valutazione.
5. Verificare il risultato nel punto appropriato: risposta del test, esecuzione persistita, documento o sistema destinatario.

**Start** è un ingresso manuale. Il pacchetto utilizza When per Fattura e il numero esatto di formazione per soddisfare i requisiti dell’interfaccia corrente. Importarlo disattivato ed eseguire test manuali. Un test manuale riuscito non dimostra l’attivazione automatica tramite eventi documentali.

## Salvare, provare e attivare

| Stato | Significato |
| --- | --- |
| Bozza locale | La copia nel browser non sostituisce il salvataggio sul server. |
| Salvato | La configurazione esiste. Controllare separatamente l’attivazione: salvare una nuova regola può già attivarla. |
| Test Advanced | Valuta il grafico corrente, comprese modifiche non salvate. Le azioni documentali vengono simulate. |
| Attivato | La regola può essere considerata per il relativo evento. Provare tale evento separatamente. |

Test Manager e la finestra di test Advanced sono superfici di esecuzione diverse. Il solo confronto dello stato non conferma assegnazione, notifica o consegna di un’esportazione. Verificare gli effetti della modalità scelta prima di usare documenti reali.

## Più workflow ed esecuzioni ripetute

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.mp4" %}

**Video:** Workflow execution order · 1:14 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**I numeri bassi vanno prima** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.mp4#t=0.25)

Quando un documento raggiunge uno stato, ogni Workflow attivo che corrisponde viene eseguito, uno dopo l'altro. La colonna Workflow Execution Order fissa la sequenza: i numeri bassi vanno prima.

**Edit execution order** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.mp4#t=16.016)

Per cambiarlo, apri le azioni di un Workflow e scegli Edit execution order. Inserisci un numero da zero a mille. I nuovi Workflow partono da cinquecento, e quelli con lo stesso numero vanno in ordine alfabetico.

**Ognuno vede cosa hanno fatto i precedenti** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.mp4#t=31.916)

L'ordine conta perché ogni Workflow lavora con ciò che hanno lasciato i precedenti. Un Workflow successivo vede i campi impostati da uno precedente. Le schede agiscono subito, anche quando assegnano o esportano il documento. Solo le schede di assegnazione sequenziale, la scheda di esportazione in coda e i prompt di DocOperator aspettano che l'ultimo Workflow sia finito. E se un Workflow finisce con una condizione non riuscita o un errore, i successivi vengono eseguiti comunque.

**Prima preparare, poi decidere** · [0:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/it.mp4#t=59.316)

Uno schema semplice: dai numeri bassi ai Workflow che preparano i dati, per esempio impostando campi, e numeri più alti a quelli che controllano, instradano o approvano il documento. Lascia degli spazi, così i nuovi Workflow ci stanno in mezzo.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.mp4" %}

**Video:** Workflow execution limits · 0:49 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Limite di esecuzione raggiunto** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.mp4#t=0.25)

Un Workflow può essere eseguito sullo stesso documento solo un numero limitato di volte. Quando un Workflow ha raggiunto quel limite, i Registri del flusso di lavoro del documento lo indicano in alto.

**L'icona rossa segnala il Workflow** · [0:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.mp4#t=13.183)

Ogni esecuzione di un Workflow che ha raggiunto il limite porta questa icona rossa accanto al nome. Passaci sopra per vedere il motivo.

**Per Workflow e per documento** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.mp4#t=23.283)

Il limite conta le esecuzioni di un Workflow su un documento. Una volta raggiunto, quel Workflow viene saltato per questo documento, mentre tutti gli altri continuano a essere eseguiti.

**Capire perché è partito così spesso** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/it.mp4#t=34.783)

Se un Workflow raggiunge il limite, guarda nei suoi registri perché è stato eseguito così spesso. Controlla per esempio se cambia qualcosa che lo riavvia, e restringi le sue condizioni così che venga eseguito solo quando deve.

</details>

I valori inferiori dell’**execution order** vengono elaborati prima. Per esempio, il workflow 100 prepara un campo e il 200 lo controlla. Usare valori distinti e confermare i dati effettivamente letti in una nuova esecuzione. La posizione di una scheda Advanced sul canvas non determina l’ordine.

**Change Status to → Trigger Workflows** può avviare un’altra esecuzione. **Run Workflow** richiama un workflow selezionato. Entrambi richiedono condizioni deliberate; nessuno garantisce una sola esecuzione. Limitare attività ed esportazioni mediante lo stato del processo e provare esplicitamente un secondo passaggio. Una semplice marca di completamento non protegge in generale dai duplicati simultanei.

Proseguire con il [caso Advanced](advanced-workflow-case-study.md), il [pacchetto di formazione](workflow-training-kit.md) e la [diagnosi](workflow-troubleshooting.md).

## WF-01: Esercizio e collaudo

Registrare evento, filtro, attivazione e versione. Verificare due esecuzioni e ordine 100/200 con un campo successivo realmente letto. Distinguere richiesta attesa ed esecuzione osservata.

[Percorso](README.md)

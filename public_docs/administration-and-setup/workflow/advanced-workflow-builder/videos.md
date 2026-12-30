---
description: "Cinque capitoli narrati su Advanced Workflows e Workflow Logs in italiano, con sottotitoli e trascrizioni."
---

# Video di Advanced Workflow

Scopri come costruire, testare e diagnosticare un Advanced Workflow. Ogni capitolo ha una narrazione in italiano; le durate sono elencate qui sotto.

Il primo capitolo presenta Roberto, poi mostra le sue azioni nel vero designer DocBits. Anche i due capitoli successivi usano bozze dimostrative reali di DocBits. L’anteprima della ricerca delle esecuzioni mostra l’elaborazione reale dei documenti e i comandi dei registri con risultati vuoti. Il capitolo di diagnosi usa ancora diagrammi didattici etichettati. Per le descrizioni complete dei comandi, consulta la [guida Advanced Workflows](README.md), [Barra strumenti e canvas](toolbar-and-canvas.md), [Nodi](nodes.md), [Variabili](variables.md) e [Convalida e test](validation-and-testing.md).

I file dei sottotitoli sono disponibili in formato WebVTT sotto ogni video. Apri la trascrizione espandibile per leggere la spiegazione senza riprodurre il video.

| Capitolo | Durata |
| --- | --- |
| [1. Costruttore e canvas](#builder-and-canvas) | 3:35 |
| [2. Nodi e percorsi](#nodes-and-routes) | 1:53 |
| [3. Variabili, test e attivazione](#variables-tests-and-activation) | 1:55 |
| [4. Trovare l’esecuzione pertinente](#find-the-relevant-execution) | 1:48 |
| [5. Seguire i nodi e diagnosticare](#trace-nodes-and-diagnose) | 1:51 |

## Costruttore e canvas {#builder-and-canvas}

Conosci Roberto e segui la sua spiegazione direttamente nell’interfaccia reale di DocBits in italiano. Osserva Workflow Dashboard, Workflow List e License prima che apra una bozza non salvata nel designer. Guardalo dare un nome a una bozza, configurare un controllo dell’importo della fattura e due azioni, disporre le schede, collegare entrambi i percorsi ed esaminare le opzioni di test con documento e Custom Data. L’account dimostrativo blocca la validazione perché non dispone di un abbonamento Advanced Workflow; il workflow resta non salvato e inattivo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4" %}

[Apri video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.vtt) · [Trascrizione (testo)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.txt) · 3:35

| In questo video | Inizio |
| --- | --- |
| Presentazione dell’amministratore | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=0) |
| Controllare l’accesso | [0:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=4) |
| Dare un nome al workflow | [0:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=30) |
| Configurare il controllo importo | [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=46) |
| Aggiungere l’azione Approval | [1:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=73) |
| Aggiungere l’azione Standard | [1:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=94) |
| Disporre le schede | [1:56](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=116) |
| Collegare i percorsi | [2:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=132) |
| Preparare i test | [2:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=158) |
| Validare, salvare e attivare | [3:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v8/it.mp4#t=185) |

<details>
<summary>Trascrizione</summary>

**Presentazione dell’amministratore**

Qui mi occupo di DocBits. Ti mostro come costruisco un controllo delle fatture e collego i suoi due percorsi.

**Controllare l’accesso**

Parto da Workflow Dashboard e apro Workflow List. Poi controllo License. Workflow e Advanced Workflow richiedono entrambi un accesso attivo. Con entrambi abilitati, New Workflow offre Advanced Workflow. Questo account di documentazione non ha un abbonamento workflow attivo, quindi il video prosegue con un’anteprima non salvata nel designer.

**Dare un nome al workflow**

Lavoro nel vero designer di DocBits. Per prima cosa assegno un nome chiaro a questa bozza. Controlleremo l’importo di una fattura e poi useremo due semplici azioni per mostrare i percorsi possibili. Questa dimostrazione resta non salvata.

**Configurare il controllo importo**

Apro Add e scelgo And. Sotto Document Field, seleziono la condizione Docfield. Imposto il campo su total amount. Poi scelgo Greater Than. E inserisco mille. Usate la chiave del vostro campo documento. Un importo esattamente uguale a mille non supera questo confronto.

**Aggiungere l’azione Approval**

Ora aggiungo una scheda Then da Document Field. L’azione imposta un campo del documento. Uso la chiave dimostrativa approval_route e inserisco Approval. Questo etichetta il percorso. Un processo di approvazione reale richiede le proprie azioni aziendali.

**Aggiungere l’azione Standard**

Aggiungo una seconda scheda Then con la stessa azione. L’azione imposta un campo del documento. Uso la chiave dimostrativa approval_route. Questa volta il campo dimostrativo riceve il valore Standard. Entrambe le schede sono configurate. Servono ancora le connessioni per stabilire quale azione viene eseguita.

**Disporre le schede**

Trascino le schede per ottenere una disposizione leggibile. Le due azioni vanno a destra. La condizione sta al centro, con Start a sinistra. Spostare una scheda cambia la posizione. Non crea una connessione.

**Collegare i percorsi**

Trascino dall’uscita di Start all’ingresso della condizione. Il percorso Success arriva ad Approval con una connessione blu. Il percorso arancione Failed Condition arriva a Standard. Red Error è un’uscita distinta per gli errori di valutazione. Qui resta scollegata. In un workflow di produzione, decidete come gestire questi errori.

**Preparare i test**

Il pulsante Test nella barra degli strumenti apre Select Test Document. Posso selezionare un documento dimostrativo oppure preparare Custom Data completi. Provate importi superiori, inferiori ed esattamente pari a mille. Verificate anche un importo mancante. Questo account non ha un abbonamento Advanced Workflow. Mostro la preparazione dei test, non un risultato eseguito.

**Validare, salvare e attivare**

Individuo Validate per controllare connessioni e impostazioni delle schede. Questo account blocca la validazione perché l’abbonamento non è disponibile. In un account abilitato salverei esplicitamente sul server. Poi controllerei separatamente l’attivazione. Prima del primo salvataggio l’interruttore è disabilitato. L’indicatore della bozza automatica riguarda una copia locale nel browser. Non significa che questo workflow sia salvato o abilitato.

</details>

## Nodi e percorsi {#nodes-and-routes}

Segui una bozza dimostrativa collegata nel vero designer DocBits. Osserva i percorsi di successo, condizione falsa ed errore, poi collega due nodi sorgente a Wait ALL, Wait ANY e OR. Le azioni di esempio scrivono valori dimostrativi per identificare i percorsi.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/it.mp4" %}

[Apri video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/it.vtt) · 1:53

<details>
<summary>Trascrizione</summary>

Start è l’ingresso manuale. When definisce un trigger di evento. Nessuno dei due accetta connessioni in ingresso. And verifica una condizione. Then esegue un’azione. Entrambi i costruttori condividono il catalogo delle schede. Le note spiegano il progetto senza essere eseguite.

Trascina un’uscita sull’ingresso successivo. Nel designer, blu significa successo, arancione condizione falsa, rosso errore. And ha tre risultati. Then ha successo ed errore. Le viste di esecuzione mostrano il successo in verde.

Verifica se una fattura supera una soglia. Collega blu all’approvazione, arancione all’elaborazione normale e rosso alla gestione degli errori. Una condizione falsa può continuare sul percorso collegato. Non arresta tutti i rami.

Wait ALL unisce i rami. Ogni sorgente deve aver seguito un percorso collegato alla giunzione. Collega entrambi i controlli richiesti e l’azione successiva. Un percorso non selezionato non può fornire un risultato richiesto.

Wait ANY e OR uniscono i rami quando almeno una sorgente ha seguito un percorso collegato. OR richiede due nodi sorgente diversi. Queste giunzioni non creano scelte esclusive né annullano altre azioni. Prova l’intero grafo.

Mantieni i nodi di elaborazione raggiungibili da un ingresso. Evita cicli e connessioni in ingresso ai nodi di ingresso. Includi un’azione Then. Convalida i percorsi modificati. I nodi Delay importati richiedono una durata positiva. Il menu Add attuale non offre Delay.

</details>

## Variabili, test e attivazione {#variables-tests-and-activation}

Segui il workflow di fatture collegato nel vero designer DocBits. Apri Variables, confronta i tipi e il modulo del riferimento al documento, individua Validate, prepara test con documento o Custom Data e identifica Save e attivazione. Le scene di test mostrano la configurazione di input di esempio; non mostrano un risultato eseguito.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/it.mp4" %}

[Apri video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/it.vtt) · 1:56

<details>
<summary>Trascrizione</summary>

Apri Variables con l’icona delle parentesi graffe. Scegli Text, Number, Yes or No oppure Document. La ricerca trova i nomi delle variabili. Una variabile Document archivia un riferimento impostato da un’azione workflow dedicata. Questo modulo non accetta valori di documento.

Scegli un nome univoco, un tipo e un valore iniziale. Creazione, modifica ed eliminazione delle variabili vengono salvate immediatamente per l’organizzazione. Altri workflow possono condividere questi valori. Salvare o scartare il canvas non può annullare le modifiche alle variabili.

Seleziona Validate. Esamina errori e avvisi sopra il canvas. Fai clic su un messaggio per mettere a fuoco il nodo. Controlla azioni, connessioni di ingresso, handle, cicli e unioni. Una validazione strutturale non dimostra che i dati di esecuzione siano corretti.

La riproduzione nella barra degli strumenti apre Select Test Document. Scegli un documento, Custom Data o Test Without Document per schede indipendenti. Start avvia direttamente. I test usano il canvas attuale, comprese le modifiche non salvate, e simulano azioni distruttive.

Prepara test separati sopra, sotto ed esattamente a mille, oltre ai dati mancanti. Dopo l’esecuzione, esamina messaggi e durate dei nodi: verde successo, arancione falso, rosso errore, grigio saltato. Ripeti i test dopo le correzioni; usa Test Manager per scenari ripetibili.

Il salvataggio automatico conserva una bozza locale nel browser circa ogni trenta secondi dopo le modifiche. Salva esplicitamente sul server. L’interruttore di attivazione non è disponibile prima del primo salvataggio. Verifica lo stato abilitato in Workflow List prima di attendere l’esecuzione automatica.

</details>

## Trovare l’esecuzione pertinente {#find-the-relevant-execution}

{% hint style="info" %}
Anteprima da provare: azioni reali sui documenti DocBits, Document Flow, tempi dei passaggi, Workflow Logs vuoti e filtri di stato e data. Il documento dimostrativo non ha un’esecuzione Advanced Workflow salvata. Questa anteprima non include righe di esecuzione, paginazione né diagnosi dei nodi.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/it.mp4" %}

[Apri video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/it.vtt) · 1:48

<details>
<summary>Trascrizione</summary>

**Iniziare dal documento**

Nel Dashboard del documento, apri il menu Actions e scegli Document flow. La cronologia reale di elaborazione mostra importazione e OCR. Apri un passaggio per esaminare i tempi di attesa e di elaborazione. Questi passaggi di elaborazione sono distinti dai nodi Advanced Workflow.

**Leggere i contatori reali**

Qui vedi Workflow Logs per lo stesso documento. Il blu è il totale, il rosso gli errori, il giallo le condizioni non soddisfatte e il verde i successi. Questo documento dimostrativo non ha esecuzioni workflow registrate. Tutti e quattro i contatori mostrano quindi zero.

**Controllare le colonne delle esecuzioni**

La tabella ha colonne per nome del workflow, ora di creazione, durata di esecuzione e risultato. Usa il timestamp per distinguere le esecuzioni ripetute. Questa anteprima non ha una riga di esecuzione da aprire. Un elenco vuoto da solo non dimostra un errore di esecuzione.

**Aprire i filtri di stato**

L’icona di regolazione apre il menu dei filtri reale. Scegli l’ordinamento per nome o per ora di creazione e seleziona l’ordine crescente o decrescente. Lo stato offre successo, condizione non soddisfatta ed errore. L’interfaccia mostrata qui è la schermata reale di DocBits.

**Scegliere le date e cancellare i filtri**

Scegli un periodo con i campi di inizio e fine o il calendario. Le date usano anno, mese e giorno. Applicare richiede i risultati. Cancella i filtri reimposta la selezione. Svuota la ricerca separatamente. Il calendario mostra i nomi dei mesi in italiano in questa versione.

**Anteprima: manca un’esecuzione salvata**

Questa anteprima permette di controllare la navigazione nel documento, i dettagli di elaborazione e i comandi dei registri. Serve ancora un’esecuzione Advanced Workflow salvata per mostrare righe reali, paginazione, percorsi e messaggi dei nodi. Questi risultati non sono simulati in questo video.

</details>

## Seguire i nodi e diagnosticare {#trace-nodes-and-diagnose}

Espandi un’esecuzione avanzata, seleziona i nodi, distingui condizioni false, errori e nodi saltati, esamina i risultati delle unioni, poi correggi, testa e verifica il workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/it.mp4" %}

[Apri video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/it.vtt) · 1:51

<details>
<summary>Trascrizione</summary>

Espandi la riga del workflow. Un’esecuzione avanzata mostra il grafo a sinistra e i messaggi a destra. I workflow Standard mostrano una sequenza di schede. I dati di esecuzione disponibili descrivono quella esecuzione, che può differire dal designer attuale.

Sposta o ingrandisci il grafo, poi fai clic su un nodo. Card Logs mostra i suoi messaggi. Anche i nodi di controllo, compresi Wait ALL e Wait ANY, possono mostrare messaggi di livello nodo. Leggi il messaggio insieme al nodo selezionato e al timestamp dell’esecuzione.

Verde significa successo, arancione condizione falsa, rosso errore e grigio saltato. Un nodo saltato non è stato eseguito. Prima di modificare quel nodo, verifica se è stato selezionato un altro ramo o se mancava un ingresso richiesto alla giunzione.

Segui il percorso reale dall’ingresso. Per un controllo importo falso, esamina l’arancione. Per un errore, leggi il messaggio ed esamina il rosso. Un gestore di errori può riuscire mentre l’esecuzione complessiva riporta ancora l’errore originale.

Per Wait ALL, controlla ogni sorgente e risultato collegato. Per ANY o OR, cerca una sorgente corrispondente. Due handle dallo stesso nodo non sono approvazioni indipendenti. Un risultato di condizione arancione può essere intenzionale.

Annota nome del workflow, riferimento del documento, timestamp, nodo e messaggio esatto. Correggi configurazione o dati, poi prova uno scenario ripetibile. Salva e verifica l’attivazione. Confronta una nuova esecuzione con quella precedente. I log precedenti descrivono ancora il comportamento precedente.

</details>

Continua con la [guida Advanced Workflows](README.md) o i [Workflow Logs](../workflow-logs.md).

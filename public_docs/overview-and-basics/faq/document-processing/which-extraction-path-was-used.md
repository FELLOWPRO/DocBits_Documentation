# Quale percorso di estrazione è stato usato?

Alla domanda "Perché questa tabella appare così?" si risponde scoprendo *cosa* ha fatto DocBits per questo documento: regole salvate, tabella AI, quale livello AI e dove qualcosa è andato storto. Questa pagina è la checklist che supporto e partner usano prima di modificare qualsiasi configurazione.

## 1. Guarda le schede nella schermata di validazione

Apri il documento e osserva le schede sopra la tabella delle voci di riga:

| Cosa vedi | Percorso |
|---|---|
| Righe nella scheda **Tabella estratta** | Percorso basato su regole. Il fornitore ha una tabella addestrata; le righe provengono dalle regole di coordinate salvate e l'AI non è intervenuta (tranne che per le colonne contrassegnate *Utilizzare l'IA*). |
| Righe nella scheda **AI Tabella estratta**, campo *Tag* sotto | Percorso AI. Nessuna regola salvata ha trovato corrispondenza; l'estrazione AI della tabella ha prodotto le righe, usando il livello AI dell'organizzazione oppure il livello impostato per questo fornitore in *Altre impostazioni* → *Modello AI basato sul fornitore*. |
| La scheda **AI Tabella estratta** è in grigio, tooltip *Tabella AI disattivata: È in uso una tabella addestrata su misura.* | Questo documento non ha una tabella AI. O le regole salvate hanno prodotto la tabella, o l'AI non ne ha restituita nessuna. Il tooltip è lo stesso in entrambi i casi; controlla le righe nell'altra scheda. |
| Nessuna scheda della tabella | Entrambe le impostazioni delle tabelle sono disattivate per l'organizzazione: nulla ha estratto la tabella. |
| *Nessuna voce di linea trovata* | Il percorso è stato eseguito ma non ha trovato righe (nessun testo leggibile, nessuna tabella sulla pagina, oppure le regole non corrispondono a questo layout). |

I campi di intestazione hanno una propria icona di origine accanto al valore. Il testo appare passando il mouse sull'icona. Descrive il campo di intestazione, non la tabella.

| Testo dell'icona | Da dove proviene il valore |
|---|---|
| *Riconosciuto dall'IA* | L'AI ha letto il valore nel documento. |
| *Trovato da una regola addestrata* | DocBits ha appreso il valore da un documento o da una selezione precedente. |
| *Regola addestrata* | Una regola di estrazione salvata ha letto il valore nella posizione addestrata. |
| *Tratto dalla fattura elettronica* | Il valore proviene dai dati XML o EDI del documento, non è stato letto dalla pagina. |
| *Calcolato da altri campi* | DocBits ha calcolato il valore. |
| *Compilato a partire dai dati anagrafici* | Il valore proviene dai dati anagrafici. Un testo più specifico può indicare la tabella dei dati anagrafici o che il valore è stato preso dall'ordine di acquisto. |
| *Non registrato* | Per questo valore non è stata salvata alcuna origine. |

## 2. Controlla la configurazione del fornitore

* **Settings → Elaborazione del documento → Classification and Extraction → Modello AI**: la tabella sotto il selettore elenca ogni fornitore con un modello memorizzato o un addestramento. Un fornitore in questo elenco con *dati di addestramento* ha regole salvate; *reimposta i dati di addestramento* le rimuove.
* **Settings → Elaborazione del documento → OCR Settings**: *Usa E-Text se disponibile* e *Usa i dati AI per le tabelle* cambiano il testo che l'estrazione vede. Un fornitore può sovrascrivere l'E-Text in *Altre impostazioni* nella schermata di validazione.
* **Settings → Document Processing → Document Types → Colonne della Tabella**: flag nascosta, obbligatoria e *Utilizzare l'IA*. Una colonna nascosta non viene mai compilata; una colonna *Utilizzare l'IA* viene compilata dall'AI anche per i fornitori con regole.

## 3. Riproduci senza l'interfaccia (API / MCP)

Con accesso all'API o all'MCP puoi porre le stesse domande in modo programmatico:

| Domanda | Strumento |
|---|---|
| Cosa ha estratto DocBits in totale? | `get_document(doc_id)`: stato e `extracted_data` completo con campi di intestazione e tabelle. |
| Questa tabella è stata prodotta dall'AI? | `get_extracted_tables(doc_id)`: ogni tabella riporta `is_ai_table: true/false`. |
| Cosa danno le regole, cosa dà l'AI? | `get_table_extraction_report(doc_id, mode="nonai")` e di nuovo con `mode="ai"`: il report mostra la struttura configurata, le righe estratte e l'anteprima della pagina per ciascun percorso. Confronta i due. |
| Quale esecuzione ha prodotto la tabella, con quali impostazioni? | `extraction_evidence` nella risposta di `get_table_extraction_report(doc_id)`: `saved_document_runs` contiene i dati salvati con il documento, `report_runs` le esecuzioni fatte per questo report, `current_organization_policy` l'impostazione attuale. Per i documenti meno recenti `historic_evidence_available` può essere `false`; in tal caso l'esecuzione salvata è sconosciuta. |
| Come vengono estratte in generale le tabelle di questo fornitore? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, senza `doc_id`: panoramica dei documenti del fornitore, limitabile con `start_date`, `end_date` e `limit`. |
| Quali colonne sono configurate, con quali flag? | `get_table_config(doc_type)` |
| Il livello AI fa differenza? | `compare_table_extraction_models(supplier_number, doc_id)` esegue Full, Fast e Nexus sullo stesso documento del fornitore. Non viene salvato nulla; le chiamate AI sono a pagamento. |
| Ripetere l'estrazione su questo documento | `extract_table_ai(doc_id)` (AI) oppure `restart_document(doc_id)` (intera pipeline). |
| Cosa ha registrato la pipeline per questo documento? | `get_document_logs(doc_id)` |

Gli strumenti del DocBits MCP sono descritti in [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md).

## 4. Leggi i log

Apri **Impostazioni → Sistema e amministrazione**. A seconda del tuo DocBits, il menu mostra una di queste due pagine:

* **Registrazione delle attività** mostra gli eventi dei servizi DocBits. Filtra per nome file o ID del documento in *Cerca nei registri* e usa il filtro *Servizio*.
* **Attività e audit** sostituisce Registrazione delle attività. Nella scheda *Sistema*, *Problemi con i documenti* elenca che cosa è andato storto e con quale documento. Questa pagina non ha né una ricerca nei log né un filtro per servizio.

Se hai configurato una connessione MCP di DocBits, `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` restituisce le righe di log di questi servizi, qualunque sia la pagina mostrata dal tuo menu. Senza `hours` considera solo l'ultima ora; il massimo è 168.

Per una domanda sulla tabella:

* I passaggi del documento vengono eseguiti in `api-celery`, l'estrazione della tabella in `extraction-service` e il riconoscimento del testo nei servizi il cui nome inizia con `ocr`. Se guardi solo il servizio `api`, non li vedi. Il filtro *Servizio* elenca solo i servizi che hanno registrato qualcosa per la tua organizzazione negli ultimi 30 giorni.
* Un'esecuzione normale registra, nell'ordine: documento ricevuto → OCR / E-Text → classificazione → estrazione dei campi → estrazione della tabella (ricerca delle regole, poi AI quando nessuna regola corrisponde) → validazione → cambio di stato. Il passaggio mancante o che segnala un errore è quello da esaminare.

## 5. Decidi: configurazione, dati o bug

| Sintomo | Causa più probabile | Passo successivo |
|---|---|---|
| Tabella corretta per il fornitore A, sbagliata per il fornitore B, stesso tipo di documento | Specifico del layout: il layout di B non ha regole, oppure ha regole vecchie che non gli corrispondono più | Addestra una volta la tabella di B (oppure elimina le regole di B in modo che subentri l'AI). |
| Tabella sbagliata per tutti i fornitori a partire da una certa data | Impostazione dell'organizzazione modificata (livello AI, estrazione strutturata, vision, colonne della tabella) | Confronta le impostazioni con la data della modifica; riavvia un documento per conferma. |
| Stesso documento: percorso regole vuoto, percorso AI corretto | Le regole non corrispondono a questa variante di layout | Addestra di nuovo con questo documento, oppure elimina le regole. |
| Stesso documento: entrambi i percorsi vuoti | Nessun testo leggibile (scansione senza testo OCR, PDF solo immagine) | Vista OCR nella schermata di validazione; abilita l'E-Text se il PDF ha un livello di testo; prova un'altra versione OCR. |
| Una colonna sbagliata su ogni riga, il resto corretto | Mappatura delle colonne o flag *Utilizzare l'IA* | Impostazioni Colonne della Tabella; rimappa nell'addestramento della tabella. |
| Righe mancanti alle interruzioni di pagina o dopo un subtotale | Layout che l'AI o le regole non hanno seguito | Addestra la tabella con un documento di più pagine; aggiungi un tag come *"la tabella continua a pagina 2"*. |
| Passaggio di estrazione assente nei log, documento bloccato in *running* | Infrastruttura (coda dei worker), non configurazione | Controlla le attività in sospeso (`get_pending_tasks_detail` tramite MCP) e contatta il supporto con l'ID del documento. |

## Cosa inviare al supporto

* ID del documento e organizzazione
* Quale scheda contiene le righe (Tabella estratta / AI Tabella estratta / nessuna) e il livello AI in uso
* Se il fornitore ha regole salvate e quando sono state salvate l'ultima volta
* Un documento di esempio in cui funziona e uno in cui non funziona, se li hai entrambi

## Pagine correlate

* [Risoluzione dei Problemi di Estrazione delle Tabelle](table-extraction-troubleshoot.md): qualità dell'estrazione, OCR, E-Text, messaggi sulla tabella
* [Campi di addestramento Linee/Tabella di addestramento](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [Tabella AI](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Registrazione delle attività](../../../administration-and-setup/settings/log-settings/README.md)

**Quale metodo ha estratto il valore?** · [Diagnosi](../../../practice/50-cases.md#set-6)

# Esempi

Una volta collegato DocBits MCP (vedi [Configurazione e setup](setup-and-configuration.md)), parli con il tuo assistente in linguaggio naturale: è lui a scegliere per te gli strumenti DocBits giusti. Qui sotto trovi cose realistiche che i clienti fanno, con il tipo di prompt che digiteresti e gli strumenti che l’assistente usa dietro le quinte.

{% hint style="info" %}
Funzionano allo stesso modo in Claude Code, Gemini CLI e Codex: i prompt sono in linguaggio naturale, non comandi.
{% endhint %}

## Assistenza rapida nella chat di DocBits

Apri le **Impostazioni** di DocBits e fai clic sulla **lampadina**. Scrivi una breve domanda nella pagina pertinente e premi **Invio**. Non serve conoscere il nome dello strumento. Le immagini mostrano la navigazione in un’organizzazione di prova e non dimostrano l’esecuzione di una chiamata MCP.

Il ruolo orienta la domanda. Per la chat occorre accedere alle impostazioni e l’assistente deve essere attivo. Solo gli amministratori dell’organizzazione possono confermare le modifiche proposte. Se non hai accesso, inoltra la domanda all’amministratore. L’assistente di convalida nel documento spiega i campi bloccanti e non può cambiare le impostazioni.

### Cliente · mancano delle fatture

> Dove controllo gli errori di importazione FTP e l’intervallo tra tentativi? Non mostrare dati di connessione e non modificare nulla.

Apri la pagina di importazione e chiedi dove controllare gli errori FTP. Apri le impostazioni dalla scheda e controlla la connessione e l’ultima importazione. L’assenza di errori di autenticazione non garantisce il successo dell’importazione.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-it.png" alt="Assistente delle impostazioni · Dove controllo gli errori di importazione FTP e l’intervallo tra tentativi?" width="375"><figcaption><p>Assistente delle impostazioni · Dove controllo gli errori di importazione FTP e l’intervallo tra tentativi?</p></figcaption></figure>

### Consulente junior · configurare le note di credito

> Dove trovo le impostazioni dei campi delle note di credito (CREDIT_NOTE)? Mostra il link senza modificare nulla.

Nei tipi di documento, chiedi dove si trovano i campi delle note di credito. Apri la scheda dei campi e verifica il gruppo interessato prima di aggiungere un campo.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-it.png" alt="Assistente delle impostazioni · Dove trovo le impostazioni dei campi delle note di credito (CREDIT_NOTE)?" width="375"><figcaption><p>Assistente delle impostazioni · Dove trovo le impostazioni dei campi delle note di credito (CREDIT_NOTE)?</p></figcaption></figure>

### Consulente senior · verificare una regola

> Dove si trova il registro di esecuzione delle regole di validazione personalizzate (Rule Execution Log)? Mostra il link senza modificare nulla.

Apri il registro indicato e cerca l’esecuzione tramite l’ID del documento. Individua la regola che ha segnalato il campo prima di considerare una modifica.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-it.png" alt="Assistente delle impostazioni · Dove si trova il registro di esecuzione delle regole di validazione personalizzate (Rule Execution Log)?" width="375"><figcaption><p>Assistente delle impostazioni · Dove si trova il registro di esecuzione delle regole di validazione personalizzate (Rule Execution Log)?</p></figcaption></figure>

### Consulente senior · differenze in un ordine

> Dove verifico le tolleranze di quantità e prezzo unitario per l’abbinamento degli ordini (PO Matching)? Non modificare nulla.

Apri le impostazioni del tipo di documento. Confronta le tolleranze di quantità e prezzo unitario con il documento. Prima di modificare i limiti, controlla l’unità di misura.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-it.png" alt="Assistente delle impostazioni · Dove verifico le tolleranze di quantità e prezzo unitario per l’abbinamento degli ordini (PO Matching)?" width="375"><figcaption><p>Assistente delle impostazioni · Dove verifico le tolleranze di quantità e prezzo unitario per l’abbinamento degli ordini (PO Matching)?</p></figcaption></figure>

### Amministratore dell’organizzazione · modificare l’estrazione dei codici QR

> Proponi di disattivare l’estrazione dei codici QR (QR_CODE_EXTRACTION). Mostrami la modifica da confermare.

Chiedi di mostrare cosa cambierebbe disattivando l’estrazione dei codici QR. Il nome tecnico nell’immagine è facoltativo. Il collegamento apre la pagina delle impostazioni. **Applicare** apre l’anteprima.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-it.png" alt="Amministratore dell’organizzazione · modificare l’estrazione dei codici QR" width="375"><figcaption><p>Amministratore dell’organizzazione · modificare l’estrazione dei codici QR</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-it.png" alt="Anteprima dell’estrazione dei codici QR per tutta l’organizzazione" width="375"><figcaption><p>Anteprima dell’estrazione dei codici QR per tutta l’organizzazione</p></figcaption></figure>

Verifica l’organizzazione e il passaggio da **Attivo** a **Spento**. Se annulli, come in questo esempio, il valore resta invariato. Conferma solo dopo aver verificato e approvato la modifica. Rileggi il valore e controlla il tempo per annullare la modifica, se l’opzione è disponibile.

## Guarda gli esempi video

Vedi [DocBits MCP in pratica](video-examples/README.md): lavoro quotidiano, amministrazione, pianificazione dei Workflow e approfondimenti Infor con grafici e briefing mattutini.

## Smistare la coda di lavoro

> *"Quanti documenti sono in attesa di validazione e di che tipo sono?"*

Usa `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. L’assistente riepiloga gli arretrati e può approfondire qualsiasi documento.

> *"Mostrami le fatture andate in errore oggi e spiegami perché."*

Usa `search_documents` / `query_document_dashboard` + `get_document_logs` per trovare i documenti in errore e spiegare l’errore a partire dai log.

## Trovare e ispezionare un documento

> *"Apri la fattura INV-2026-00231 e mostra i campi estratti e le righe."*

Usa `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. L’assistente restituisce i dati di intestazione e la tabella e, se vuoi vedere l’originale, può recuperare l’immagine della pagina con `get_page_image`.

> *"Cerca tutti i documenti del fornitore 'ACME GmbH' del mese scorso per oltre 10.000 €."*

Usa `search_documents` / `query_document_dashboard` con filtri per campo.

## Correggere e approvare

> *"Sul documento 84213 imposta il numero PO su 4500098123 e la data di scadenza su 2026-07-15, poi validalo."*

Usa `update_document_fields` e poi `validate_document`. L’assistente segnala eventuali errori di validazione, così puoi correggerli.

> *"Valida ed esporta il documento 84213 nell’ERP, ma mostrami prima l’anteprima di esportazione."*

Usa `get_export_preview` e poi `validate_and_export` una volta confermato.

## Correggere un’estrazione di tabella

> *"Alla tabella delle righe di questa bolla di consegna mancano due righe: riestrai con l’AI, nascondi la colonna *Charges* e mantieni questa impostazione per le prossime bolle di consegna con questo layout."*

Usa `extract_table_ai` per rieseguire la tabella AI sul documento, `apply_ai_table_formatting` per nascondere la colonna e `save_table_training_rules` per memorizzare il risultato per il layout riconosciuto; la bolla di consegna successiva con questo layout viene estratta allo stesso modo. `get_extracted_tables` mostra la tabella finale. Utile per i documenti in cui l’estrazione basata su regole ha perso delle righe.

## Analisi e reportistica

> *"Dammi un riepilogo per la direzione per questo mese: andamento dei volumi, tasso touchless e i 5 tipi di documento principali."*

Usa `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ottimo per un rapido aggiornamento alla direzione senza aprire la dashboard.

## Fatturazione elettronica (eDocs)

> *"Quali formati di fattura elettronica sono abilitati per noi e questo file ZUGFeRD viene estratto correttamente?"*

Usa `list_electronic_document_types` + `test_electronic_document`, poi `verify_electronic_documents` per confermare i campi estratti.

## Modifiche alla configurazione

> *"Abilita l’estrazione dei codici QR per la nostra organizzazione e conferma che la preferenza sia impostata."*

Usa `set_preference` (che svuota automaticamente la cache) + `get_preference` per confermare. Le chiavi per l'estrazione dei documenti sono elencate in [Chiavi delle preferenze](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#chiavi-delle-preferenze).

> *"Elenca i nostri tipi di documento e mostra le impostazioni dei campi di 'Invoice'."*

Usa `list_document_types` + `get_field_settings`.

## Verificare le impostazioni e diagnosticare i problemi con MCP

Consultare gli strumenti disponibili nella connessione. Dipendono dalla versione, dai permessi e dai moduli attivi. Le schermate mostrano dove verificare i risultati in DocBits. Confermare separatamente ogni modifica, anche per annullarla.

### Quali tipi di documento cambierebbero?

> Mostra le impostazioni delle note di credito e un’anteprima delle modifiche. Attendi la mia conferma.

![Tipi di documento con comandi distinti per attivazione ed estrazione](../../.gitbook/assets/doctypes-activation-20261207-it.png)

Controllare la riga e il comando. Se il valore attuale cambia, richiedere una nuova anteprima.

| Attività|Strumenti MCP |
| --- | --- |
| Trovare un’impostazione|`find_setting` cerca le impostazioni. `run_config_checks` verifica la configurazione. `search_docs` consulta la guida pubblica. |
| Modificare un valore|`apply_setting` mostra l’anteprima. Dopo la conferma, `confirm_setting_change` salva il valore. `undo_setting_change` ripristina quello precedente. |
| Modificare impostazioni correlate|Verificare l’ambito con `preview_settings_action`. Confermare con `confirm_settings_action` e utilizzare `undo_settings_action` per un annullamento autorizzato. |

### Perché mancano delle importazioni?

> Confronta gli errori di posta elettronica e FTP senza mostrare dati di connessione né modificare nulla.

![Opzioni di importazione FTP per la selezione dei file e i nuovi tentativi](../../.gitbook/assets/import-ftp-wizard-options-20261207-it.png)

Controllare il modello del nome file e l’intervallo tra tentativi. Il riepilogo della connessione omette percorsi e modelli.

| Attività|Strumenti MCP |
| --- | --- |
| Verificare le origini|`read_import_email` elenca le caselle di posta. `read_import_ftp` mostra lo stato FTP e i tentativi falliti. Confrontare con l’ultima importazione riuscita. |

### Perché il campo è stato segnalato?

> Mostra i risultati registrati per questa fattura. Prova una regola senza salvare modifiche.

![Registro di esecuzione delle regole con filtri per documento e risultato](../../.gitbook/assets/rule-execution-logs-page-20261207-it.png)

In NOVA cercare l’esecuzione tramite l’ID del documento. Una regola attiva potrebbe non essere stata eseguita.

| Attività|Strumenti MCP |
| --- | --- |
| Esaminare i risultati|`list_validation_rules` elenca le regole del tipo di documento. `explain_document_rules` spiega i risultati registrati. |
| Provare una regola|Passare `document_id` e uno solo tra `rule_id` e `rule` a `test_validation_rule`. Esaminare separatamente le proposte di miglioramento con `list_improvement_requests`. |

### Perché l’ordine non è stato abbinato?

> Verifica se l’ordine è arrivato e mostra gli scostamenti ricorrenti per questo fornitore. Lascia invariate le tolleranze.

![Impostazioni dell’ordine con tolleranze per quantità e prezzo unitario](../../.gitbook/assets/doc-type-settings-po-card-20261207-it.png)

Controllare l’unità di misura prima di valutare un aumento della tolleranza.

| Attività|Strumenti MCP |
| --- | --- |
| Verificare l’importazione|`get_po_sync_status` cerca il numero esatto dell’ordine. `read_po_matching` mostra le impostazioni di abbinamento. |
| Individuare ricorrenze|`touchless_get_po_match_patterns` usa `supplier_key` per analizzare gli abbinamenti automatici falliti e risolti manualmente negli ultimi 90 giorni. |

## Stato di salute e diagnostica

> *"L’API DocBits e il worker di elaborazione sono attivi in questo momento? Con quale utente sono collegato?"*

Usa `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Suggerimenti

- **Sii specifico sul documento**: un ID o un nome file esatto è la via più rapida; altrimenti l’assistente cercherà prima.
- **Chiedi un’anteprima prima di esportare**: `get_export_preview` mostra un riepilogo dei campi di intestazione e delle righe abbinate prima che `validate_and_export` avvii l’esportazione. Non è il file inviato all’ERP.
- **Si applicano le autorizzazioni**: l’assistente può fare solo ciò che il tuo utente DocBits o la tua chiave API è autorizzato a fare. Approvazioni ed esportazioni rispettano il tuo ruolo e le tue ACL.
- **Attenzione agli ambienti di produzione**: l’MCP agisce su dati reali. Negli ambienti cliente o di produzione preferisci azioni di lettura e anteprima e conferma prima di approvare, esportare o eliminare.

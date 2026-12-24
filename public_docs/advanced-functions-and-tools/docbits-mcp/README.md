# DocBits MCP

La mansione non conferisce permessi. Servono l’accesso alle impostazioni e l’assistente abilitato. Nel documento, l’assistente di convalida spiega i campi bloccanti. MCP usa i permessi dell’account collegato.

[Esempi](examples.md) · [50 casi pratici per attività](../../practice/50-cases.md) · [Assistente impostazioni](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/it.mp4" %}

DocBits espone un server **Model Context Protocol (MCP)** che consente agli assistenti AI di lavorare con i tuoi documenti, l'estrazione, la ricerca, le analisi e la configurazione, direttamente da una chat o da una sessione di programmazione. Qualsiasi client compatibile con MCP può collegarsi: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** o qualsiasi integrazione personalizzata.

Il server è montato sull'API DocBits all'indirizzo `/v3/mcp` ed è limitato alla tua organizzazione: ogni chiamata viene eseguita con le autorizzazioni dell'utente (o della chiave API) che ha effettuato la connessione.

{% hint style="info" %}
**Endpoint: utilizza la tua regione (UE o USA):**

- Produzione (UE): `https://eu.api.docbits.com/v3/mcp`
- Produzione (USA): `https://us.api.docbits.com/v3/mcp`

Consulta [Configurazione e setup](setup-and-configuration.md) per la matrice completa degli host e per scoprire come accedere con OAuth.
{% endhint %}

## Cosa puoi fare?

Con DocBits MCP un assistente può, per tuo conto:

- **Trovare e leggere documenti**: elencare, cercare (full-text e per campo), aprire un documento, leggerne lo stato, i log, le immagini delle pagine e l'anteprima di esportazione
- **Lavorare sui dati estratti**: leggere campi e tabelle estratti, correggere i valori dei campi, estrarre tabelle con l'AI, validare, approvare ed esportare nel tuo ERP
- **Interrogare la dashboard**: eseguire query sulla dashboard in linguaggio naturale e ispezionare le funzionalità di ricerca
- **Ottenere analisi**: riepiloghi per la direzione, tassi di successo, andamento dei volumi, tipi di documento principali e dettaglio delle attività in sospeso
- **Gestire le e-fatture (eDocs)**: elencare i tipi di documento elettronico, testare e verificare gli e-document, gestire gli attributi di estrazione personalizzati
- **Leggere e modificare la configurazione**: preferenze dell'organizzazione, tipi di documento, impostazioni dei campi, utenti e cache
- **Controllare lo stato di salute**: stato di API e Celery, utente corrente e informazioni sull'API

## Panoramica degli strumenti

DocBits MCP raggruppa ben oltre cento strumenti nelle categorie riportate di seguito (il numero esatto cresce a ogni rilascio; il tuo assistente elenca l'insieme attuale). La maggior parte rispecchia gli endpoint REST esistenti di DocBits; per i dettagli di richiesta/risposta consulta il [Riferimento API](../../README.md). Un assistente sceglie automaticamente lo strumento giusto in base alla tua richiesta; le tabelle sono una mappa di ciò che è disponibile.

**Effetto** indica se uno strumento legge soltanto dati (*Lettura*) o può modificare qualcosa (*Scrittura*). Gli strumenti di scrittura modificano documenti, impostazioni o regole della tua organizzazione, oppure avviano un'elaborazione. **Parametri principali** elenca i parametri più importanti; `*` indica un parametro obbligatorio.

### Documenti ed elaborazione

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `list_documents` | Elenca i documenti dell'organizzazione (filtrabili) | Lettura | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Apre un documento tramite ID o nome file | Lettura<br>Lettura | `doc_id`\*<br>`name`\* |
| `upload_document` | Carica un nuovo documento per l'elaborazione | Scrittura | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Stato attuale della pipeline di un documento | Lettura | `doc_id`\* |
| `get_document_logs` | Voci del log di elaborazione di un documento | Lettura | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Scorre per pagine i log dei servizi dell'organizzazione | Lettura | `page` |
| `restart_document` | Riesegue la pipeline di elaborazione | Scrittura | `doc_id`\* |
| `delete_document` | Elimina un documento | Scrittura | `doc_id`\* |
| `get_pending_documents_count` | Quanti documenti sono in attesa di validazione | Lettura | – |

### Estrazione e validazione

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Legge i campi di intestazione estratti | Lettura<br>Lettura | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Apre un documento come fa la schermata di validazione; recupera il successivo in coda | Lettura<br>Lettura | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Immagine della pagina per i controlli visivi | Lettura | `doc_id`\*, `page` |
| `update_document_fields` | Corregge o imposta i valori dei campi | Scrittura | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Esegue le regole di validazione dei campi | Scrittura | `doc_id`\* |
| `approve_document` | Approva un documento validato | Scrittura | `doc_id`\*, `notes` |
| `validate_and_export` | Valida e poi esporta nell'ERP | Scrittura | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Riepilogo dei campi di intestazione e delle righe abbinate prima dell'esportazione; non è il file inviato all'ERP | Lettura | `doc_id`\* |

### Estrazione delle tabelle

Tutto ciò che la schermata di validazione e le impostazioni delle colonne di tabella possono fare con le tabelle delle voci di riga. Gli strumenti di configurazione modificano i tipi di documento dell'organizzazione; gli strumenti di estrazione e correzione lavorano su un singolo documento; gli strumenti per le regole memorizzano ciò che DocBits ha appreso per un layout riconosciuto.

#### Configurazione

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `list_tables` | Tutte le tabelle delle voci di riga dell'organizzazione, comprese le tabelle predefinite ereditate | Lettura | – |
| `get_table_config` | Colonne di un tipo di documento, con i flag È necessario / Solo lettura / Nascosto / Utilizzare l'IA | Lettura | `doc_type`\* |
| `create_table` | Aggiunge una seconda tabella delle voci di riga a un tipo di documento | Scrittura | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Rimuove una tabella delle voci di riga e le sue colonne da un tipo di documento; le tabelle predefinite non possono essere eliminate | Scrittura | `table_id`\* |
| `add_table_column` | Aggiunge una colonna a una tabella | Scrittura | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Rimuove una colonna da una tabella | Scrittura | `column_id`\* |
| `set_ai_table_config` | Attiva o disattiva l'estrazione delle tabelle e l'estrazione AI delle tabelle per l'organizzazione e imposta la modalità di visione (`off`, `vision`, `hybrid`, `auto`) | Scrittura | `enabled`, `use_vision`, `vision_mode` |

#### Estrazione

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `extract_table_ai` | Esegue l'estrazione AI della tabella su un documento (testo o visione) | Scrittura | `doc_id`\*, `table_name` |
| `extract_table_only` | Estrae la tabella senza toccare i campi di intestazione (regole o AI) | Scrittura | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Estrazione basata su regole a partire dalle coordinate che fornisci, il primo passo di un addestramento delle tabelle tramite API | Scrittura | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Legge le tabelle delle voci di riga estratte | Lettura | `doc_id`\*, `table_name` |

#### Correzione

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Mostra l'effetto di una modifica di formattazione su una tabella AI, senza salvare il documento o una regola | Lettura | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Riformatta una tabella AI: aggiunge istruzioni AI, rimappa o nasconde colonne | Scrittura | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Applica la correzione di un utente a una tabella AI o a una tabella basata su regole | Scrittura | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Cambia quale colonna estratta alimenta quale colonna configurata; solo per tabelle basate su regole | Scrittura | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Regole

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `list_table_rules` | Tutte le regole di tabella salvate che si applicano a un documento | Lettura | `doc_id`\* |
| `save_table_rules` | Salva le regole di coordinate di `extract_table_nonai` per il layout riconosciuto | Scrittura | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Salva la tabella finale corretta come regola, così il documento successivo con questo layout viene estratto allo stesso modo | Scrittura | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Rimuove le regole salvate del layout del documento; per il documento successivo con questo layout si usa di nuovo l'AI | Scrittura | `doc_id`\* |

#### Report

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Come sono state estratte la tabella di un documento o le tabelle di un fornitore (regole, AI, modello), con anteprima | Lettura | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Fornitori per i quali puoi eseguire il report | Lettura | `limit`, `include_configuration` |
| `explain_table_extraction` | Spiega come la tabella AI di un documento ha ottenuto i suoi valori: configurazione, esecuzione, mappatura delle colonne e raccomandazioni | Lettura | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Estrae un documento di un fornitore con i livelli Full, Fast e Nexus e confronta le tabelle; non viene salvato nulla, le chiamate AI sono a pagamento | Lettura | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Ricerca e dashboard

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Ricerca full-text e per nome file | Lettura<br>Lettura | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Query della dashboard in linguaggio naturale | Lettura | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Mostra come è stata interpretata una query | Lettura | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Quali funzionalità di ricerca sono abilitate per l'organizzazione | Lettura | – |
| `diagnose_document_search` | Perché un documento compare o non compare per una data ricerca, classica e full-text a confronto | Lettura | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Se un documento è presente negli indici di documento, testo e vettoriale, e quando ciascuno è stato scritto | Lettura | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Legge le colonne mostrate nella dashboard dei documenti | Lettura | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Perché i documenti richiedono l'intervento umano e cosa modificare perché ne servano meno. Tutti gli strumenti di questa sezione sono di sola lettura, tranne `touchless_apply_change`, che scrive esattamente una modifica di impostazione di cui è stata vista l'anteprima.

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `touchless_get_summary` | Scorecard touchless dell'organizzazione: quanti documenti sono passati senza interventi, per periodo e segmento | Lettura | `period`, `doc_type` |
| `touchless_list_segments` | Valori per cui puoi segmentare i numeri (fornitore, tipo di documento, …) | Lettura | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Fornitori classificati in base a quanto lavoro manuale generano | Lettura | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Perché i documenti di un fornitore si fermano in attesa di una persona | Lettura | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Un problema ricorrente e i documenti che ha interessato | Lettura | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Cronologia touchless completa di un documento | Lettura | `doc_id`\* |
| `touchless_explain_pipeline` | In quale punto della pipeline si è fermato un documento o un cluster | Lettura | esattamente uno tra `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Perché il PO matching è riuscito o fallito, con il set di regole e il calcolo delle tolleranze | Lettura<br>Lettura | esattamente uno tra `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Cosa modificare, non solo cosa è andato storto | Lettura | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Modifiche alle impostazioni che aumenterebbero il tasso touchless, con il miglioramento atteso | Lettura | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Prova a vuoto di una proposta: non viene scritto nulla | Lettura | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Applica all'organizzazione una proposta di cui è stata vista l'anteprima | Scrittura | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Quanto è valsa, alla fine, una modifica applicata | Lettura | `change_id`\*, `window` |

L'intero ciclo, dall'individuazione di un problema alla verifica di una modifica applicata, è descritto in [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analisi e BI

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `get_executive_summary` | KPI di alto livello dell'organizzazione | Lettura | `period` |
| `get_success_rates` | Tassi touchless / straight-through | Lettura | `period` |
| `get_volume_trends` | Volume dei documenti nel tempo | Lettura | `period`, `step` |
| `get_top_document_types` | Tipi di documento più frequenti | Lettura | `period` |
| `get_pending_tasks_detail` | Dettaglio del lavoro in sospeso | Lettura | `max_age_hours` |

### Documenti elettronici (e-fatture)

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Formati di e-fattura supportati (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Lettura | – |
| `test_electronic_document` | Classifica ed estrae un e-document di esempio | Lettura | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Verifica l'estrazione degli e-document | Scrittura<br>Lettura | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Gestisce gli attributi di estrazione personalizzati | Lettura<br>Scrittura | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Dati anagrafici

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Legge i dati persistiti della fattura fornitore (BOD) per fattura, fornitore o documento | Lettura | esattamente uno tra `invoice_id`, `supplier_id`, `document_id` |

### Configurazione, amministrazione e stato di salute

| Strumento | Descrizione | Effetto | Parametri principali |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Legge e modifica le preferenze dell'organizzazione | Lettura<br>Lettura<br>Scrittura | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Ispeziona la configurazione di tipi di documento e campi | Lettura<br>Lettura | –<br>`doc_type`\*, `profile` |
| `list_users` | Elenca gli utenti dell'organizzazione | Lettura | – |
| `clear_org_cache` | Svuota la configurazione in cache | Scrittura | – |
| `check_api_health`<br>`check_celery_health` | Stato di salute dei servizi | Lettura<br>Lettura | –<br>– |
| `get_current_user`<br>`get_api_info` | Identità e metadati dell'API | Lettura<br>Lettura | –<br>– |

Le chiavi per l'estrazione dei documenti sono elencate in [Chiavi delle preferenze](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#chiavi-delle-preferenze).

## Prossimi passi

- [**Configurazione e setup**](setup-and-configuration.md): collega Claude Code, Gemini CLI o Codex (con login o chiave API)
- [**Esempi**](examples.md): cose reali che i clienti chiedono all'assistente di fare
- [**Documenti elettronici (eDocs)**](../edocs-mcp/README.md): approfondimento sugli strumenti eDoc: ispezionare/testare l'elaborazione delle e-fatture e gestire le regole personalizzate di estrazione/anteprima (stesso endpoint, stesso login)
- [**Workflow e Card (DocFlow)**](docflow-mcp/README.md): gestisci flusso di lavoro avanzati e card partner

{% hint style="info" %}
**Un unico MCP per tutto.** Gli strumenti eDoc e quelli **Workflow e Card (DocFlow)** vengono eseguiti sullo **stesso** endpoint `api.docbits.com/v3/mcp` con lo stesso login DocBits. Gli strumenti DocFlow vi compaiono con il prefisso `docflow_` (ad esempio `docflow_list_workflows`); la pagina DocFlow li documenta con il loro nome senza prefisso. Collegarsi direttamente all'host DocFlow è ancora possibile, ma non è più necessario.
{% endhint %}

[Configurare DocBits con Claude o Codex](configuration-with-claude-or-codex.md): connessione, prompt, anteprime, modifiche con versioni, verifiche e ripristino.

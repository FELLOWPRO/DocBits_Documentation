# DocFlow MCP

DocFlow espone un server **Model Context Protocol (MCP)** che consente agli assistenti AI di gestire workflow e schede partner in modo programmatico. Qualsiasi client compatibile con MCP — Claude Code, Claude Desktop, OpenAI Codex o integrazioni personalizzate — può connettersi e usare questi strumenti.

## Cosa puoi fare?

Con DocFlow MCP puoi:

- **Elencare, creare, aggiornare ed eliminare** workflow avanzati
- **Testare i workflow** con documenti reali o simulati
- **Creare schede personalizzate** usando il Partner Card SDK
- **Convalidare, testare, approvare e gestire** le sottomissioni di schede partner
- **Importare schede** direttamente da repository GitHub

## Panoramica degli strumenti

DocFlow MCP raggruppa i suoi strumenti nelle seguenti categorie. I workflow stessi vengono creati e modificati nel designer DocFlow; il server MCP li legge, li testa, li esegue e li elimina. La maggior parte degli strumenti per i workflow e per il Card SDK rispecchia endpoint REST esistenti: per questi fai riferimento alla documentazione delle API. Le categorie seguenti coprono la superficie specifica di MCP e i concetti dei workflow necessari per usarlo.

### Gestione dei workflow

| Strumento | Descrizione |
|------|-------------|
| `list_workflows` | Elenca tutti i workflow dell'organizzazione corrente |
| `get_workflow` | Ottieni i dettagli di un workflow specifico tramite ID |
| `delete_workflow` | Elimina un workflow tramite ID |
| `list_workflow_variables` / `set_workflow_variable` | Leggi e imposta le variabili del workflow |

### Test dei workflow

| Strumento | Descrizione |
|------|-------------|
| `test_advanced_workflow` | Testa l'esecuzione di un workflow avanzato con documento facoltativo |
| `run_workflow_with_assertions` | Prepara le variabili, esegui un workflow con l'esecutore reale e verifica il risultato |
| `list_test_scenarios` | Elenca tutti gli scenari di test dei workflow |
| `list_cards` | Elenca le schede/azioni workflow disponibili |
| `search_workflow_logs` / `get_workflow_log_detail` | Trova e ispeziona le esecuzioni dei workflow |

### Gestione Card SDK

| Strumento | Descrizione |
|------|-------------|
| `sdk_list_submissions` | Elenca tutte le sottomissioni di schede partner |
| `sdk_get_submission_status` | Ottieni lo stato di convalida di una sottomissione |
| `sdk_approve_card` | Approva una scheda partner convalidata (admin) |
| `sdk_reject_card` | Rifiuta una sottomissione di scheda partner (admin) |
| `sdk_delete_submission` | Disattiva o elimina una sottomissione (admin) |
| `sdk_list_cards_picker` | Elenca tutte le schede abilitate con i flag di ruolo |

### Sviluppo Card SDK

| Strumento | Descrizione |
|------|-------------|
| `sdk_create_card` | Crea una nuova scheda partner dal codice sorgente |
| `sdk_validate_card` | Esegui la pipeline di convalida senza salvare |
| `sdk_test_card` | Esegui una scheda in un ambiente sandbox |
| `sdk_import_github` | Importa un'app partner da GitHub |

## Per iniziare

1. [Configura il tuo client MCP](setup-and-configuration.md)
2. Scopri gli [Strumenti per i workflow](workflow-tools.md)
3. Esplora gli [Strumenti Card SDK](card-sdk-tools.md)
4. Segui gli [Esempi](examples.md) end-to-end

{% hint style="info" %}
DocFlow MCP utilizza il trasporto **Streamable HTTP**. L'endpoint del server è `/v3/mcp/` sull'host DocFlow (ad es. `https://docflow.docbits.com/v3/mcp/`). Vedi [Setup & Configuration](setup-and-configuration.md) per l'elenco completo degli URL.
{% endhint %}

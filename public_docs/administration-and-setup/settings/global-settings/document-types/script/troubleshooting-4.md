# Risoluzione dei problemi

Motivi comuni per cui uno script non fa ciò che ti aspetti e cosa controllare. L'editor mostra lo script; l'elenco degli script mostra il suo trigger, l'ordine di esecuzione, la versione e lo stato (vedi [Attivare e gestire gli script](script-activation-and-management.md)).

## Lo script non viene eseguito affatto

| Controllo | Spiegazione |
| --- | --- |
| Lo script è **Active**? | Uno script inattivo non viene eseguito durante l'elaborazione dei documenti. Controlla l'interruttore sulla scheda dello script. |
| È attiva la versione giusta? | Salvare una bozza non la attiva. In **Version History**, la versione contrassegnata **ACTIVE** è quella che viene eseguita. |
| È assegnato al tipo di documento giusto? | Uno script viene eseguito solo per i documenti del tipo di documento selezionato nello script. |
| Il trigger è corretto? | Uno script con `AFTER_FORMATTING` viene eseguito una volta per ogni elaborazione e non reagisce a modifiche successive di un utente; per questo il trigger è `ON_FIELD_CHANGE`. Vedi [Script di esempio](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Un altro script sovrascrive il risultato? | Gli script con lo stesso trigger vengono eseguiti in base all'ordine di esecuzione e uno script con un numero più alto può modificare di nuovo un valore. Gli script con trigger diversi vengono eseguiti nell'ordine delle fasi di elaborazione (ad esempio **After Extraction** prima di **Before Validation**), indipendentemente dai loro numeri; **All** viene eseguito per ultimo. Controlla i badge del trigger e dell'**Execution order** sulle schede. |

## Lo script viene eseguito, ma il risultato è errato o manca

| Sintomo | Causa probabile | Cosa fare |
| --- | --- | --- |
| Un campo resta vuoto o invariato | Il nome del campo nello script differisce dal nome del campo del tuo tipo di documento | Confronta il nome con l'elenco dei campi del tipo di documento. |
| `ValueError` durante il calcolo | Il valore è vuoto o non è un semplice numero, ad esempio `1.234,56` o una stringa vuota | Converti con `try` / `except ValueError` e usa un valore predefinito, come negli [esempi](scripting-in-docbits/sample-scripts/README.md). |
| Una tabella non viene trovata | Il nome della tabella in `tables_dict.get("...")` non è il nome della tua tabella | Controlla il nome della tabella del tipo di documento. Uno script che lavora su `INVOICE_TABLE` non trova nulla in un'altra tabella. |
| Una data o un importo appare diverso da come previsto | I valori vengono formattati con il formato di data e importo del documento | Usa `set_date_value()` e `set_amount_value()`, che applicano il formato, vedi [Funzioni di Campo](scripting-in-docbits/field-functions.md). |
| Una funzione di ricerca genera `Fulltext search license is missing` | La ricerca fulltext non è abilitata per l'organizzazione | Vedi [Funzioni di Ricerca Fulltext e Vettoriale](scripting-in-docbits/fulltext-search-functions.md) oppure chiedi al tuo referente DocBits. |

## Come trovare la causa

1. Riproduci il problema con un singolo documento di prova in un'organizzazione di test.
2. Rendi visibili i valori intermedi: usa `set_field_as_invalid()` o `set_field_as_valid()` con un messaggio che contiene il valore, ad esempio `f"net={net}"`. L'output di `print()` va nel log del server, non nell'editor. Rimuovi poi questi messaggi di prova.
3. Disattiva temporaneamente gli altri script del tipo di documento, oppure confronta il loro ordine di esecuzione, per trovare quale script modifica il valore.
4. Cambia una cosa alla volta in una bozza, testala e solo dopo rendi attiva la bozza.
5. Se usi l'[Assistente AI nell'editor di script](script-ai-assistant.md), fornisci il sintomo e un valore di esempio; verifica il suo suggerimento con questa pagina prima di attivarlo.

Se la causa resta poco chiara, contatta il supporto indicando nome dello script, versione, tipo di documento, trigger e un documento di esempio.

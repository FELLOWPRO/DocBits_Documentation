# Buone pratiche

Raccomandazioni per gli script eseguiti nell'elaborazione dei documenti di DocBits. Per i dettagli di funzionamento, vedi [Attivare e gestire gli script](script-activation-and-management.md) e [Script in DocBits](scripting-in-docbits/README.md).

## Mantieni ogni script piccolo e con un solo scopo

* Uno script per compito, ad esempio «calcola la data di scadenza» o «controlla il fornitore». Gli script piccoli sono più facili da testare, disattivare e spiegare.
* Più script su un tipo di documento vengono eseguiti uno dopo l'altro. Imposta l'**Execution order** quando uno script dipende dal risultato di un altro script con lo stesso trigger (prima i numeri più bassi). Gli script con trigger diversi vengono eseguiti nell'ordine delle fasi di elaborazione.
* Dai a ogni script un nome che dica cosa fa.

## Scegli il trigger con cura

* Usa `AFTER_FORMATTING` per controlli e calcoli su documenti appena elaborati; viene eseguito una volta per ogni elaborazione.
* Usa `ON_FIELD_CHANGE` solo per regole che devono reagire mentre una persona modifica un documento, come «obbligatorio se». Viene eseguito a ogni modifica di un campo, quindi mantieni questi script brevi.
* L'elenco dei trigger è in [Script di esempio](scripting-in-docbits/sample-scripts/README.md#triggers).

## Usa le funzioni fornite da DocBits

* Leggi e scrivi i valori con `get_field_value()` e `set_field_value()` e segnala il risultato del controllo con `set_field_as_invalid()` e `set_field_as_valid()`, così gli utenti vedono un messaggio chiaro sul campo.
* Proteggi i calcoli: un campo può essere vuoto e `float("abc")` genera un errore. Racchiudi le conversioni in `try` / `except ValueError` e usa valori predefiniti.
* Non fare affidamento su `print()`: il suo output va nel log del server e non è visibile nell'editor.

## Testa prima di attivare

* Testa ogni script nuovo o modificato in un'organizzazione di test con documenti rappresentativi, compresi documenti con campi vuoti e con valori insoliti.
* Una versione pubblicata è di sola lettura. Modificala creando una bozza dalla **Version History**, testa la bozza e poi rendila la versione attiva. Tieni a disposizione la versione precedente per poter tornare indietro.
* Gli script che modificano stati, creano attività o esportano documenti hanno effetti a valle. Testali con particolare attenzione.

## Mantieni gli script sicuri e tracciabili

* Non inserire password, token o altri segreti in uno script.
* Disattiva (**Inactive**) uno script non più necessario invece di lasciarlo attivo con uno scopo poco chiaro.
* Aggiungi brevi commenti che spiegano la ragione aziendale («Il fornitore X invia sempre l'importo netto senza spese di trasporto»), non solo ciò che fa il codice.

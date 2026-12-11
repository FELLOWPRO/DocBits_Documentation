# La schermata di errore per una fattura elettronica rifiutata

Cerca il codice nel rapporto e apri la riga indicata nel file XML. Risolvi prima gli errori di lettura, che possono impedire i controlli successivi. [Codici nel rapporto di convalida](validation-findings.md)

Una e-invoice rifiutata dal validatore porta il proprio stato di validazione e-invoice invece di un semplice **Error**. Il badge di stato nella dashboard aggiunge un tooltip che indica perché il documento si è fermato, così puoi distinguere una fattura rifiutata dagli altri errori mentre filtri l'elenco dei documenti. La schermata di errore e il report qui sotto sono identici in entrambi i casi.

## Esempio 1: il file XML è danneggiato

Un fornitore invia un file XML in cui un tag di chiusura non corrisponde al tag di apertura. Il file non può essere letto, quindi DocBits si ferma al primo controllo, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-it.png" alt="Schermata di errore per un file XML danneggiato. La riga errata è evidenziata nell'XML."><figcaption><p>Schermata di errore di un XML con un tag di chiusura volutamente errato.</p></figcaption></figure>

La schermata ha due lati:

* **A sinistra: il file XML.** DocBits mostra il file con i numeri di riga. La riga con il problema è evidenziata in rosso. Usa i pulsanti sopra il file per copiare l'XML o aprirlo in una nuova scheda.
* `XML-PARSE`. Controlla la riga e la colonna segnalate. Fai correggere gli eventuali tag XML errati.

Seleziona **View validation details** per aprire il [rapporto di convalida](validation-report.md) completo.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-it.png" alt="Il rapporto del file danneggiato: un errore al livello 1 Syntax, con il messaggio tecnico e la posizione"><figcaption><p>Rapporto del file danneggiato: un errore al livello 1 Sintassi, con il messaggio tecnico e la posizione.</p></figcaption></figure>

Il rapporto indica la posizione esatta (qui riga 5, colonna 4081) e riporta il messaggio tecnico del parser XML. Seleziona **Show in XML** per passare a quella riga. L'indicazione **How to fix** ti dice di chiedere al mittente un file corretto.

## Esempio 2: la fattura viola una regola aziendale

L'XML è corretto, ma manca un campo obbligatorio. Ad esempio, il venditore non può essere identificato perché la fattura non contiene né un identificativo del venditore, né un identificativo di registrazione, né una partita IVA (regola `BR-CO-26`). La soluzione è chiedere al fornitore una fattura che ne contenga almeno uno.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-it.png" alt="Schermata di errore per una violazione di regola aziendale: il livello L3 · Business Rules, il codice della regola e un passo successivo"><figcaption><p>Schermata di errore di una fattura di esempio: il livello L3 · Business Rules, il codice della regola e un passo successivo.</p></figcaption></figure>

La scheda indica il livello **L3 · Business Rules** e il codice `BR-CO-26`. Il rapporto elenca tutti gli esiti della fattura, vedi [Rapporto di convalida](validation-report.md).

## Quando DocBits non ha potuto controllare il documento

Non ogni errore è un rifiuto. Se il validatore non riesce a leggere il file, il messaggio inizia con _could not check this document_ e indica il controllo che lo ha fermato, per esempio `XML-PARSE` per un file XML danneggiato o `PDF-UNREADABLE` per un PDF che non si apre. DocBits mostra la stessa scheda di spiegazione di una fattura rifiutata, con il nome del controllo, il codice e il messaggio tecnico.

Si tratta di un guasto tecnico, non di un giudizio sulla fattura:

* DocBits non contrassegna il documento come rifiutato.
* Riavvia l’elaborazione se sospetti un problema temporaneo. Per un file danneggiato occorre una copia corretta.

## Il riquadro Next step e i pulsanti

Per una fattura elettronica non valida la pagina inizia con un riquadro **Next step** con l'azione che aiuta in questo caso. **Reject**, i download e la stampa sono descritti in [Passo successivo e rifiuto di un documento](validation-next-step-and-reject.md).

Sotto il riquadro ci sono questi pulsanti:

| Pulsante | Cosa fa |
| --- | --- |
| **Restart Processing** | Esegue di nuovo l'elaborazione del documento, ad esempio dopo aver modificato un'impostazione; il controllo usa le impostazioni attuali. Il riavvio di un file invariato fallisce allo stesso modo. |
| **View DocFlow** | Mostra il workflow del documento. |
| **Copy Details** | Copia i dettagli dell'errore, ad esempio per un messaggio al tuo amministratore. |
| **Create ticket** | Apre un ticket di supporto con i dettagli dell'errore. |

Seleziona **Show technical details** sulla scheda per le informazioni tecniche grezze.

## Cosa fare dopo

* Se hai modificato un’impostazione, riavvia l’elaborazione. Se il fornitore ha corretto la fattura, elabora il nuovo file come documento separato.
* Se il controllo è incompleto, consulta il codice prima di chiedere una correzione. Un avviso può segnalare la mancanza delle regole.

## Pagine correlate

* [Rapporto di convalida](validation-report.md): tutti i risultati, livello per livello.
* [Passo successivo e rifiuto di un documento](validation-next-step-and-reject.md)
* [Validazione per ogni tipo di documento](validation-per-document-type.md): attiva la validazione e imposta il blocco.

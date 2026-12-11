# Risoluzione dei problemi

La maggior parte dei problemi si risolve con **Rebuild Document** (elaborare di nuovo il documento) o con una domanda più precisa. Le tabelle elencano solo i casi osservati nei nostri test. Per sapere come raggiungere ogni funzione, vedi [Attività e dove trovarle](tasks-and-where-to-find-them.md).

## Documenti ed elaborazione

| Sintomo | Causa (in breve) | Azione |
| --- | --- | --- |
| Il documento mostra **May be stuck**; la cronologia dice «No progress for N minutes» | L'elaborazione non ha segnalato nulla per molto tempo. | Apri il documento, apri la sua pipeline di elaborazione, scegli **Stop parsing**, poi **Rebuild Document**. Se non fai nulla, dopo un po' il sistema imposta da solo il documento su Failed. |
| Il documento mostra **Failed** con «task stuck in processing…» | Un blocco è stato terminato automaticamente. | **Rebuild Document**. Se resta così, segnala il nome del documento all'assistenza. |
| Un PDF scansionato non ha testo dopo l'elaborazione, oppure mostra Failed e il messaggio cita il riconoscimento del testo | Il riconoscimento del testo non era raggiungibile, oppure l'immagine copre solo parte della pagina e la pagina viene trattata come pagina di testo. | **Rebuild Document** un po' più tardi. Se possibile, crea scansioni a pagina intera. Se persiste, contatta il tuo amministratore. |
| Un file danneggiato mostra **Failed** | Il file non può essere letto. Per i file Word danneggiati possono volerci fino a circa 3 minuti prima che compaia Failed. | Apri il file nel suo programma originale, salvalo di nuovo e caricalo di nuovo. |
| Il caricamento viene rifiutato | I file e-mail (.eml), i file XML, i file vuoti e un file già presente nella base di conoscenza non vengono accettati. L'importazione tramite indirizzo web è disattivata. | Converti il file in un formato supportato, per esempio PDF. Per un duplicato, il documento esistente resta invariato. |
| Il caricamento si interrompe con **Storage quota exceeded** | La quota di spazio della tua organizzazione è esaurita. | Elimina i documenti che non ti servono più; lo spazio viene liberato. Per più spazio contatta il tuo amministratore. Anche un documento scritto con **Online Edit** può finire in Failed più tardi quando la quota è raggiunta. |
| Una foto non può essere caricata, **Upload and parse** è grigio | Nelle prime build di test l'elaborazione delle immagini («Multimodal») doveva essere attiva e un modello scelto prima di poter caricare foto sullo schermo. Non lo abbiamo ricontrollato nella versione attuale. | Attiva l'elaborazione delle immagini e scegli un modello (amministratore). Se il pulsante resta grigio, contatta l'assistenza. |
| Dopo **Save and Close** nelle impostazioni della base di conoscenza i valori sono errati | Nei nostri test il salvataggio della dimensione delle sezioni non funzionava in modo affidabile; le impostazioni esistenti potevano essere reimpostate. Non lo abbiamo ricontrollato nella versione attuale. | Controlla i valori dopo il salvataggio e non modificarli senza necessità. Visualizzare e chiudere senza salvare è innocuo. |
| Un documento Excel è ricercabile ma non ha una descrizione breve | La descrizione automatica dei documenti tabellari a volte non riesce. Il contenuto viene comunque letto. | Nessuna azione necessaria, le domande funzionano. Inserisci una descrizione a mano se la desideri. |

## Domande e risposte

| Sintomo | Causa (in breve) | Azione |
| --- | --- | --- |
| La risposta è «non presente nei documenti» anche se conosci il documento | Il documento non è ancora Completed, è stato eliminato, oppure il numero nella tua domanda differisce. L'assistente non confonde numeri simili. | Controlla lo stato, copia il numero esattamente dal documento e fai di nuovo la domanda. |
| La risposta dice che **non può verificare** un numero o un nome stampato nel documento | Il documento è stato indicizzato in modo incompleto, oppure la domanda ha cercato in tutte le basi di conoscenza invece che in quella che contiene il documento. | Seleziona la base di conoscenza con **@**, poi scegli **Rebuild Document** e fai di nuovo la domanda. Vedi [Basi di conoscenza: cosa viene letto e come fare domande](knowledge-bases-and-search.md). |
| Una domanda di validità («… è ancora valido?») termina con «To be clarified» o «Not unambiguous» invece di Sì o No | Il documento indica una data di validità scaduta ma riporta esso stesso la nota «valid». La risposta resta quindi prudente. | Aggiungi: **«Rispondi con sì o no e indica la data di validità.»** Con questa formulazione l'assistente ha dato un No chiaro con la data nei casi verificati. |
| Una risposta non ha un riferimento alla fonte cliccabile | In rari casi isolati il valore era corretto ma il riferimento mancava. | Fai di nuovo la domanda o aggiungi «Indica la fonte.» Controlla sempre il valore nel documento. |
| Il numero di pagina di un documento lungo è sbagliato di uno | In un test la risposta indicava pagina 8; il passaggio era a pagina 7. | Apri sempre l'anteprima e conferma lì la pagina. |
| Una domanda su una foto resta senza risposta, oppure la galleria è vuota («No caption») | Le foto caricate da sole vengono lette tramite riconoscimento del testo: chiedi del **testo** nella foto, non di ciò che l'immagine mostra. La galleria mostra solo immagini incorporate nei documenti e le descrizioni sono attualmente vuote. | Chiedi valori scritti nella foto, per esempio numeri, classi o quantità. Per la galleria deve essere attiva l'elaborazione delle immagini della base di conoscenza. |
| Excel come fonte si apre, ma la riga non è evidenziata | L'anteprima non può saltare a una riga nelle tabelle. | Il file si apre; cerca lì il valore indicato. |
| Una risposta richiede più tempo | Nei nostri test le risposte hanno richiesto in media da 6 a 9 secondi, alcune fino a 25 secondi; le domande sulle contraddizioni hanno richiesto più tempo. | Attendi, non inviare di nuovo la domanda. |

## Modello settoriale e autorizzazioni

| Sintomo | Causa (in breve) | Azione |
| --- | --- | --- |
| La scheda **Organisation** con **Industry templates** manca nelle Impostazioni | Non sei un amministratore. Solo gli amministratori vedono la scheda. | Chiedi al tuo amministratore di attivare il modello. |
| Il modello è attivo, ma gli assistenti mancano in Chat | Hai effettuato l'accesso a un'altra organizzazione, oppure il modello è stato disattivato con **Switch off**. I modelli valgono per organizzazione; gli assistenti scompaiono quando vengono disattivati, i documenti restano. | Controlla l'organizzazione in alto a destra e verifica che la scheda in **Industry templates** mostri «On». |
| Caricamento, modifica, eliminazione e download non sono offerti | Il tuo ruolo è Viewer. | Chiedi al tuo amministratore di cambiare il tuo ruolo in Contributor. |

## Utilizzo

| Sintomo | Causa (in breve) | Azione |
| --- | --- | --- |
| Una cartella non può essere spostata; il messaggio compare in cinese | La cartella di destinazione si trova all'interno della cartella da spostare. Il messaggio non è ancora tradotto. | Scegli una cartella di destinazione al di fuori della cartella da spostare. Anche altri messaggi, per esempio quando si annulla l'elaborazione, in parte non sono ancora tradotti. |
| Compare un errore al salvataggio dei metadati | Sono possibili al massimo 20 campi per documento. | Rimuovi i campi che non ti servono. |
| «Chunk was modified by another user» compare quando modifichi una sezione | Una seconda persona ha modificato la stessa sezione. | Ricarica la pagina e ripeti la modifica. |
| Un diagramma Mermaid in un documento Markdown compare come una riga di testo | I diagrammi in Markdown non vengono disegnati. | Memorizza l'informazione anche come testo o tabella. |
| La copia di una base di conoscenza non si distingue dall'originale | La copia ha lo stesso nome. | Rinomina la copia. |

## Note precauzionali

Questi casi non si sono verificati nei nostri test:

* **Un documento resta a lungo su «In queue».** Con importazioni di grandi dimensioni i documenti attendono il proprio turno. Attendi alcuni minuti; se compare **May be stuck**, procedi come sopra.
* **I numeri delle tabelle PDF sembrano errati.** Controlla il valore nell'anteprima (vedi [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md#tabelle-pdf)).
* **La risposta è nella lingua sbagliata.** In tutti i test la risposta ha seguito la lingua della domanda, anche per documenti in un'altra lingua. Non è garantito. Se necessario, indica nella domanda in quale lingua vuoi la risposta.
* **La voce di menu Company Brain manca.** Il modulo deve essere attivato per la tua organizzazione. Contatta il tuo amministratore.

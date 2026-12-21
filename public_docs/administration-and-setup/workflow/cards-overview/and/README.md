# E

Utilizza una scheda **And** per decidere se un Workflow deve continuare dopo il suo trigger **When**. Aggiungi i controlli necessari prima dell'azione **Then**. Ogni scheda mostra i campi da compilare, come **Operator**, **Field Name** o **Value**; gli screenshot mostrano i modelli di scheda disponibili, non le regole completate.

Nel **Workflow Builder**, seleziona **Add Card** sotto **And...**. Scegli una categoria a sinistra o digita il nome di una scheda in **Search Card**. Seleziona l'anteprima di una scheda per aggiungerla al Workflow. Puoi scorrere l'elenco delle anteprime per vedere altre schede. Usa **×** per chiudere il selettore senza scegliere un'altra scheda. Dopo aver configurato le schede, salva il Workflow. Vedi [Workflow](../../) per i passaggi circostanti **When**, **And** e **Then**.

## Confronta con ordine di acquisto

Utilizza queste schede per confrontare i dati dell'ordine o della fattura con un ordine di acquisto, ad esempio prezzo unitario, data di consegna promessa, spese o quantità. Scegli i campi, l'operatore e l'eventuale tolleranza richiesta dalla scheda selezionata. Vedi [Confronta con ordine di acquisto](../../and/compare-with-purchase-order/README.md) per le singole schede.

<figure><img src="../../../../.gitbook/assets/prior-u035-it.png" alt="Condizioni di confronto con gli ordini di acquisto."><figcaption><p>Condizioni di confronto con gli ordini di acquisto.</p></figcaption></figure>

## Campo documento

Scegli questa categoria per controllare una casella di controllo o lo stato di un campo, confrontare un campo con un valore o confrontare due campi. Compila i segnaposto **Field Name** e **Operator** sulla scheda scelta. Alcuni confronti richiedono anche una tolleranza. Vedi [Campo documento](../../and/document-field/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u036-it.png" alt="Condizioni sui campi del documento."><figcaption><p>Condizioni sui campi del documento.</p></figcaption></figure>

## Data e ora

Utilizza **Date & Time** per confrontare una data o un'ora con un intervallo, oppure confronta **Today** con una data scelta. Seleziona **Operator** e i valori di data nella scheda. Vedi [Data e ora](../../and/date-and-time/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u037-it.png" alt="Condizioni di data e ora."><figcaption><p>Condizioni di data e ora.</p></figcaption></figure>

## Documento

Utilizza queste schede quando un Workflow deve dipendere dal **document type** o dalla **sub-organization**. Scegli il tipo o l'organizzazione indicati nella scheda. Vedi [Documento](../../and/document/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u038-it.png" alt="Condizioni sui documenti."><figcaption><p>Condizioni sui documenti.</p></figcaption></figure>

## Logica

Questa categoria include controlli che utilizzano una tabella decisionale, una risposta HTTPS, la disponibilità di un modulo, il prezzo di un articolo quotato, un valore casuale o due valori. Apri la scheda specifica e compila i segnaposto indicati; ad esempio, la scheda HTTPS richiede un URL, un metodo e un codice di stato accettato. Vedi [Logica](../../and/logic/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u039-it.png" alt="Condizioni logiche."><figcaption><p>Condizioni logiche.</p></figcaption></figure>

## Stato

Usa **Status** per verificare se un documento ha uno stato scelto o se il suo stato è in un insieme selezionato. Scegli **Operator** e **Status** nella scheda. Vedi [Stato](../../and/status/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u040-it.png" alt="Condizioni sullo stato."><figcaption><p>Condizioni sullo stato.</p></figcaption></figure>

## Tabella

Queste schede esaminano le righe della tabella del documento. Le opzioni visibili includono controlli della data, modelli di testo, durata di conservazione e confronti tra colonne. Seleziona il nome della tabella e il nome della colonna prima di scegliere un operatore o un modello. Vedi [Tabella](../../and/table/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u041-it.png" alt="Condizioni sulle tabelle di dati."><figcaption><p>Condizioni sulle tabelle di dati.</p></figcaption></figure>

## Confronta con il prezzo quotato

Utilizza queste schede per confrontare un articolo con i dati del prezzo quotato. Le scelte visibili riguardano ID articolo, tipo fornitore, ID articolo fornitore, prezzo unitario e unità di misura. **Operator** e i segnaposto dei dati dipendono dalla scheda selezionata.

<figure><img src="../../../../.gitbook/assets/prior-u042-it.png" alt="Condizioni sul prezzo quotato."><figcaption><p>Condizioni sul prezzo quotato.</p></figcaption></figure>

## Assegnatario

Usa **Assignee** quando la condizione dipende dall'utente o dal gruppo assegnato. Scegli se confrontare con un utente o un gruppo oppure con un insieme selezionato. Vedi [Assegnatario](../../and/assignee/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u043-it.png" alt="Condizioni sull'assegnazione."><figcaption><p>Condizioni sull'assegnazione.</p></figcaption></figure>

[Schede di confronto dettagliate dei prezzi quotati e comportamento Any/All](../quote-comparison-guide.md).

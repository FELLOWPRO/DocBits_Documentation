# Impostazioni Avanzate

Il primo articolo di un ordine occupa tre righe, il successivo una sola. Come fa DocBits a capire quali righe appartengono allo stesso articolo? Durante l’addestramento puoi indicare dove finisce l’intestazione, come raggruppare le righe e dove separare il testo tra due colonne.

Apri la schermata di estrazione delle tabelle e attiva **Modalità di allenamento**. Se non vedi ancora una tabella, avvia il rilevamento automatico. Fai clic sull’ingranaggio **Impostazioni** sopra la tabella rilevata. Espandi **Impostazioni avanzate** per vedere le opzioni di raggruppamento.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-it.png" alt="Modalità di allenamento attiva e ingranaggio delle impostazioni sopra la tabella" width="593"><figcaption></figcaption></figure>

## Conteggio Righe Intestazione

Conta le righe che contengono i nomi delle colonne e le unità di misura. Se nella prima riga compare «Prezzo» e subito sotto «in EUR», entrambe fanno parte dell’intestazione.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-it.png" alt="Nomi delle colonne nella prima riga dell’intestazione e valute nella seconda" width="700"><figcaption><p>Nomi delle colonne nella prima riga dell’intestazione e valute nella seconda</p></figcaption></figure>

In questo esempio, inserisci **2** nel campo **Conteggio delle righe dell'intestazione**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-it.png" alt="Numero di righe dell’intestazione impostato su 2" width="700"><figcaption></figcaption></figure>

### Perché è importante?

Se indichi una sola riga, DocBits potrebbe interpretare la seconda come un articolo. Confronta il primo articolo estratto con quello del documento originale.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Prima della correzione, la seconda riga dell’intestazione compare tra i dati."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Dopo la correzione, la tabella inizia con il primo articolo."><figcaption></figcaption></figure>

## Sposta Righe Extra nel Cestino

La descrizione di un articolo può continuare su più righe. Prima di scartarle, controlla se le righe successive contengono informazioni utili, ad esempio un codice articolo.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-it.png" alt="Articoli con descrizioni su più righe nel documento originale" width="700"><figcaption><p>Articoli con descrizioni su più righe nel documento originale</p></figcaption></figure>

Se ti serve solo la prima riga di ogni articolo, seleziona **Rifiuti** nel campo **Spostare le righe extra in**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-it.png" alt="Rifiuti selezionato come destinazione delle righe aggiuntive" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Tabella estratta con una riga per articolo"><figcaption></figcaption></figure>

## Numero Minimo di Righe Raggruppate

Se ogni articolo occupa due righe, sei righe corrispondono a tre articoli. Inserisci **2** in **Righe minime raggruppate**. Questo valore indica quante righe servono per formare un gruppo.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-it.png" alt="Minimo di due righe per gruppo" width="700"><figcaption></figcaption></figure>

Per scartare anche le righe aggiuntive, seleziona **Rifiuti**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-it.png" alt="Due righe di intestazione, almeno due righe per gruppo e Rifiuti come destinazione" width="700"><figcaption></figcaption></figure>

Apri il menu della colonna che identifica il gruppo, ad esempio *Posizione*. Scegli **File di gruppo** per raggruppare le righe. Verifica che ogni posizione compaia una volta sola.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Menu della colonna con il comando per raggruppare le righe"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Risultato del raggruppamento per posizione"><figcaption></figcaption></figure>

## Massimo di righe raggruppate

Se di solito ogni articolo occupa due o tre righe, inserisci **3** in **Massimo di righe raggruppate**. Un blocco di quattro righe rimane separato e puoi controllarlo a parte. Lascia il campo vuoto se non vuoi impostare un limite superiore.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-it.png" alt="Minimo di due righe e massimo di tre per gruppo" width="700"><figcaption></figcaption></figure>

## Colonne di gruppo distinte

Se lo stesso identificativo compare più volte, seleziona **Colonne di gruppo distinte**. DocBits mostra il valore solo la prima volta. Nei gruppi successivi con lo stesso identificativo, la cella corrispondente resta vuota. I valori nelle altre colonne rimangono invariati.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-it.png" alt="Opzione Colonne di gruppo distinte selezionata" width="700"><figcaption></figcaption></figure>

## Raggruppamento Inverso

Quando il numero di posizione si trova sotto la descrizione, le righe che lo precedono appartengono a quella posizione.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-it.png" alt="Descrizione sopra la riga con il numero di posizione e l’importo" width="700"><figcaption><p>Descrizione sopra la riga con il numero di posizione e l’importo</p></figcaption></figure>

Seleziona **Raggruppamento inverso** e raggruppa le righe in base alla colonna che contiene l’identificativo. Controlla in particolare il primo e l’ultimo articolo.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-it.png" alt="Raggruppamento inverso attivo e Rifiuti come destinazione delle righe aggiuntive" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Descrizioni associate alle posizioni indicate sotto ciascuna di esse"><figcaption></figcaption></figure>

## Testo diviso

Se la descrizione e la quantità finiscono nella stessa cella, verifica prima la posizione della linea che separa le colonne. Seleziona **Testo diviso**. Alla successiva estrazione DocBits separa il testo lungo quella linea.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-it.png" alt="Testo diviso selezionato in fondo alle impostazioni avanzate" width="700"><figcaption></figcaption></figure>

Quando selezioni la casella, appare una richiesta di conferma. Fai clic su **Procedere** per estrarre di nuovo la tabella oppure su **Annulla** per tornare alle impostazioni. Dopo l’estrazione verifica i valori su entrambi i lati della linea.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-it.png" alt="Richiesta di conferma della nuova estrazione con i pulsanti Annulla e Procedere" width="324"><figcaption></figcaption></figure>

## Riassunto

Prima di salvare le regole, confronta il numero di articoli, la prima e l’ultima riga, le quantità e gli importi con il documento originale. Verifica anche un articolo con una descrizione su più righe. Le regole salvate possono essere applicate ad altri documenti dello stesso tipo con la stessa impaginazione.

**Guide correlate** · [Addestramento dei campi di riga e delle tabelle](README.md) · [Addestramento dei documenti](../README.md)

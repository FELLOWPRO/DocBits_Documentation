# Aggiungere una nuova colonna

Aggiungi una colonna quando per ogni voce di riga deve essere acquisito un valore che le colonne predefinite non coprono: come un centro di costo, un numero di progetto o un codice articolo interno.

## Prima di iniziare

* Decidi a quale **tabella** appartiene la colonna. La maggior parte dei tipi di documento ha una sola tabella (ad esempio `INVOICE_TABLE`). Se l'elenco è vuoto, fai prima clic su **Crea nuova tabella**; la finestra di dialogo chiede solo il nome della tabella.
* Decidi il **tipo**: **Amount** per gli importi, **Number** per le quantità, **Date**, **BOOLEAN** per sì/no, **STRING** per tutto il resto. Il menu mostra esattamente queste etichette. Il tipo non può essere modificato dopo il salvataggio.
* Verifica se esiste già una **colonna predefinita** con lo stesso significato ma nascosta. Le colonne nascoste compaiono nell'elenco con il flag *Hidden* attivo: rendile quindi di nuovo visibili invece di creare un duplicato.

## Passaggi

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento**, poi fai clic sul link **Tabelle** nel piè di pagina della scheda del tipo di documento. La pagina si intitola *Table columns* ed è disponibile solo agli amministratori.
2. Fai clic su **Aggiungere una nuova colonna alla tabella**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-it.png" alt="Finestra Aggiungere una nuova colonna alla tabella con Titolo, La colonna è necessaria?, Selezionare il tipo di colonna, Selezionare la tabella e i pulsanti Annulla e Procedere"><figcaption><p>Aggiungere una nuova colonna alla tabella</p></figcaption></figure>

3. Compila la finestra di dialogo:

| Campo | Cosa inserire |
|---|---|
| **Titolo** | L'etichetta che l'utente vede nella schermata di validazione, ad esempio `Cost Centre`. Usa solo lettere e numeri (il suggerimento della finestra dice *Only use Words and numbers*). Gli spazi diventano trattini bassi; dieresi e trattini vengono rifiutati. DocBits ne ricava il *Nome colonna* tecnico in maiuscolo (`COST_CENTRE`). |
| **La colonna è obbligatoria?** | Spunta la casella quando il documento non deve essere approvato finché la colonna è vuota in una qualsiasi riga. |
| **Seleziona tipo di colonna** | Vedi l'elenco dei tipi qui sopra. |
| **Seleziona tabella** | La tabella che riceve la colonna. Preselezionata quando il tipo di documento ha una o due tabelle. |

4. Fai clic su **Procedere**. Una finestra di conferma ricorda che la nuova colonna vale per **tutte le fatture future di ogni fornitore**, non solo per il documento aperto.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-it.png" alt="Finestra di conferma «Creare una nuova colonna nella tabella?» con i pulsanti Annulla e Crea colonna"><figcaption><p>Conferma prima che la colonna venga creata per tutti i fornitori.</p></figcaption></figure>

5. Dopo la creazione, verificare le impostazioni nell'elenco. Sola lettura e Nascosta sono inizialmente disattivate. Use AI parte da Predefinito; una colonna personalizzata normalmente non viene richiesta così. Scegliere Sì se l'estrazione strutturata deve richiederla.

## Dopo l'aggiunta

* La colonna è **vuota sui documenti esistenti**. Viene compilata sui documenti caricati o riavviati dopo la modifica.
* Per i fornitori con **regole addestrate**, apri uno dei loro documenti nell'addestramento della tabella e mappa la nuova colonna, altrimenti la colonna resta vuota per quel fornitore. Vedi [Definizione Tabelle e Colonne](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Per l'estrazione strutturata AI, impostare Use AI della colonna personalizzata su Sì e verificare l'anteprima. Creare la colonna non basta a richiederla. Controllare mappature e istruzioni del fornitore, rielaborare un documento di prova e verificare il risultato.
* Aggiungi la colonna alla **mappatura di esportazione** se l'ERP deve riceverla, vedi [Esportazione](../../../document-processing/export/README.md).

## Messaggi

| Messaggio | Significato |
|---|---|
| *Column name already exists* | Nella tabella esiste già una colonna con questo nome tecnico, eventualmente una colonna predefinita nascosta. Scegli un titolo diverso oppure disattiva *Hidden* sulla colonna esistente. |
| *Another column with this name already exists.* | Il server ha trovato una colonna con questo nome durante il salvataggio. Scegli un titolo diverso. |
| *Column name already exists – Please activate it in Table Column settings* | Un messaggio generico mostrato quando la creazione della colonna fallisce. Se il nome non è occupato, controlla il titolo e il tipo e riprova; se continua a fallire, contatta il supporto. |
| *No table exists. Please create table before creating columns.* | Il tipo di documento non ha ancora una tabella: fai prima clic su **Crea nuova tabella**. |

Per sapere come l'AI usa le colonne, vedi [Structured Output per le tabelle](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).

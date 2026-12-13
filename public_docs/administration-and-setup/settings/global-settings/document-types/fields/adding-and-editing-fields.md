# Aggiungere e modificare i campi

Aggiungi un campo quando un tipo di documento richiede un valore che DocBits non estrae per impostazione predefinita, ad esempio un riferimento specifico del cliente o un costo aggiuntivo. Un nuovo campo compare nell’elenco dei campi del tipo di documento, dove ne imposti le proprietà. Il campo viene creato non appena salvi la finestra di dialogo.

## Aggiungere un campo

1. Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e seleziona **Campi** sulla scheda del tipo di documento.
2. Nel gruppo a cui appartiene il campo (ad esempio *Dettagli della fattura*), fai clic su **Creare un campo**. Si apre la finestra **Dettagli del campo del documento**.
3. Compila la finestra di dialogo:

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207-it.png" alt="Finestra Dettagli del campo del documento con Nome, Titolo e Selezionare il tipo di campo" width="375"><figcaption><p>La finestra Dettagli del campo del documento.</p></figcaption></figure>

| Voce | Significato |
| --- | --- |
| **Nome** | Nome tecnico del campo. Deve iniziare con una lettera e può contenere solo lettere, cifre e trattini bassi (nessuno spazio né altro carattere speciale), al massimo 64 caratteri, e deve essere univoco. **Non può essere modificato dopo la creazione del campo.** |
| **Titolo** | Il nome che gli utenti vedono nell’interfaccia. |
| **Selezionare il tipo di campo** | Il tipo di dati, ad esempio String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown o Group dropdown. **Non può essere modificato dopo la creazione del campo.** |
| **Select List of Values** | Obbligatorio per il tipo **Dropdown**: l’elenco che fornisce le scelte. |
| **Barcode** e **Barcode Pattern** | Per il tipo **Barcode**: il tipo di codice a barre e il modello da leggere. Il modello è obbligatorio. |
| **Abilitazione dell’elemento di carica** | Facoltativo. Associa il campo a un elemento di costo, in modo che l’importo venga trasmesso come costo aggiuntivo. Se la casella è selezionata, **Selezionare la mappatura dei costi** è obbligatorio. Vedi [Creare campi con costi aggiuntivi](new-fields-with-charges.md). |

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-it.png" alt="Finestra Dettagli del campo del documento con l’elenco Selezionare il tipo di campo aperto: Importo, String, Data, Numero, Boolean, Valuta, Dropdown, LOV, Barcode, Discesa per l’utente e Gruppo a discesa"><figcaption><p>L’elenco dei tipi di campo.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-it.png" alt="Finestra Dettagli del campo del documento con il tipo Barcode e i campi aggiuntivi Codice a barre e Modello di codice a barre"><figcaption><p>Il tipo <strong>Barcode</strong> aggiunge <strong>Codice a barre</strong> e <strong>Modello di codice a barre</strong>.</p></figcaption></figure>

I tipi **User dropdown** e **Group dropdown** vengono memorizzati come campi di testo che offrono agli utenti la selezione di utenti o gruppi di utenti.

4. Fai clic su **Salva**. Il campo viene creato subito e compare nel suo gruppo; per la creazione non serve **Salva le impostazioni**. **Indietro** chiude la finestra senza creare il campo. Se il campo non può essere creato, la finestra segnala che il nome del campo esiste già; controlla le regole sui nomi indicate sopra.

## Impostare le proprietà di un campo

Le proprietà di un campo, come **Obbligatorio**, **Solo lettura**, **Nascosto**, **Convalida forzata**, **Utilizzare l’IA** e le soglie **OCR** e **Punteggio di corrispondenza**, non fanno parte della finestra di dialogo. Le imposti nella riga del campo nell’elenco dei campi. Vedi [Configurazione delle proprietà dei campi](configuring-field-properties-1.md) e [Impostazioni di convalida e punteggio di corrispondenza](setting-validation-and-match-score.md).

## Modificare un campo

Per un campo esistente non esiste una finestra di modifica. Il nome che gli utenti vedono è un campo di input nella cella **Campi** della riga: modificalo lì e fai clic su **Salva le impostazioni**. Il nome tecnico e il tipo di dati non possono essere modificati. Se un campo ha il nome o il tipo sbagliato, crea un nuovo campo e smetti di usare quello vecchio; i campi creati da te possono essere eliminati con l’icona del cestino nella riga dopo aver confermato la richiesta di conferma (i campi predefiniti sono bloccati). Prima di eliminare un campo controlla i layout e le regole che lo utilizzano.

## Gruppi

**Creare un nuovo gruppo** nell’intestazione della pagina richiede un **Nome** (senza spazi) e un **Titolo** e crea subito il gruppo. Un gruppo creato da te può essere eliminato con l’icona del cestino nella sua intestazione; i gruppi predefiniti no. Per spostare campi tra gruppi, selezionali nella prima colonna e scegli **Riassegnare il gruppo di campo**.

Maggiori informazioni sull’elenco dei campi e sulla ricerca sono in [Campi](README.md).

**Dove aggiungo un campo?** · [Campi e regole](../../../../../practice/50-cases.md#set-3) · [Consulente junior · configurare le note di credito](../../../../../practice/50-cases.md#chat-2)

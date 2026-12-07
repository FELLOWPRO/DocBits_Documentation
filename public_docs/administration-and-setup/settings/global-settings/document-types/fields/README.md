# Campi

La pagina **Impostazioni del campo** di un tipo di documento elenca tutti i campi che DocBits estrae o memorizza per quel tipo. Qui decidi quali campi sono necessari per la validazione e quanta affidabilità di riconoscimento serve per ciascuno. Apri la pagina dalla scheda del tipo di documento: **Impostazioni → Elaborazione dei documenti → Tipi di Documento**, quindi **Campi** sulla scheda.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-it.png" alt="Pagina Impostazioni del campo del tipo di documento Fattura con i cursori di riconoscimento in alto e il gruppo di campi dei dettagli della fattura sotto. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata."><figcaption><p>La pagina <strong>Impostazioni del campo</strong> del tipo di documento Fattura. Gli interruttori e le soglie di una riga valgono solo per quel campo.</p></figcaption></figure>

## Panoramica

Ogni campo può essere regolato per ottimizzare l’accuratezza e l’efficienza dell’acquisizione e della validazione dei dati. Una modifica in questa pagina vale solo per il tipo di documento; gli altri tipi di documento mantengono le proprie impostazioni dei campi. Per sapere quando e perché modificare le impostazioni dei campi vedi [Scopo e Utilizzo](purpose-and-use.md).

## Che cosa controlla la pagina

* **Impostazioni di riconoscimento**: i cursori **OCR** e **PUNTEGGIO DI CORRISPONDENZA** in alto scrivono il proprio valore nelle celle **OCR** e **PUNTEGGIO DI CORRISPONDENZA** di **tutte** le righe dei campi del tipo di documento in una sola volta (i cursori mostrano il valore più alto presente nelle righe). Puoi poi modificare il valore dei singoli campi nella loro riga.
* **Ripristinare le impostazioni predefinite** (pulsante rosso): reimposta **tutte** le impostazioni dei campi di questo tipo di documento, non solo i cursori: Obbligatorio, Solo lettura, Nascosto, Convalida forzata, le soglie, i nomi visualizzati modificati, Utilizzare l’IA e Counts as correction. I campi e i gruppi creati da te vengono mantenuti. Ha effetto immediato, senza conferma e senza **Salva le impostazioni**: usalo solo se vuoi davvero scartare tutte le modifiche del tipo di documento.
* **Gruppi di campi**: i campi sono raggruppati per area del documento, ad esempio *Dettagli della fattura*, *Dettagli di pagamento* e *Ordine di acquisto*. **Creare un campo** nell’intestazione di un gruppo aggiunge un campo a quel gruppo. **Creare un nuovo gruppo** richiede un **Nome** (senza spazi) e un **Titolo** e crea subito il gruppo. Un gruppo creato da te può essere eliminato con l’icona del cestino nella sua intestazione; i gruppi predefiniti sono bloccati.
* **Ricerca per nome**: filtra l’elenco mentre digiti; cerca nel nome visualizzato, nel nome tecnico e nel titolo del gruppo.
* **Salva le impostazioni**: scrive le modifiche apportate nelle righe dei campi (interruttori, soglie, nomi visualizzati). La creazione di un campo o di un gruppo viene salvata subito e non richiede questo pulsante; anche **Ripristinare le impostazioni predefinite** viene applicato subito.
* **Impostazioni dei dati master**: apre i dati master di ricerca del tipo di documento.

## Le colonne di una riga di campo

* **Campi**: un campo di input con il nome che gli utenti vedono (il nome visualizzato), con il nome tecnico del campo in caratteri piccoli. Puoi modificare il nome visualizzato direttamente nella riga e salvarlo con **Salva le impostazioni**. Il nome tecnico e il tipo di dati non possono essere modificati.
* **OBBLIGATORIO**: il documento non può terminare la validazione finché il campo è vuoto.
* **Solo lettura**: il valore viene mostrato ma non può essere modificato durante la validazione.
* **Nascosto**: il campo non viene visualizzato nell’interfaccia. Attivandolo si disattivano anche **Obbligatorio** e **CONVALIDA FORZATA** per la riga e le due caselle vengono bloccate.
* **CONVALIDA FORZATA**: il valore deve superare le regole di validazione del campo prima che il documento possa essere validato.
* **COUNTS AS CORRECTION**: se disattivato, la modifica del valore di questo campo non viene conteggiata come correzione manuale nel tasso touchless. Lascialo attivo per i campi normali.
* **Utilizzare l’IA**: indica se l’estrazione con IA compila il campo. **Predefinito** mantiene il comportamento integrato del campo, **Sì** e **No** impongono il comportamento per questo campo. La parte finale di ogni opzione (**richiesto** / **non richiesto**) indica che cosa fa attualmente l’estrazione con il campo.
* **OCR** e **PUNTEGGIO DI CORRISPONDENZA**: soglie per questo singolo campo. Le righe hanno sempre un valore (50, se non modificato); non esiste il comportamento «vuoto significa usare il cursore».
* Le icone alla fine della riga: l’icona del cestino elimina un campo creato da te (i campi predefiniti sono bloccati; confermi la richiesta di conferma), un’altra icona apre **Aggiorna la chiave di traduzione** per l’etichetta del campo e l’icona info mostra un suggerimento.

La casella nell’intestazione delle colonne **OBBLIGATORIO**, **Solo lettura**, **Nascosto** e **CONVALIDA FORZATA** attiva o disattiva quella colonna per tutti i campi del tipo di documento in una sola volta. Se alcune impostazioni non possono essere applicate, un messaggio ti chiede di controllare le righe.

## Modificare un campo

Per un campo esistente non esiste una finestra di modifica. Modifica il nome visualizzato nella cella **Campi** della riga, cambia gli interruttori e le soglie nella stessa riga e fai clic su **Salva le impostazioni**. Il nome e il tipo di dati di un campo esistente non possono essere modificati; per ottenere un altro nome o un altro tipo, crea un nuovo campo.

Per spostare campi in un altro gruppo, selezionali nella prima colonna, scegli **Riassegnare il gruppo di campo** dal menu nell’intestazione della tabella e poi il gruppo di destinazione.

## Tipi di documento con sottotipi

Aperta per un sottotipo, la pagina mostra una seconda scheda che porta il nome del tipo di documento principale e termina con **Fields (ReadOnly)**; elenca, a titolo di riferimento, i campi ereditati dal tipo di documento principale, che si modificano nel tipo di documento principale.

{% hint style="info" %}
L’aggiunta di un campo, compreso un campo che porta un costo aggiuntivo, è descritta passo per passo in [Creare campi con costi aggiuntivi](new-fields-with-charges.md). La finestra di dialogo è trattata in [Aggiungere e modificare i campi](adding-and-editing-fields.md).
{% endhint %}

## Raccomandazioni

* Contrassegna come **Obbligatorio** solo i campi che servono davvero a valle, ad esempio per l’esportazione. Ogni campo obbligatorio blocca la validazione finché è vuoto.
* Usa **Convalida forzata** solo per valori critici, come gli importi. Ogni campo forzato aggiunge un controllo manuale per ogni documento.
* Mantieni i valori di OCR e PUNTEGGIO DI CORRISPONDENZA a 50 finché non noti uno schema di avvisi superflui o mancati; poi modifica le soglie solo nelle righe dei campi interessati. Spostare un cursore sovrascrive il valore di ogni riga di campo.
* Prova ogni modifica con alcuni documenti reali del tipo di documento prima di farvi affidamento. In un ambiente cliente, esegui prima la modifica in un’organizzazione di test.
* Se qualcosa non si comporta come previsto, vedi [Risoluzione dei problemi](troubleshooting-2.md).

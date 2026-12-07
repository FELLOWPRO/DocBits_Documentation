# Creare campi con costi aggiuntivi

Alcuni importi di un documento non sono normali righe: trasporto, supplemento carburante, una commissione aggiuntiva. DocBits può acquisirli in un **campo dedicato** e associare quel campo a un **elemento di costo**, in modo che l’importo arrivi al tuo ERP come costo aggiuntivo corretto anziché come riga generica.

Questa pagina mostra come aggiungere un campo di questo tipo a un tipo di documento. I campi in generale sono descritti in [Campi](README.md) e [Aggiungere e modificare i campi](adding-and-editing-fields.md).

## Passo 1: aprire le impostazioni dei campi del tipo di documento

1. Vai a **Impostazioni → Elaborazione dei documenti → Tipi di Documento**.
2. Sulla scheda del tipo di documento fai clic su **Campi**.

Si apre la pagina **Impostazioni del campo** di quel tipo di documento. In alto ci sono i cursori **OCR** e **PUNTEGGIO DI CORRISPONDENZA** e **Ripristinare le impostazioni predefinite**; sotto ci sono i campi, raggruppati per area del documento: *Dettagli della fattura*, *Dettagli di pagamento*, *Ordine di acquisto* e così via. Ogni gruppo ha un proprio pulsante **Creare un campo**.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-it.png" alt="La pagina Impostazioni del campo di un tipo di documento. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata."><figcaption><p>I gruppi di campi di un tipo di documento, ciascuno con il proprio pulsante Creare un campo</p></figcaption></figure>

Ogni riga è un campo. Accanto al nome del campo trovi gli interruttori **OBBLIGATORIO**, **Solo lettura**, **Nascosto** e **CONVALIDA FORZATA**, la scelta **Utilizzare l’IA** e le soglie **OCR** e **PUNTEGGIO DI CORRISPONDENZA**.

## Passo 2: creare il campo e abilitare il costo aggiuntivo

1. Fai clic su **Creare un campo** nel gruppo a cui appartiene il nuovo campo, ad esempio *Dettagli della fattura*.
2. Nella finestra **Dettagli del campo del documento** inserisci il **Nome**, cioè il nome tecnico del campo. Deve iniziare con una lettera, può contenere solo lettere, cifre e trattini bassi (massimo 64 caratteri), deve essere univoco e non può essere modificato in seguito.
3. Inserisci il **Titolo**, cioè il nome che gli utenti vedono nell’interfaccia.
4. Scegli il tipo di dati in **Selezionare il tipo di campo**. Anche questo non può essere modificato dopo la creazione del campo.
5. Seleziona **Abilitazione dell’elemento di carica**. Compare il menu a discesa **Selezionare la mappatura dei costi**.
6. Scegli il tipo di costo a cui appartiene l’importo. La mappatura dei costi è obbligatoria quando l’elemento di carica è selezionato.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_2-it.png" alt="Bozza di campo con l’opzione dei costi aggiuntivi attiva."><figcaption><p>Selezionando l’elemento di carica si apre il menu a discesa della mappatura dei costi</p></figcaption></figure>

{% hint style="info" %}
L’elenco degli elementi di costo non fa parte delle impostazioni dei campi: proviene dai tuoi dati master e viene compilato solo se per la tua organizzazione è attivata l’estrazione di tabelle per gli elementi di costo. I costi che vuoi associare devono essere configurati prima di creare il campo: vedi [Estrazione della tabella per l’elemento di costo](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Passo 3: salvare

1. Fai clic su **Salva** nella finestra di dialogo. Il campo viene creato subito e compare nel suo gruppo; **Indietro** chiude la finestra senza crearlo.
2. **Salva le impostazioni** serve solo per le modifiche successive nelle righe dei campi.

Da questo momento il campo viene estratto insieme al documento e porta con sé il tipo di costo.

## Effetto e limiti

* L’importo del campo viene trasmesso con il tipo di costo selezionato anziché come riga generica. Gli elementi di costo provengono dai tuoi dati master; se il menu a discesa è vuoto, configurali prima (vedi il suggerimento sopra).
* Nome e tipo di dati non possono essere modificati in seguito. Scegli con attenzione la mappatura dei costi quando crei il campo.

La modifica di campi e gruppi, la ricerca, **OCR** e **PUNTEGGIO DI CORRISPONDENZA** per campo e **Impostazioni dei dati master** sono descritti in [Campi](README.md) e [Aggiungere e modificare i campi](adding-and-editing-fields.md).

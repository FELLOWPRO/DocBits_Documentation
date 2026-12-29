# Impostazioni Generali del Fornitore

<figure><img src="../../../.gitbook/assets/prior-t012-it.png" alt="Pagina Impostazioni generali del fornitore con tutte e sei le sezioni."><figcaption><p>Pagina Impostazioni generali del fornitore. Dall'alto in basso: Generale (campi aggiuntivi dell'invito, Stato, Raggruppamento ID fornitore), Carica Logo, Politica e Informativa sulla Privacy e Documenti di riferimento per la registrazione del fornitore.</p></figcaption></figure>

### Panoramica

La pagina **Supplier General Settings** configura l'aspetto e il comportamento del portale fornitori per i tuoi fornitori. Aprila da **Settings → Supplier Settings → Supplier General Settings**. È disponibile per gli amministratori. Contiene sei sezioni:

* **General** — tre moduli che definiscono il flusso di onboarding dei fornitori:
  * **Supplier Portal Additional Invitation Fields**: aggiungono campi extra al modulo di registrazione del fornitore.
  * **Status**: definisce gli stati del flusso che un fornitore può attraversare e chi può approvare ciascuno di essi.
  * **Vendor ID Grouping**: raggruppa più ID fornitore in modo che siano trattati come un unico fornitore.
* **Upload Logo** — il logo aziendale mostrato nel portale fornitori e nelle email di invito.
* **Policy and Privacy Statement** — la politica e l'informativa sulla privacy del tuo portale fornitori, mostrata come PDF.
* **Supplier Registration Reference Documents** — documenti di riferimento che i fornitori possono consultare durante la registrazione.

Le sezioni hanno senso solo quando il modulo **Supplier Portal** è attivato; per come attivarlo vedi [Portale fornitori](../../setup/supplier-portal/README.md).

### Campi aggiuntivi dell'invito al portale fornitori

Per impostazione predefinita, i fornitori si registrano con i campi standard del layout fornitori. Questa sezione consente di richiedere durante la registrazione anche altri campi dei dati anagrafici fornitore (per esempio **VAT ID**, **Website**, **IBAN** o **Contact Person**).

1. Attiva l'interruttore **Supplier Portal Additional Invitation Fields**.
2. Nell'elenco a discesa **Fields** che compare, seleziona uno o più campi. L'elenco contiene i campi definiti per il tipo di anagrafica fornitore; se è vuoto, i campi dell'anagrafica fornitore non sono ancora stati configurati nella tua organizzazione.
3. La selezione viene salvata automaticamente. I fornitori invitati vedono ora i campi selezionati nel modulo di registrazione.

### Stato

La sezione **Status** definisce il flusso che una registrazione fornitore attraversa. Il pannello a sinistra elenca tutti gli stati in ordine; il pannello a destra configura lo stato selezionato. Per le differenze tra gli stati di attivazione, invito, registrazione e approvazione vedi [Portale fornitori — Capire accesso e stato](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Reorder statuses**: trascina uno stato con la maniglia a sinistra. Il nuovo ordine viene salvato automaticamente.
* **Select a status**: fai clic su uno stato nell'elenco per caricarlo nel pannello **Configure Status**. Gli stati predefiniti sono bloccati: il nome e le impostazioni di approvazione non possono essere modificati e gli stati non possono essere eliminati.
* **Status Name**: digita un nome per creare un nuovo stato personalizzato (quando nessuno stato è selezionato) oppure per rinominare lo stato personalizzato selezionato.
* **Approval Status**: attiva **Mark this as a status that requires approval** se un fornitore può lasciare questo stato solo dopo un'approvazione esplicita. Lo stato mostra allora nell'elenco il badge *Approvazione*.
* **Who Can Approve**: quando uno stato richiede approvazione, scegli quali ruoli possono approvarlo: **Admin User**, il **Referrer** (l'utente che ha invitato il fornitore), l'**Assignee** e un numero qualsiasi di **User Groups**.
* **Save Changes** memorizza lo stato selezionato; **Reset** svuota il modulo.
* **Delete a custom status**: fai clic sull'icona del cestino accanto allo stato e conferma. Gli stati predefiniti non possono essere eliminati.

### Raggruppamento ID fornitore

Usa **Vendor ID Grouping** quando lo stesso fornitore compare nel tuo sistema con più ID fornitore (per esempio dopo una fusione o tra stabilimenti diversi). Tutti gli ID di un gruppo sono trattati come un unico fornitore nel portale fornitori.

1. Nel campo di input inserisci gli ID fornitore separati da virgole (per esempio `1001, 1002`).
2. Fai clic su **Create new group**. Ogni gruppo richiede almeno due ID; in caso contrario viene mostrato un avviso e non viene creato alcun gruppo.
3. Ogni gruppo compare come una riga di chip con gli ID, etichettata **GROUP 1**, **GROUP 2** e così via. Le modifiche vengono salvate automaticamente.
4. **Edit a group**: fai clic sulla riga, adatta l'elenco separato da virgole, quindi fai clic su **Save** (oppure su **Cancel** per scartare).
5. **Delete a group**: fai clic sull'icona del cestino alla fine della riga.

### Carica Logo

Il logo identifica la tua azienda nel portale fornitori e nelle email di invito, così che i fornitori riconoscano il portale come tuo.

1. Nella sezione **Upload Logo** seleziona il campo file e scegli un file immagine dal tuo computer.
2. Accanto al campo viene mostrata un'anteprima dell'immagine.
3. Seleziona **Save** per applicare il logo. Se selezioni **Save** senza aver scelto un'immagine, DocBits chiede prima di caricare un'immagine.

Usa un'immagine con sfondo trasparente o bianco, leggibile anche in formato ridotto, e controlla il risultato nel portale fornitori dopo il salvataggio. La pagina non indica una dimensione dell'immagine o del file richiesta; se un logo viene rifiutato o appare in modo errato, prova con un file più piccolo in un formato comune come PNG o JPEG.

### Politica e Informativa sulla Privacy

Questa sezione mostra la politica e l'informativa sulla privacy del tuo portale fornitori, in modo che i fornitori possano vedere come vengono trattati i loro dati. Il documento viene visualizzato come anteprima PDF. Se non è ancora stata caricata alcuna informativa, la sezione lo indica.

1. Nella sezione **Policy and Privacy Statement** carica il documento.
2. Controlla l'anteprima visualizzata.

Fai verificare il documento dal tuo ufficio legale prima di caricarlo e mantienilo aggiornato quando cambiano le tue politiche.

### Documenti di riferimento per la registrazione del fornitore

Questa sezione contiene i documenti che assistono i fornitori durante la registrazione, per esempio un modulo di registrazione IVA o un modello di licenza commerciale. I documenti caricati sono elencati in una tabella con le colonne **Name** e **File Type**.

* **Upload**: fai clic su **Upload**, quindi scegli il file. Compare nella tabella al termine del caricamento.
* **Preview**: fai clic sull'icona a forma di occhio accanto al nome del documento per aprirlo in una finestra di anteprima.
* **Copy link**: usa l'azione di copia nella colonna **Actions** per copiare negli appunti un link al documento, per esempio per inserirlo nelle tue istruzioni.
* **Delete**: usa l'azione di eliminazione nella colonna **Actions** e conferma la richiesta.

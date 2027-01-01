# Integrazioni di terze parti

Le **Integrazioni di terze parti** collegano DocBits a sistemi esterni come Infor ION e Vertex Tax. Solo gli amministratori dell’organizzazione possono modificare le connessioni.

Apri le **Impostazioni**. Nella barra laterale, seleziona **Integrazioni di terze parti** nella sezione **Sistema e amministrazione**. Ogni integrazione ha una scheda dedicata. Quando aggiungi un’integrazione, DocBits mostra quali tipi sono disponibili e quali hanno già una connessione.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-it.png" alt="Integrazioni di terze parti selezionato nella barra laterale sotto Integrazione e SSO" width="242"><figcaption></figcaption></figure>

## Infor ION

Seleziona **Infor ION**. Tramite Infor ION API Gateway, DocBits può leggere i dati dei sistemi ERP Infor M3, LN o CSD e cercare documenti in Infor Document Management (IDM). Il campo **Nome della società** è facoltativo. Un nome come `Infor PROD` aiuta il team a riconoscere la connessione.

### Scegliere il tipo di connessione

In **How should DocBits connect to Infor?** scegli come DocBits deve autenticarsi in Infor.

| Tipo di connessione | Requisito | Autenticazione |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Un account di servizio condiviso da tutta l’organizzazione |
| **Infor MCP servers** | Infor Velocity Suite | Ogni persona usa il proprio account Infor |

La scheda mostra il tipo di connessione in uso. Puoi attivare un solo tipo alla volta. La modifica ha effetto quando fai clic su **Salva**. DocBits conserva le impostazioni del tipo precedente, così puoi ripristinarlo in seguito.

### Configurare le API Infor

1. Se lo desideri, assegna un nome alla connessione.
2. Trascina il file `.ionapi` fornito da Infor ION API nell’area **Credenziali** o fai clic nell’area per selezionarlo. DocBits accetta solo file con questa estensione e li invia al server senza mostrarne il contenuto. Puoi sostituire o eliminare il file in seguito.
3. In **Infor systems** attiva i sistemi che DocBits deve consultare.
   * **Infor LN** consente di consultare ordini, ricevimenti, articoli e partner commerciali.
   * **Infor M3** consente di consultare ordini, consegne, articoli e fornitori.
   * **Infor Document Management (IDM)** consente di cercare i dettagli dei documenti con entrambi i sistemi.
4. Indica l’azienda per ciascun sistema attivo e, se necessario, la divisione M3. L’identificativo dell’azienda in CSD può contenere fino a otto lettere o cifre. Per eliminare un valore memorizzato, svuota il campo e salva le modifiche.
5. Fai clic su **Salva**, poi su **Collegamento di prova**. Il test usa le ultime impostazioni salvate.

Le connessioni esistenti a **Infor CSD** (CloudSuite Distribution, in precedenza SX.e) rimangono attive. Al momento non puoi attivare singolarmente le API di CSD.

La scheda **stati di connessione** indica se la connessione è attiva, in attesa di verifica, in errore o da configurare. Mostra anche il tenant Infor, l’host, la data dell’ultimo test e lo stato della crittografia delle credenziali. Se il server non dispone di una chiave di crittografia, DocBits memorizza le credenziali in chiaro. Quando la chiave è disponibile, DocBits le cifra al successivo salvataggio della connessione.

### Scegliere le API da consultare

Se modifichi la selezione in **Infor systems**, fai clic su **Salva** per aggiornare l’elenco **API disponibili**. Inizialmente tutte le API sono disattivate. Per ciascuna API è indicato il livello di rischio, basso, medio o alto. Le API ad alto rischio consentono di leggere dati sensibili, come prezzi e pagamenti. Attivale solo se necessario.

**DocBits salva immediatamente ogni attivazione o disattivazione di un’API.** Non occorre fare clic su **Salva**. DocBits usa l’account di servizio della connessione per accedere ai dati in sola lettura. Gli amministratori dell’organizzazione possono consultarli tramite l’interfaccia MCP di DocBits.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-it.png" alt="API disponibili con le indicazioni sull’accesso in sola lettura e sul salvataggio immediato delle modifiche" width="800"><figcaption></figcaption></figure>

### Configurare i server MCP di Infor

Seleziona **Infor MCP servers** e attiva i server necessari tra quelli disponibili nel tuo ambiente Infor.

* **Infor LN** consente di consultare ordini, articoli e partner commerciali.
* **Infor M3** consente di consultare i dati M3. Prima attiva gli strumenti corrispondenti in Infor.
* **Infor IDM** consente di cercare documenti.

Fai clic su **Salva**. Ogni persona accede con il proprio account Infor. Non serve un file `.ionapi`.

### Eliminare una connessione

Il pulsante **Cancellare** elimina le credenziali e le impostazioni delle API Infor. Per riutilizzare la connessione dovrai configurarla di nuovo. Se la tua organizzazione usa i server MCP di Infor, questi rimangono attivi.

## Vertex Tax

Apri **Impostazioni** → **Integrazioni di terze parti** → **Vertex Tax** e segui le istruzioni nella pagina [Verifica di Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md).

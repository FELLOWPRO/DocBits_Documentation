# Importazione

## Panoramica

Usa **Import** per configurare come i documenti arrivano automaticamente in DocBits, senza caricamento manuale: da un server FTP/SFTP, da una casella di posta collegata o tramite e-mail all'indirizzo in entrata di DocBits. Per creare una connessione è necessario un account amministratore. Verifica l'organizzazione e l'ambiente correnti prima di inserire i dettagli della connessione.

| Se i tuoi documenti... | Usa |
| --- | --- |
| vengono depositati come file su un server FTP, FTPS o SFTP | [FTP Import](#ftp-import) |
| arrivano in una casella di posta di tua proprietà (IMAP o Microsoft 365) | [Email Import](#email-import) |
| possono essere semplicemente inviati a un indirizzo DocBits da mittenti approvati | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-it-20261109.png" alt="Pagina delle impostazioni di importazione con l'elenco FTP Import e l'elenco Email Import, ciascuno con il proprio pulsante New"><figcaption><p>La pagina Import: l'elenco FTP Import e l'elenco Email Import, ciascuno con il proprio pulsante <strong>New</strong>.</p></figcaption></figure>

## Come accedere

1. Vai a **Impostazioni** → **Elaborazione Documenti** → **Import**.
2. Espandi la sezione richiesta. **FTP Import** e **Email Import** hanno ciascuna il proprio pulsante **New**. La sezione **Inbound Emails** viene mostrata solo quando l'opzione Inbound Emails è attivata per la tua organizzazione (vedi [Inbound Emails](#inbound-emails)).

## View import flow

Il pulsante **View import flow** in alto a destra apre **Impostazioni** → **Sistema e amministrazione** → **Infrastruttura** nella scheda **Import channels**. Offre una panoramica in sola lettura delle cartelle FTP e delle caselle e-mail configurate, compreso se ciascuna è attiva. Il pulsante **Edit** lì ti riporta a questa pagina. Vedi [Infrastruttura](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabella FTP Import con il pulsante New e le colonne per tipo, server, nome utente, porta, sotto-organizzazione e directory"><figcaption><p>Usa New in FTP Import per aggiungere una connessione a un server. In questo esempio le righe delle connessioni esistenti sono oscurate.</p></figcaption></figure>

### Requisiti

* Un server FTP, FTPS o SFTP raggiungibile dal servizio di importazione.
* L'indirizzo del server, il protocollo, la porta, il nome utente e la password forniti dall'amministratore.
* Una directory di importazione e, se è richiesta l'archiviazione, una directory di archivio approvata.

### Aggiungere una nuova connessione

Fai clic su **New** in **FTP Import**. La connessione viene creata in una procedura guidata in tre passaggi (**Server Configuration**, **Options**, **Config**). Usa **Next** e **Back** per spostarti tra i passaggi; **Save** è disponibile solo nell'ultimo passaggio. I campi obbligatori sono contrassegnati da un asterisco. **Cancel** o l'icona di chiusura abbandona la procedura senza salvare.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Procedura guidata per una nuova connessione FTP con SFTP, porta 22 e campi delle directory"><figcaption><p>La procedura guidata della connessione FTP. I campi Password e chiave API sono oscurati; questo esempio non è stato salvato.</p></figcaption></figure>

**Passaggio 1: Server Configuration**

* **Type**: il protocollo di trasferimento (**FTP**, **FTPS** o **SFTP**). Predefinito: **SFTP**. Scegli il protocollo richiesto dal tuo provider del server. L'FTP semplice invia i dati non cifrati: usa SFTP o FTPS ogni volta che il server li supporta.
* **Port**: predefinita **22** (la porta SFTP standard). Modificala quando il tuo server usa un'altra porta, ad esempio la porta FTP abituale 21 o la porta FTPS 990. La procedura mostra un **Connection Tip** con queste indicazioni.
* **Server name**: nome host o indirizzo del server.
* **Username** e **Password**: le credenziali dell'account tecnico sul server. Usa un account dedicato che veda solo la cartella di importazione.
* **Ignore certificate** (solo per **FTP** e **FTPS**): salta il controllo del certificato di sicurezza del server. Predefinito: disattivato. Attivalo solo per un server con un certificato autofirmato di cui ti fidi; rimuove la protezione contro un server contraffatto.

**Passaggio 2: Options**

* **Primary Directory**: la directory di base sul server.
* **Import Directory**: la cartella che DocBits legge. L'elenco delle cartelle viene caricato dal server, quindi è disponibile solo dopo il salvataggio della connessione. Salva la connessione, poi apri **Edit** per selezionare la cartella.
* **Include Subfolder Files**: legge anche i file nelle sottocartelle. Predefinito: disattivato.
* **After Import** stabilisce cosa accade a un file dopo l'importazione. Le due opzioni si escludono a vicenda:
  * **Archive after Import** sposta il file in una **Archive directory** che selezioni. Consigliato, perché puoi sempre controllare l'originale. Con **Include Subfolder Files** attivo, la directory di archivio non deve trovarsi all'interno della cartella di importazione; altrimenti la procedura mostra un errore.
  * **Delete after Import** rimuove il file dal server e mostra un avviso. Usalo solo quando il sistema di origine conserva una propria copia, perché il file non può essere recuperato dal server in seguito.
  * Se nessuna delle due è attiva, i file restano dove sono.
* **Document Type**: il tipo di documento assegnato ai file importati.
* **File name matching patterns**: limita quali nomi di file vengono importati. Lascialo vuoto per considerare tutti i file.
* **Retry interval (min)** e **Retry duration (hours)**: con quale frequenza e per quanto tempo DocBits ripete una connessione non riuscita. Valori predefiniti: **60** minuti e **48** ore. Valori ammessi: da 5 a 1440 minuti e da 1 a 168 ore. Quando la durata dei tentativi è trascorsa senza successo, DocBits disattiva automaticamente la connessione e, quando la riapri, mostra un avviso con l'ultimo errore di connessione.
* **Notification emails (comma-separated)**: indirizzi che vengono avvisati dei problemi di connessione, ad esempio della disattivazione automatica. Gli indirizzi non validi vengono rifiutati al salvataggio.

**Passaggio 3: Config**

* **Sub-Organizations**: assegna i documenti importati a una sotto-organizzazione.
* **API Key**: la chiave di abbonamento all'app esistente della tua organizzazione. L'icona a forma di occhio la mostra o la nasconde; **Copy** la copia negli appunti. Questi controlli non creano una nuova chiave. Mantienila riservata; non inserirla in screenshot o messaggi di assistenza.
* Per una connessione già salvata, il passaggio 3 offre anche **Test connection** (verifica subito l'accesso) e **Import** (avvia subito un'importazione; usalo con consapevolezza).

Fai clic su **Save** per creare la connessione. Nel menu **Actions** della riga salvata, scegli **Activate** quando le importazioni sono autorizzate a essere eseguite.

### FTP Import Log

Il pulsante del registro accanto a **New** in **FTP Import** apre l'**Import Log** per tutte le connessioni FTP. Elenca ogni file con il suo stato (**Completed**, **Failed** o in corso), il passaggio raggiunto, il nome del file, il percorso di origine e di destinazione, la connessione (configurazione) a cui appartiene, l'ora di creazione e l'eventuale errore. Usa il filtro dello stato e il campo di ricerca per restringere l'elenco. Controlla la colonna dell'errore prima di ripetere un'importazione.

### Azioni per FTP

Il menu **Actions** della connessione salvata offre:

* **Test connection**: contatta il server configurato per verificare la connessione.
* **Connection Logs**: esamina i tentativi di connessione e gli errori.
* **Import Log**: mostra i file importati di questa connessione.
* **Activate/Deactivate**: attiva o interrompe l'elaborazione automatica per questa connessione.
* **Edit**: modifica la sua configurazione.
* **Delete**: rimuove la connessione.

Il test, l'attivazione, la modifica e l'eliminazione agiscono su una connessione reale. Verifica la riga e l'organizzazione selezionate prima di usarli.

## Email Import

Una casella di posta collegata è distinta dall'indirizzo e-mail in entrata di DocBits descritto in [Inbound Emails](#inbound-emails). Scegli il metodo adatto al tuo processo.

L'elenco mostra, per ogni connessione, il nome utente, l'indirizzo e-mail, l'indirizzo e-mail condiviso, il protocollo, la cifratura, le sotto-organizzazioni, la cartella, l'instradamento dei documenti, chi l'ha modificata per ultimo (**Updated By**) e quando (**Last Modified On**). Il testo introduttivo rimanda a ulteriori informazioni sul sito web di DocBits.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabella Email Import con New, l'icona del registro di importazione e le colonne di configurazione della casella"><figcaption><p>Usa New per una connessione a una casella di posta oppure l'icona del registro per esaminare le importazioni. Le righe delle connessioni esistenti e il link informativo sono oscurati.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: vengono importati solo i documenti con i seguenti tipi di file.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Come vengono riconosciuti gli allegati**

Oltre alle estensioni di file elencate sopra, DocBits identifica un documento anche dal suo **contenuto effettivo del file** (firma del file), non solo dal tipo di contenuto dichiarato dal sistema di posta mittente. Questo è rilevante per le e-mail **inoltrate**: i server di posta e i gateway intermedi rietichettano spesso un allegato con un tipo generico (`application/octet-stream`) invece che, ad esempio, `application/pdf` o `application/xml`. DocBits riconosce e importa comunque correttamente questi allegati.

* I messaggi `.eml` **inoltrati** e gli allegati Outlook **`winmail.dat`** (TNEF) vengono scompattati e i documenti in essi contenuti vengono importati.
* **Codifica XML:** quando una fattura XML viene rietichettata con un tipo generico (`application/octet-stream`), DocBits la riconosce dalla sua dichiarazione `<?xml`, tollerando un byte-order mark (BOM) iniziale **UTF-8** o **UTF-16** (LE/BE) — attualmente solo queste codifiche BOM vengono rilevate automaticamente dal contenuto. Un allegato che mantiene un nome di file `.xml` viene importato indipendentemente dalla sua codifica.
* **Ignorati:** le immagini inline che accompagnano un'e-mail (loghi di firma / immagini incorporate — PNG, JPG, GIF, BMP) vengono saltate silenziosamente e **non** vengono conteggiate come importazioni non riuscite.

Se un allegato non può essere importato e l'opzione **“Reply to this email if import can not be done”** è attivata per l'indirizzo in entrata, viene notificato l'indirizzo di risposta configurato.
{% endhint %}

### Aggiungere una nuova connessione IMAP

1. Fai clic su **New** in **Email Import** e seleziona **IMAP** sotto **Protocol**.
2. In **Email Server Setup**, inserisci il nome del server, la porta, la cifratura (**SSL** o **TLS**), il nome utente, l'indirizzo e-mail e la password. Usa i valori richiesti dal tuo provider di posta; la porta 993 è la porta abituale per IMAP su SSL, ma deve corrispondere al tuo provider.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup con protocollo, server, porta, cifratura, credenziali dell'account e Next"><figcaption><p>Completa i campi richiesti del server e dell'account prima di Next. L'area della password è oscurata; in questo esempio non è stata inviata alcuna credenziale della casella di posta.</p></figcaption></figure>

L'icona di copia accanto a **Password** copia la password inserita negli appunti. **Cancel** o l'icona di chiusura abbandona questa procedura guidata di nuova connessione senza salvarla.

3. Fai clic su **Next** per aprire **Options**. Scegli se **Merge attached documents** o **Block duplicate filename import**. **Email Notification** abilita un'e-mail di conferma dopo l'importazione; attivala solo quando questo comportamento è desiderato.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Passaggio IMAP Options con unione degli allegati, filtro dei nomi di file duplicati, notifica e-mail, Back e Next"><figcaption><p>Options separa il comportamento di importazione dalla notifica e-mail. In questo esempio non salvato entrambe le caselle di controllo e l'interruttore di notifica sono disattivati.</p></figcaption></figure>

4. Fai clic su **Next** per aprire **Config**. Seleziona le **Sub-Organizations** richieste, controlla la **API Key** esistente, imposta il destinatario per gli errori di importazione e verifica **Document Routing**. Espandi **Advanced Settings** solo quando il processo richiede opzioni aggiuntive.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Passaggio IMAP Config con organizzazione, chiave API oscurata, notifiche di errore, instradamento dei documenti, Advanced Settings e Save"><figcaption><p>Config riunisce l'assegnazione dell'organizzazione, la chiave esistente, le notifiche di errore e l'instradamento. La chiave è oscurata e Save non è stato usato.</p></figcaption></figure>

In **Config**, l'icona a forma di occhio mostra o nasconde la **API Key** esistente e **Copy** la copia negli appunti. Nessuno dei due controlli genera una nuova chiave.

5. Fai clic su **Save** quando la configurazione è pronta. Poi usa **Activate** nel menu **Actions** della connessione salvata per avviare l'elaborazione automatica.

Per una connessione IMAP salvata, **Edit** offre opzioni per la cartella e per la gestione successiva all'importazione. Seleziona la cartella di origine e la cartella di destinazione per le e-mail spostate solo dopo che la connessione è stata creata e le cartelle disponibili possono essere caricate.

### Azioni per IMAP

Il menu **Actions** della connessione salvata offre **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. Il test della connessione contatta la casella di posta configurata; l'attivazione abilita l'elaborazione. Esamina i registri prima di ripetere un'importazione non riuscita.

### Aggiungere una nuova connessione OAuth Office365

1. Fai clic su **New** in **Email Import** e seleziona **OAuth Office365** sotto **Protocol**. Per un'applicazione tenant gestita dall'amministratore, seleziona **OAuth Office365 - Tenant** e segui [O365 Tenant](o365-tenant.md).
2. Controlla **Document Routing** prima dell'autenticazione.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configurazione OAuth Office365 con Document Routing e il pulsante Authenticate prima dell'autenticazione Microsoft"><figcaption><p>Seleziona la route prima di Authenticate. Questa vista è precedente all'accesso; non è stata avviata alcuna autenticazione Microsoft.</p></figcaption></figure>

3. Fai clic su **Authenticate** quando la connessione alla casella di posta è autorizzata. Completa l'accesso con codice dispositivo Microsoft usando il codice mostrato da DocBits, poi torna e seleziona **Finish Authentication**.
4. Dopo l'autenticazione, controlla l'organizzazione, la cartella, la casella condivisa, la cartella di spostamento e le opzioni di notifica degli errori offerte per la connessione. Usa **Next** per continuare verso **Config** quando diventa disponibile, poi salva le impostazioni desiderate.
5. Attiva la connessione salvata quando le importazioni automatiche devono essere eseguite. **Import**, dove offerto per una connessione salvata, avvia un'importazione reale; usalo con consapevolezza.

### Azioni per OAuth Office365

Il menu **Actions** della connessione salvata offre **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. La disattivazione interrompe l'elaborazione automatica; l'eliminazione rimuove la configurazione.

### Import Log

Usa l'icona del registro in alto a destra in **Email Import** per esaminare le importazioni di tutte le connessioni configurate alla casella di posta. Usa l'azione **Import Log** di una riga salvata per quella connessione. Controlla oggetto, mittente, stato e dettagli degli errori disponibili prima di decidere se ripetere l'importazione.

## Inbound Emails

Inbound Emails è il modo più semplice per ricevere documenti: ogni organizzazione ha un proprio indirizzo di ricezione DocBits e chiunque tu approvi può inviarvi documenti. Non serve alcun accesso a una casella di posta. È distinto dalle connessioni alla casella di posta descritte sopra.

La sezione **Inbound Emails** viene mostrata solo quando l'opzione Inbound Emails è attivata per la tua organizzazione. Un amministratore può attivarla nelle impostazioni dei moduli dell'organizzazione (**Document Integration**); se non vedi la sezione, rivolgiti al tuo amministratore o all'assistenza DocBits.

* **Info / E-Mail**: l'indirizzo di ricezione dell'organizzazione e dell'ambiente correnti. L'icona di copia lo copia. Usa esattamente l'indirizzo mostrato qui.
* **Senders**: attivalo per limitare l'indirizzo ai mittenti approvati. Le e-mail di un mittente non approvato vengono rifiutate e compaiono come errori nel registro. Usa **Add new** per elencare un altro mittente approvato e assegnare facoltativamente una sotto-organizzazione. Rimuovi una riga con il suo pulsante di eliminazione.
* **Receiver**: attivalo per inserire un indirizzo di destinatario per questa organizzazione. Il campo dell'indirizzo non deve essere vuoto quando l'interruttore è attivo.
* **Notify sender** e **Notify sender on receipt**: interruttori per i messaggi automatici al mittente (il secondo alla ricezione dell'e-mail). Entrambi sono disattivati per impostazione predefinita in una nuova configurazione; attivali solo quando i mittenti devono ricevere e-mail automatiche.
* **Notify error recipients**: quando è attivo, inserisci gli indirizzi che vengono informati delle importazioni non riuscite.
* **Save** memorizza la configurazione. Aggiungere una riga o modificare un interruttore da soli non la salva. **Logs** apre il registro delle e-mail in entrata.

Nel registro, **Errors** mostra solo i messaggi non riusciti, **Inbound** e **Outbound** selezionano la direzione del messaggio e il campo di ricerca restringe l'elenco. Espandi una riga con il suo chevron per vedere ogni allegato con il suo stato, il documento creato e il motivo di un errore. L'icona di copia accanto all'ID di tracciamento copia quell'ID per la risoluzione dei problemi. **Original email**, quando disponibile per una riga in entrata, scarica il messaggio originale selezionato come file `.eml`; non ripete l'importazione.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Mittente consentito salvato con le notifiche disattivate"><figcaption><p>Mittente consentito salvato con le notifiche disattivate</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Importazione non riuscita con allegato, motivo e traccia"><figcaption><p>Importazione non riuscita con allegato, motivo e traccia</p></figcaption></figure>

## Video tutorial: Casella di posta e ricerca errori

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/it.mp4" %}
Casella di posta e ricerca errori
{% endembed %}

[Guarda con sottotitoli e capitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/it.html)

Il video mostra l'indirizzo in entrata di DocBits (distinto da una casella di posta collegata). Punti principali:

* Controlla l'indirizzo di ricezione visualizzato. Appartiene esattamente a questa organizzazione e a questo ambiente; usa l'indirizzo mostrato lì.
* Limita la casella ai mittenti approvati, salva e riapri l'impostazione per verificare che l'elenco dei mittenti sia stato mantenuto.
* Nel registro controlla oggetto, mittente e allegato, poi apri il documento creato e confronta nome del file, numero di fattura, fornitore e importo. Un'importazione riuscita non dice nulla su un'approvazione o su una registrazione ERP.
* Per un messaggio rifiutato, cerca nel registro in entrata con il filtro degli errori. I dettagli indicano la causa (ad esempio un mittente non approvato). Controlla l'elenco dei mittenti e, per gli errori tecnici, consegna al supporto l'ID di tracciamento e il messaggio di errore invece di avviare più volte l'importazione.

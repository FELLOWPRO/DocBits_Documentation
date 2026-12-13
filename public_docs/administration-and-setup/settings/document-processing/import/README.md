# Importazione

## Panoramica

Usa **Importazione** per configurare come i documenti arrivano automaticamente in DocBits, senza caricamento manuale: da un server FTP/SFTP, da una casella di posta collegata o tramite e-mail all'indirizzo in entrata di DocBits. Per creare una connessione è necessario un account amministratore. Verifica l'organizzazione e l'ambiente correnti prima di inserire i dettagli della connessione.

| Se i tuoi documenti... | Usa |
| --- | --- |
| vengono depositati come file su un server FTP, FTPS o SFTP | [FTP Import](#ftp-import) |
| arrivano in una casella di posta di tua proprietà (IMAP o Microsoft 365) | [Email Import](#email-import) |
| possono essere semplicemente inviati a un indirizzo DocBits da mittenti approvati | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207-it.png" alt="Pagina Importazione con il pulsante Visualizza il flusso di importazione, la scheda Importazione FTP e la scheda Importazione di e-mail, ciascuna con Nuovo e un pulsante del registro"><figcaption><p>La pagina <strong>Importazione</strong>: le schede <strong>Importazione FTP</strong> e <strong>Importazione di e-mail</strong>, ciascuna con <strong>Nuovo</strong> e un pulsante del registro, e <strong>Visualizza il flusso di importazione</strong> in alto a destra. I nomi di server e caselle di posta sono sostituiti da valori di esempio.</p></figcaption></figure>

## Come accedere

1. Vai a **Impostazioni** → **Elaborazione Documenti** → **Importazione**.
2. Espandi la sezione richiesta. **Importazione FTP** e **Importazione di e-mail** hanno ciascuna il proprio pulsante **Nuovo**. La sezione **Email in entrata** viene mostrata solo quando l'opzione Inbound Emails è attivata per la tua organizzazione (vedi [Inbound Emails](#inbound-emails)).

## View import flow

Il pulsante **Visualizza il flusso di importazione** in alto a destra apre **Impostazioni** → **Sistema e amministrazione** → **Infrastruttura** nella scheda **Import channels**. Offre una panoramica in sola lettura delle cartelle FTP e delle caselle e-mail configurate, compreso se ciascuna è attiva. Il pulsante **Edit** lì ti riporta a questa pagina. Vedi [Infrastruttura](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207-it.png" alt="Scheda Importazione FTP con i pulsanti Nuovo e Importa registro e le colonne Tipo, URL Del Server, Nome Utente, Porta, Sotto-Organizzazioni, Elenco Primario e Azioni"><figcaption><p>La scheda <strong>Importazione FTP</strong>: <strong>Nuovo</strong> avvia la procedura guidata, il pulsante del registro accanto apre il registro di importazione. Server e utente sono valori di esempio.</p></figcaption></figure>

### Requisiti

* Un server FTP, FTPS o SFTP raggiungibile dal servizio di importazione.
* L'indirizzo del server, il protocollo, la porta, il nome utente e la password forniti dall'amministratore.
* Una directory di importazione e, se è richiesta l'archiviazione, una directory di archivio approvata.

### Aggiungere una nuova connessione

Fai clic su **Nuovo** in **Importazione FTP**. La connessione viene creata in una procedura guidata in tre passaggi (**Configurazione del server**, **Opzioni**, **Configurazione**). Usa **Avanti** e **Indietro** per spostarti tra i passaggi; **Salva** è disponibile solo nell'ultimo passaggio. I campi obbligatori sono contrassegnati da un asterisco. **Annulla** o l'icona di chiusura abbandona la procedura senza salvare.

**Passaggio 1: Configurazione del server**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207-it.png" alt="Passaggio 1 Configurazione del server della procedura guidata FTP con Tipo SFTP, Porta 22, Nome del server, Nome utente e Password e il Suggerimento per la connessione"><figcaption><p>Passaggio 1: <strong>Configurazione del server</strong>. Valori di esempio; la procedura guidata non è stata salvata.</p></figcaption></figure>

* **Tipo**: il protocollo di trasferimento (**FTP**, **FTPS** o **SFTP**). Predefinito: **SFTP**. Scegli il protocollo richiesto dal tuo provider del server. L'FTP semplice invia i dati non cifrati: usa SFTP o FTPS ogni volta che il server li supporta.
* **Porta**: predefinita **22** (la porta SFTP standard). Modificala quando il tuo server usa un'altra porta, ad esempio la porta FTP abituale 21 o la porta FTPS 990. La procedura mostra un **Suggerimento per la connessione** con queste indicazioni.
* **Nome del server**: nome host o indirizzo del server.
* **Nome utente** e **Password**: le credenziali dell'account tecnico sul server. Usa un account dedicato che veda solo la cartella di importazione.
* **Ignore certificate** (solo per **FTP** e **FTPS**): salta il controllo del certificato di sicurezza del server. Predefinito: disattivato. Attivalo solo per un server con un certificato autofirmato di cui ti fidi; rimuove la protezione contro un server contraffatto.

**Passaggio 2: Opzioni**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207-it.png" alt="Passaggio 2 Opzioni della procedura guidata FTP con Elenco primario, Elenco delle importazioni, Includere i file delle sottocartelle, Archiviare dopo l'importazione, Elimina dopo l'importazione, Tipo di documento, modelli dei nomi di file e tentativo di riconnessione"><figcaption><p>Passaggio 2: <strong>Opzioni</strong> con le directory di importazione, i due interruttori esclusivi <strong>Dopo l'importazione</strong> e le impostazioni dei nuovi tentativi.</p></figcaption></figure>

* **Elenco primario**: la directory di base sul server.
* **Elenco delle importazioni**: la cartella che DocBits legge. L'elenco delle cartelle viene caricato dal server, quindi è disponibile solo dopo il salvataggio della connessione. Salva la connessione, poi apri **Edit** per selezionare la cartella.
* **Includere i file delle sottocartelle**: legge anche i file nelle sottocartelle. Predefinito: disattivato.
* **Dopo l'importazione** stabilisce cosa accade a un file dopo l'importazione. Le due opzioni si escludono a vicenda:
  * **Archiviare dopo l'importazione** sposta il file in una **Archive directory** che selezioni. Consigliato, perché puoi sempre controllare l'originale. Con **Includere i file delle sottocartelle** attivo, la directory di archivio non deve trovarsi all'interno della cartella di importazione; altrimenti la procedura mostra un errore.
  * **Elimina dopo l'importazione** rimuove il file dal server e mostra un avviso. Usalo solo quando il sistema di origine conserva una propria copia, perché il file non può essere recuperato dal server in seguito.
  * Se nessuna delle due è attiva, i file restano dove sono.
* **Tipo di documento**: il tipo di documento assegnato ai file importati.
* **Modelli di corrispondenza dei nomi di file**: limita quali nomi di file vengono importati. Lascialo vuoto per considerare tutti i file.
* **Intervallo di ritrasmissione (minuti)** e **Tempo di ripetizione del tentativo (ore)**: con quale frequenza e per quanto tempo DocBits ripete una connessione non riuscita. Valori predefiniti: **60** minuti e **48** ore. Valori ammessi: da 5 a 1440 minuti e da 1 a 168 ore. Quando la durata dei tentativi è trascorsa senza successo, DocBits disattiva automaticamente la connessione e, quando la riapri, mostra un avviso con l'ultimo errore di connessione.
* **Email di notifica (separate da virgole)**: indirizzi che vengono avvisati dei problemi di connessione, ad esempio della disattivazione automatica. Gli indirizzi non validi vengono rifiutati al salvataggio.

**Passaggio 3: Configurazione**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207-it.png" alt="Passaggio 3 Configurazione della procedura guidata FTP con Sotto-organizzazioni, la chiave API nascosta con icona a forma di occhio e Copia, Indietro e Salva"><figcaption><p>Passaggio 3: <strong>Configurazione</strong> con la sotto-organizzazione e la chiave API esistente (nascosta).</p></figcaption></figure>

* **Sotto-organizzazioni**: assegna i documenti importati a una sotto-organizzazione.
* **Chiave API**: la chiave di abbonamento all'app esistente della tua organizzazione. L'icona a forma di occhio la mostra o la nasconde; **Copia** la copia negli appunti. Questi controlli non creano una nuova chiave. Mantienila riservata; non inserirla in screenshot o messaggi di assistenza.
* Per una connessione già salvata, il passaggio 3 offre anche **Test connection** (verifica subito l'accesso) e **Import** (avvia subito un'importazione; usalo con consapevolezza).

Fai clic su **Salva** per creare la connessione. Nel menu **Actions** della riga salvata, scegli **Activate** quando le importazioni sono autorizzate a essere eseguite.

### FTP Import Log

Il pulsante del registro accanto a **Nuovo** in **Importazione FTP** apre l'**Importa registro** per tutte le connessioni FTP. Elenca ogni file con il suo stato (**Completato**, **Fallito** o in corso), il passaggio raggiunto, il nome del file, il percorso di origine e di destinazione, la connessione (configurazione) a cui appartiene, l'ora di creazione e l'eventuale errore. Usa il filtro dello stato (**Tutti**, **Completato**, **Fallito**) e il campo di ricerca per restringere l'elenco. Controlla la colonna dell'errore prima di ripetere un'importazione.

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207-it.png" alt="Finestra Importa registro di Importazione FTP con i filtri Tutti, Completato e Fallito e le colonne Stato, Passo, Nome Del Documento, Percorso Di Origine, Percorso Di Destinazione, Configurazione, Creato ed Errore"><figcaption><p>Il registro FTP <strong>Importa registro</strong> con i filtri <strong>Tutti</strong>, <strong>Completato</strong> e <strong>Fallito</strong>. I nomi delle cartelle sono sostituiti da percorsi di esempio.</p></figcaption></figure>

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

L'elenco mostra, per ogni connessione, il nome utente, l'indirizzo e-mail, l'indirizzo e-mail condiviso, il protocollo, la cifratura, le sotto-organizzazioni, la cartella, l'instradamento dei documenti, chi l'ha modificata per ultimo (**Aggiornato da**) e quando (**Ultimo aggiornamento il**). Il testo introduttivo rimanda a ulteriori informazioni sul sito web di DocBits.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-it.png" alt="Scheda Importazione di e-mail con Nuovo, il pulsante del registro e le colonne da Nome Utente a Ultimo aggiornamento il"><figcaption><p>La scheda <strong>Importazione di e-mail</strong> con <strong>Nuovo</strong>, il pulsante del registro e l'elenco delle connessioni con <strong>Aggiornato da</strong> e <strong>Ultimo aggiornamento il</strong>. Nomi delle caselle, indirizzi e nomi utente sono sostituiti da valori di esempio.</p></figcaption></figure>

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

Se un allegato non può essere importato e l'opzione **“Rispondere a questa e-mail se l'importazione non può essere effettuata”** è attivata per l'indirizzo in entrata, viene notificato l'indirizzo di risposta configurato.
{% endhint %}

### Aggiungere una nuova connessione IMAP

1. Fai clic su **Nuovo** in **Importazione di e-mail** e seleziona **IMAP** sotto **Protocol**.
2. In **Email Server Setup**, inserisci il nome del server, la porta, la cifratura (**SSL** o **TLS**), il nome utente, l'indirizzo e-mail e la password. Usa i valori richiesti dal tuo provider di posta; la porta 993 è la porta abituale per IMAP su SSL, ma deve corrispondere al tuo provider.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup con protocollo, server, porta, cifratura, credenziali dell'account e Next"><figcaption><p><em>Immagine · inglese</em> — Completa i campi richiesti del server e dell'account prima di Next. L'area della password è oscurata; in questo esempio non è stata inviata alcuna credenziale della casella di posta.</p></figcaption></figure>

L'icona di copia accanto a **Password** copia la password inserita negli appunti. **Cancel** o l'icona di chiusura abbandona questa procedura guidata di nuova connessione senza salvarla.

3. Fai clic su **Next** per aprire **Options**. Scegli se **Merge attached documents** o **Block duplicate filename import**. **Email Notification** abilita un'e-mail di conferma dopo l'importazione; attivala solo quando questo comportamento è desiderato.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Passaggio IMAP Options con unione degli allegati, filtro dei nomi di file duplicati, notifica e-mail, Back e Next"><figcaption><p><em>Immagine · inglese</em> — Options separa il comportamento di importazione dalla notifica e-mail. In questo esempio non salvato entrambe le caselle di controllo e l'interruttore di notifica sono disattivati.</p></figcaption></figure>

4. Fai clic su **Next** per aprire **Config**. Seleziona le **Sub-Organizations** richieste, controlla la **API Key** esistente, imposta il destinatario per gli errori di importazione e verifica **Document Routing**. Espandi **Advanced Settings** solo quando il processo richiede opzioni aggiuntive.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Passaggio IMAP Config con organizzazione, chiave API oscurata, notifiche di errore, instradamento dei documenti, Advanced Settings e Save"><figcaption><p><em>Immagine · inglese</em> — Config riunisce l'assegnazione dell'organizzazione, la chiave esistente, le notifiche di errore e l'instradamento. La chiave è oscurata e Save non è stato usato.</p></figcaption></figure>

In **Config**, l'icona a forma di occhio mostra o nasconde la **API Key** esistente e **Copy** la copia negli appunti. Nessuno dei due controlli genera una nuova chiave.

5. Fai clic su **Save** quando la configurazione è pronta. Poi usa **Activate** nel menu **Actions** della connessione salvata per avviare l'elaborazione automatica.

Per una connessione IMAP salvata, **Edit** offre opzioni per la cartella e per la gestione successiva all'importazione. Seleziona la cartella di origine e la cartella di destinazione per le e-mail spostate solo dopo che la connessione è stata creata e le cartelle disponibili possono essere caricate.

### Azioni per IMAP

Il menu **Actions** della connessione salvata offre **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. Il test della connessione contatta la casella di posta configurata; l'attivazione abilita l'elaborazione. Esamina i registri prima di ripetere un'importazione non riuscita.

### Aggiungere una nuova connessione OAuth Office365

1. Fai clic su **Nuovo** in **Importazione di e-mail** e seleziona **OAuth Office365** sotto **Protocol**. Per un'applicazione tenant gestita dall'amministratore, seleziona **OAuth Office365 - Tenant** e segui [O365 Tenant](o365-tenant.md).
2. Controlla **Document Routing** prima dell'autenticazione.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configurazione OAuth Office365 con Document Routing e il pulsante Authenticate prima dell'autenticazione Microsoft"><figcaption><p><em>Immagine · inglese</em> — Seleziona la route prima di Authenticate. Questa vista è precedente all'accesso; non è stata avviata alcuna autenticazione Microsoft.</p></figcaption></figure>

3. Fai clic su **Authenticate** quando la connessione alla casella di posta è autorizzata. Completa l'accesso con codice dispositivo Microsoft usando il codice mostrato da DocBits, poi torna e seleziona **Finish Authentication**.
4. Dopo l'autenticazione, controlla l'organizzazione, la cartella, la casella condivisa, la cartella di spostamento e le opzioni di notifica degli errori offerte per la connessione. Usa **Next** per continuare verso **Config** quando diventa disponibile, poi salva le impostazioni desiderate.
5. Attiva la connessione salvata quando le importazioni automatiche devono essere eseguite. **Import**, dove offerto per una connessione salvata, avvia un'importazione reale; usalo con consapevolezza.

### Azioni per OAuth Office365

Il menu **Actions** della connessione salvata offre **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** e **Delete**. La disattivazione interrompe l'elaborazione automatica; l'eliminazione rimuove la configurazione.

### Import Log

Usa l'icona del registro in alto a destra in **Importazione di e-mail** per esaminare le importazioni di tutte le connessioni configurate alla casella di posta. Usa l'azione **Import Log** di una riga salvata per quella connessione. Controlla oggetto, mittente, stato e dettagli degli errori disponibili prima di decidere se ripetere l'importazione.

## Inbound Emails

Inbound Emails è il modo più semplice per ricevere documenti: ogni organizzazione ha un proprio indirizzo di ricezione DocBits e chiunque tu approvi può inviarvi documenti. Non serve alcun accesso a una casella di posta. È distinto dalle connessioni alla casella di posta descritte sopra.

La sezione **Email in entrata** viene mostrata solo quando l'opzione Inbound Emails è attivata per la tua organizzazione. Un amministratore può attivarla nelle impostazioni dei moduli dell'organizzazione (**Document Integration**); se non vedi la sezione, rivolgiti al tuo amministratore o all'assistenza DocBits.

* **Informazioni / Posta elettronica**: l'indirizzo di ricezione dell'organizzazione e dell'ambiente correnti. L'icona di copia lo copia. Usa esattamente l'indirizzo mostrato qui.
* **Importazione del documento solo da e-mail predefinite**: attivalo per limitare l'indirizzo ai mittenti approvati. Le e-mail di un mittente non approvato vengono rifiutate e compaiono come errori nel registro. Usa **Aggiungi** (sotto **Inserire l'e-mail qui**) per elencare un altro mittente approvato e assegnare facoltativamente una sotto-organizzazione. Rimuovi una riga con il suo pulsante di eliminazione.
* **Receiver**: attivalo per inserire un indirizzo di destinatario per questa organizzazione. Il campo dell'indirizzo non deve essere vuoto quando l'interruttore è attivo.
* **Avvisa il mittente in caso di errore durante l'importazione.** e **Rispondi al mittente confermando la ricezione dell'email.**: interruttori per i messaggi automatici al mittente (il secondo alla ricezione dell'e-mail). Entrambi sono disattivati per impostazione predefinita in una nuova configurazione; attivali solo quando i mittenti devono ricevere e-mail automatiche.
* **Invia notifiche di errore agli indirizzi email specificati.**: quando è attivo, inserisci gli indirizzi che vengono informati delle importazioni non riuscite.
* **Salva** memorizza la configurazione. Aggiungere una riga o modificare un interruttore da soli non la salva. **Registri** apre il registro delle e-mail in entrata.

Nel registro, **Errori** mostra solo i messaggi non riusciti, **In entrata** e **In uscita** selezionano la direzione del messaggio e il campo di ricerca restringe l'elenco. Espandi una riga con il suo chevron per vedere ogni allegato con il suo stato, il documento creato e il motivo di un errore. L'icona di copia accanto all'ID di tracciamento copia quell'ID per la risoluzione dei problemi. **Original email**, quando disponibile per una riga in entrata, scarica il messaggio originale selezionato come file `.eml`; non ripete l'importazione.

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207-it.png" alt="Scheda Email in entrata con l'indirizzo di ricezione, l'interruttore dei mittenti approvati attivo con un mittente, Aggiungi e gli interruttori di notifica"><figcaption><p>La scheda <strong>Email in entrata</strong> con la restrizione ai mittenti attivata e un mittente approvato inserito. Indirizzo e mittente sono valori di esempio; non è stato salvato nulla.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207-it.png" alt="Importa registro delle e-mail in entrata filtrato con Errori, con righe non riuscite, motivo e nomi dei file non riusciti"><figcaption><p>Il registro delle e-mail in entrata con il filtro <strong>Errori</strong>: ogni riga non riuscita mostra il motivo e i nomi dei file non riusciti. I motivi sono testi del sistema e possono comparire in inglese.</p></figcaption></figure>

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

**Quali email vengono importate?** · [Connessioni e accesso](../../../../practice/50-cases.md#set-4) · Dove controllo la cartella FTP? [Cliente · mancano delle fatture](../../../../practice/50-cases.md#chat-1)

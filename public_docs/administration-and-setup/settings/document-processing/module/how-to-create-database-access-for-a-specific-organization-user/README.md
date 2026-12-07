# Accesso diretto al database (DB Access)

DB Access offre alla tua organizzazione l'accesso in lettura ai propri dati DocBits tramite una connessione al database, così da poterli interrogare con un client di database come DBeaver. Le credenziali vengono create per organizzazione; non sono legate a un singolo utente.

## Prerequisiti

* Il modulo **AI Document Warehouse** richiede un abbonamento Clickhouse (vedi [Modulo](../README.md)). Chiedi al tuo referente DocBits se non è disponibile nella tua organizzazione.
* Ti serve l'accesso a **Settings → Document Processing → Module** (gruppo **Document Processing** della barra laterale).

## Attivare DB Access e ottenere le credenziali

1. Vai a **Settings → Document Processing → Module**.
2. Usa gli interruttori per attivare le funzioni che ti servono:
   * **AI Document Warehouse**: attiva le funzioni di warehouse basate sull'IA.
   * **DB Access**: attiva l'accesso al database per l'organizzazione.
3. La pagina mostra quindi i dettagli di connessione:
   * **Username**: un nome utente univoco.
   * **Password**: conservala in modo sicuro. Copiala subito e tienila fuori da documenti condivisi.
   * **Database**: il nome del database.
   * **Host**: il nome dell'host.
   * **Port**: la porta del server del database.
   * **SSL Mode**: la connessione richiede `sslmode=require`.
4. Usa l'icona di copia accanto a ogni campo per copiare il valore nel tuo client di database.

## Connettersi con DBeaver

### Connessione tramite host

1. Scegli **PostgreSQL** come tipo di connessione.
2. Inserisci host, porta, database, nome utente e password.
3. Nella scheda **SSL** seleziona **Use SSL** e imposta **SSL mode** su **require**.

### Connessione tramite URL

Compila i campi dell'URL con i valori della pagina Module:

* Sostituisci Host con l'host fornito.
* Sostituisci Port con la porta fornita.
* Sostituisci Database con il nome del database fornito.
* Usa il nome utente e la password forniti.

### Testare ed esplorare

1. Seleziona **Test Connection** per controllare le credenziali e i dettagli di connessione. Se il test riesce, connettiti.
2. Nel tuo client di database apri la sezione **schema** o **tabelle** e controlla le tabelle disponibili.

## Autorizzazioni e rischi

* Chiunque abbia le credenziali può interrogare i dati dell'organizzazione tramite la connessione al database. Condividile solo con persone autorizzate a vedere questi dati.
* I diritti di accesso dell'utente del database (ad esempio se è di sola lettura) non sono descritti in questa pagina. Confermali con il supporto DocBits prima di consegnare le credenziali ad altri.
* Non conservare la password in luoghi non protetti. Se la password diventa nota a persone non autorizzate, contatta il supporto.

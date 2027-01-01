# FAQ per Amministratori di WatchDog e Risoluzione dei Problemi

**Problemi di metodo, installazione e connessione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part1/v1/it.mp4" %}

**Problemi di configurazione e importazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part2/v1/it.mp4" %}

**Problemi di esportazione e aggiornamento, e dove cercare**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part3/v1/it.mp4" %}

**Script di pulizia del build runner e riepilogo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part4/v1/it.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-diagnosis-1164-it.svg" alt="Dove si è fermata l’esportazione?"><figcaption><p>Prima di riprovare, verifica nei registri e nella cartella di destinazione se la consegna è già avvenuta.</p></figcaption></figure>

Questa documentazione aiuta gli amministratori a comprendere i messaggi di errore di WatchDog e a risolvere i problemi.

Apri **Impostazioni** e cerca **WatchDog**. Se manca un file, controlla prima quando il servizio ha contattato DocBits. Poi cerca il documento nei registri e verifica se il destinatario ha già ricevuto il file.

---

## 1. Pagine delle Impostazioni di WatchDog (interfaccia)

### 1.1 Scheda Generale <a href="#id-1.1-scheda-general" id="id-1.1-scheda-general"></a>

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-it.png" alt="Riquadro Scarica WatchDog con il pulsante Scarica ora"><figcaption><p>L’immagine mostra l’ambiente di prova. Scarica il programma dall’ambiente DocBits della tua organizzazione.</p></figcaption></figure>

* Fai clic su **Scarica ora** per ottenere il programma.
* Usa la chiave API della tua organizzazione seguendo la [guida all’installazione](watchdog-installation.md).
* Scegli la frequenza degli aggiornamenti automatici.

### 1.2 Scheda Configurazioni <a href="#id-1.2-scheda-configurations" id="id-1.2-scheda-configurations"></a>

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-it.png" alt="Scheda Configurazioni con i pulsanti per creare importazioni ed esportazioni"><figcaption><p>Controlla il tipo di documento, la sotto-organizzazione e lo stato della regola.</p></figcaption></figure>

* Seleziona **Nuova configurazione di importazione** per scegliere le cartelle e il tipo di documento.
* Seleziona **Nuova configurazione di esportazione** per definire il metodo e la destinazione.
* Per riutilizzare le regole, copiale tra sotto-organizzazioni oppure esportale e importale in formato JSON. Consulta la [guida alla configurazione](watchdog-v2-configuration.md).

> **Importante:** le configurazioni di esportazione ora **richiedono un tipo di documento** (`doc_type`). Le configurazioni senza un tipo di documento valido vengono rifiutate.

### 1.3 Stato del servizio nella scheda Generale <a href="#id-1.3-scheda-status" id="id-1.3-scheda-status"></a>

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-it.png" alt="Stato del servizio WatchDog con ultimo accesso, versione e risorse disponibili"><figcaption><p>In linea indica che il servizio comunica con DocBits. Per controllare l’esito di una singola esportazione, apri Registri.</p></figcaption></figure>

* In **Generale**, confronta **Ultimo accesso** con l’ora in cui si è verificato il problema.
* **Campi tecnici:** `last_restart`, `version_first_seen`, `latest_version_checked_at`
* **Informazioni di sistema:** percorso di installazione, RAM libera, spazio su disco libero

### 1.4 Scheda Registri <a href="#id-1.4-scheda-logs" id="id-1.4-scheda-logs"></a>

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-it.png" alt="Scheda Registri con il campo di ricerca e i filtri per livello e intervallo di tempo"><figcaption><p>Cerca l’ID del documento e confronta l’evento di inizio con il risultato della stessa operazione.</p></figcaption></figure>

* Apri **Registri** e cerca l’ID del documento tra gli eventi disponibili in OpenSearch.
* Restringi i risultati con **Livello di registro** e **Intervallo di tempo**.
* **Tipi di evento:**
  * `FILE_IMPORT_STARTED`: importazione del file avviata
  * `FILE_IMPORT_COMPLETED`: importazione riuscita
  * `FILE_IMPORT_FAILED`: importazione non riuscita
  * `EXPORT_STARTED`: esportazione avviata
  * `EXPORT_COMPLETED`: esportazione riuscita
  * `EXPORT_FAILED`: esportazione non riuscita
  * `FOLDER_VALIDATION_FAILED`: cartella non raggiungibile
  * `CONFIG_LOADED`: configurazione caricata
  * `SERVICE_RESTART_INITIATED`: riavvio del servizio richiesto
  * `SERVICE_RESTART_COMPLETED`: servizio riavviato

### 1.5 Scheda Modelli XSLT <a href="#id-1.5-scheda-xslt-templates" id="id-1.5-scheda-xslt-templates"></a>

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-it.png" alt="Scheda Modelli XSLT con il pulsante Nuovo modello"><figcaption><p>Seleziona Nuovo modello, poi Crea nuovo modello per aprire l’editor.</p></figcaption></figure>

* Carica e gestisci i template di trasformazione XSLT
* Validazione in tempo reale con analisi dei campi
* Collega i template alle configurazioni di esportazione

Prima di cambiare una regola, confronta la versione installata, l’ora del problema, i permessi dell’account del servizio e la configurazione interessata. Gli intervalli di controllo possono variare tra versioni.

---

## 2. Messaggi di Errore di Validazione delle Cartelle

| Errore | Significato | Soluzione |
| :--- | :--- | :--- |
| `not_found` | La cartella non esiste | Crea la cartella o correggi il percorso |
| `no_read_access` | Nessun permesso di lettura | Imposta i permessi per l'account di servizio di WatchDog |
| `no_write_access` | Nessun permesso di scrittura | Concedi i diritti di scrittura all'account di servizio |
| `not_configured` | Percorso della cartella non configurato | Inserisci il percorso nella configurazione |

**Cartelle interessate:**

* **Cartella monitorata per l’importazione:** dove WatchDog cerca i nuovi file
* **Cartella dei file importati:** dove vengono spostati i file importati con successo
* **Cartella di esportazione:** dove WatchDog salva il file XML e, se hai attivato **Esporta PDF**, anche il PDF

---

## 3. Messaggi di Errore di Importazione

| Errore | Significato | Soluzione |
| :--- | :--- | :--- |
| `file_not_found` | Il file è stato eliminato prima dell'importazione | Fornisci di nuovo il file |
| `invalid_file_type` | Sono supportati solo file PDF | Rimuovi gli altri tipi di file |
| `api_not_accessible` | API di DocBits non raggiungibile | Controlla rete/firewall, verifica l'URL dell'API |
| `api_check_failed` | Controllo di integrità dell'API non riuscito | Controlla la chiave API e la connessione |
| `upload_failed` | Caricamento verso l'API non riuscito | Controlla chiave API, rete, stato del server |

---

## 4. Messaggi di Errore di Esportazione

| Errore | Significato | Soluzione |
| :--- | :--- | :--- |
| `transformation_error` | Trasformazione XSLT non riuscita | Controlla il template XSLT, valida la struttura XML |
| `folder_error` | Cartella di esportazione non raggiungibile | Crea la cartella, controlla i permessi |
| `file_write_error` | Impossibile scrivere il file | Controlla lo spazio su disco, i permessi, i blocchi dei file |
| `permission_denied` | Nessun permesso di scrittura | Imposta i permessi dell'account di servizio |
| `creation_failed` | Impossibile creare la cartella | Controlla i permessi della cartella superiore |
| `no_config_match` | Nessuna configurazione di esportazione corrispondente | Crea una configurazione di esportazione con il tipo di documento corretto |

> **Nota:** Le configurazioni di esportazione richiedono un `doc_type`. Se vedi `no_config_match`, verifica che esista una configurazione di esportazione attiva per il tipo del documento.

---

## 5. Configurazione Disabilitata — Motivi

Quando una configurazione viene disabilitata, compare uno di questi motivi:

| Motivo della disabilitazione | Significato |
| :--- | :--- |
| `Watch folder: not_found` | La cartella di importazione non esiste |
| `Watch folder: no_read_access` | La cartella di importazione non è leggibile |
| `Export folder: not_found` | La cartella di esportazione non esiste |
| `Export folder: no_write_access` | La cartella di esportazione non è scrivibile |
| `Success folder: not_found` | La cartella per i file importati non esiste |
| `Success folder: no_write_access` | La cartella per i file importati non è scrivibile |

**Riattivazione automatica:** WatchDog controlla le cartelle regolarmente (ogni 60 secondi). Non appena la cartella è nuovamente raggiungibile, la configurazione viene riattivata automaticamente. Dopo aver risolto accesso e permessi, verifica nei registri che la configurazione sia stata effettivamente riattivata e che un nuovo tentativo riesca.

---

## 6. Cartella degli Errori (`_error`)

I file non riusciti vengono spostati nella cartella `_error`:

**Posizione:** `{import_folder}/_error/{error_type}/`

**Formato del file:** `{original_name}_{YYYYMMDD_HHMMSS}.pdf`

**File sidecar:** Ogni file non riuscito ha un file associato `.error` con:

```
Error Type: transformation_error
Error Message: XSLT template not found
Timestamp: 2026-03-26 08:30:15
Original File: invoice_001.pdf
Original Path: C:\WatchDog\Import\invoice_001.pdf
```

---

## 7. Heartbeat e Stato della Connessione

WatchDog invia un heartbeat a DocBits ogni ~10 secondi con informazioni di sistema:

| Dati inviati | Descrizione |
| :--- | :--- |
| Data e ora | Ora corrente |
| Versione | Versione di WatchDog installata |
| Ultimo riavvio | Ora dell'ultimo riavvio del servizio |
| Aggiornamenti automatici | Indica se l'aggiornamento automatico è attivo |
| Versione più recente | Ultima versione disponibile |
| Percorso di installazione | Dove è installato WatchDog |
| RAM e spazio su disco disponibili | Risorse di sistema disponibili |

### Stato della Connessione

| Stato | Significato |
| :--- | :--- |
| ✅ **In linea** | WatchDog è connesso e attivo |
| ⚠️ **Fuori linea** | Nessun segnale recente. Controlla **Ultimo accesso** e la connettività del servizio |
| ❌ **Non installato** | WatchDog non si è mai connesso |

**Errori di heartbeat:**

* `Heartbeat failed - invalid API key` → La chiave API non è valida
* `Heartbeat failed: 401` → Autenticazione non riuscita
* `Heartbeat failed: 5xx` → Problema del server

---

## 8. Problemi Comuni e Soluzioni

### Problema: WatchDog non importa i file

1. Controlla se il servizio è in esecuzione: `services.msc` → WatchDog
2. Controlla i log: **Impostazioni → WatchDog → Registri**
3. Controlla i permessi delle cartelle per l'account di servizio di WatchDog
4. Testa la connessione API: `WatchDog.exe debug` nel CMD
5. Verifica che il tipo di file sia PDF

### Problema: L'esportazione non funziona

1. Esiste una configurazione di esportazione con il tipo di documento corretto?
2. Il tipo di documento corrisponde tra il documento e la configurazione?
3. Il template XSLT è collegato (per l'esportazione in cartella)?
4. La cartella di esportazione è scrivibile dall'account di servizio?
5. Per le esportazioni Infor: le credenziali ION sono configurate correttamente?

### Problema: La configurazione è disabilitata

1. Il percorso della cartella esiste?
2. Permessi per `NT AUTHORITY\LOCAL SERVICE` o per l'account di servizio?
3. L'unità di rete è raggiungibile? (Controlla i percorsi UNC)
4. WatchDog si riattiverà automaticamente quando le cartelle saranno nuovamente disponibili

### Problema: La trasformazione XSLT non riesce

1. Il modello XSLT è valido? Apri **Modelli XSLT** e verifica il modello associato all’esportazione.
2. Il template è adatto al tipo di documento?
3. Controlla la struttura XML del documento
4. V3 Folder Export usa una trasformazione lato server — controlla la connettività API

### Problema: L'esportazione REST API non riesce

1. Le credenziali ION OAuth sono configurate nella configurazione di esportazione?
2. L'endpoint API di destinazione è raggiungibile dal server di WatchDog?
3. Controlla che il formato del payload corrisponda alle aspettative dell'API di destinazione
4. Controlla la configurazione della catena di richieste per errori JSONPath

---

## 9. Comandi da Riga di Comando

**Endpoint dell’API e come comunica WatchDog**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part1/v1/it.mp4" %}

**Campi di configurazione e valori di temporizzazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part2/v1/it.mp4" %}

**Versioni, cronologia e conclusione della serie**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part3/v1/it.mp4" %}

```bash
# Configura la connessione API
WatchDog.exe -api YOUR_API_KEY

# Installa il servizio
WatchDog.exe install

# Avvia il servizio
WatchDog.exe start

# Arresta il servizio
WatchDog.exe stop

# Avvia in modalità di debug con output nella console
WatchDog.exe debug

# Disinstalla il servizio
WatchDog.exe remove

# Mostra la versione
WatchDog.exe --version

# Elenca le cartelle monitorate
WatchDog.exe --list-folders

# Aggiungi o rimuovi una cartella monitorata
WatchDog.exe --add-folder "C:\Import\Invoices"
WatchDog.exe --remove-folder "C:\Import\Invoices"

# Controlla lo stato del servizio in Windows
sc query WatchDog
```

---

## 10. File di Log

**Posizione:** `C:\WatchDog\logs\{module}\`

**Formato del log:**
```
INFO  - 2026-03-26 10:00:00 - module_name - Message - function=func_name - line=42
```

**Livello di log:** DEBUG, INFO, WARNING, ERROR

**Log remoti:** WatchDog invia i log anche a DocBits (visualizzabili nella scheda **Registri**) e, facoltativamente, al servizio di logging cloud Logtail.

I codici, i comandi e i percorsi sono riferimenti tecnici da confrontare con il pacchetto effettivo.

**Guide correlate** · [WatchDog](README.md)

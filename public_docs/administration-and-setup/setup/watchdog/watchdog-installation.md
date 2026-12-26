# Installazione di WatchDog

**Prima di iniziare: prerequisiti e cartelle**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part1/v1/it.mp4" %}

**Scaricare, collegare e installare il servizio**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part2/v1/it.mp4" %}

**Avviare, verificare, arrestare e rimuovere**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part3/v1/it.mp4" %}

**Opzioni da riga di comando e autenticazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part4/v1/it.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-installation-it.svg" alt="Sequenza indicativa di installazione: cartelle e download, configurazione API prima dell’installazione del servizio, avvio e verifica. Requisiti e dipendenze dipendono dal pacchetto; il file JSON storico non è un requisito del percorso moderno."><figcaption><p>Sequenza indicativa di installazione: cartelle e download, configurazione API prima dell’installazione del servizio, avvio e verifica. Requisiti e dipendenze dipendono dal pacchetto; il file JSON storico non è un requisito del percorso moderno.</p></figcaption></figure>

> **Consigliato:** Utilizza la configurazione moderna descritta di seguito. Le configurazioni di WatchDog vengono ora create direttamente nell'applicazione DocBits — non sono necessari file di configurazione locali.

## Prerequisiti

* Windows Server o Windows 10/11
* Accesso come amministratore
* Connettività di rete verso l'API di DocBits
* Chiave API di DocBits (disponibile in **Settings → WatchDog → General Tab**)

## Passaggi di Installazione

### 1. Crea le Cartelle Necessarie

Crea una directory principale e le sottocartelle per WatchDog:

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Nota:** Si consiglia di usare percorsi locali. I percorsi di rete UNC (ad es. `\\server\share`) sono supportati, ma per un rilevamento affidabile dei file potrebbe essere necessario un Polling Observer.

### 2. Scarica WatchDog

Scarica `WatchDog.exe` dall'applicazione DocBits:

**Settings → System & Administration → Watchdog → General Tab → Download**

Posiziona il file `WatchDog.exe` scaricato in `C:\WatchDog\`.

### 3. Configura la Connessione API

Apri il **Command Prompt (CMD)** come **Administrator** ed esegui:

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

Questo comando collega WatchDog alla tua organizzazione DocBits e recupera automaticamente le configurazioni.

### 4. Installa come Servizio Windows

```powershell
WatchDog.exe install
```

### 5. Avvia il Servizio

```powershell
WatchDog.exe start
```

### 6. Crea le Configurazioni in DocBits

Vai a **Settings → System & Administration → Watchdog → Configurations Tab** in DocBits:

* Fai clic su **New Import Configuration** per impostare le cartelle da monitorare
* Fai clic su **New Export Configuration** per impostare le destinazioni di esportazione

> **Importante:** Le configurazioni di esportazione richiedono un **tipo di documento**. Tutte le configurazioni sono gestite centralmente in DocBits, non in file di configurazione locali.

### 7. Imposta l'Avvio Automatico

1. Apri **Services** (`Win + R` → `services.msc`)
2. Trova **WatchDog** nell'elenco dei servizi
3. Fai doppio clic per aprirne le proprietà
4. Imposta **Startup Type** su **Automatic (Delayed Start)**
5. Fai clic su **OK**

## Verifica dell'Installazione

Dopo l'installazione, controlla lo stato di WatchDog in DocBits:

**Settings → WatchDog → General Tab**

<figure><img src="../../../.gitbook/assets/native-watchdog-general-safe-it-20261023.png" alt="Scheda Generale di WatchDog nello stato esistente FUORI LINEA. Chiave API, comandi specifici dell’account e percorso di installazione sono nascosti. La versione proposta per il download non dimostra la versione installata o in esecuzione. Nessun comando o servizio è stato avviato."><figcaption><p>Scheda Generale di WatchDog nello stato esistente FUORI LINEA. Chiave API, comandi specifici dell’account e percorso di installazione sono nascosti. La versione proposta per il download non dimostra la versione installata o in esecuzione. Nessun comando o servizio è stato avviato.</p></figcaption></figure>

* ✅ **Online** — WatchDog è connesso e invia heartbeat
* La versione, l'ultimo riavvio e le informazioni di sistema dovrebbero essere visibili

## Riferimento dei Comandi

| Comando | Descrizione |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configura l'API Key |
| `WatchDog.exe install` | Installa come servizio Windows |
| `WatchDog.exe start` | Avvia il servizio |
| `WatchDog.exe stop` | Arresta il servizio |
| `WatchDog.exe debug` | Esegue in modalità console (per la risoluzione dei problemi) |
| `WatchDog.exe remove` | Disinstalla il servizio |
| `WatchDog.exe --version` | Mostra la versione corrente |
| `WatchDog.exe --list-folders` | Elenca le cartelle monitorate configurate |
| `WatchDog.exe --add-folder PATH` | Aggiunge una cartella monitorata |
| `WatchDog.exe --remove-folder PATH` | Rimuove una cartella monitorata |

---

## Legacy: Configurazione V1 (Obsoleta)

Il seguente metodo di configurazione V1 con file di configurazione locali è **obsoleto**. Utilizza invece la configurazione moderna basata su API descritta sopra.

<details>
<summary>Configurazione V1 (clicca per espandere)</summary>

### Configurazione di WatchDog in DocBits (V1)

1. **Accedi alle impostazioni di WatchDog**
   * Vai a **Settings → System & Administration → Watchdog**
2. **Impostazioni delle cartelle**
   * Definisci i percorsi: `C:/WatchDog/Read` e `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="Impostazioni delle cartelle di WatchDog"><figcaption></figcaption></figure>

3. **Impostazioni generali**
   * Seleziona i tipi di documento, configura la destinazione di esportazione

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="Impostazioni generali di WatchDog"><figcaption></figcaption></figure>

4. **Configurazioni di esportazione**
   * Mostra le esportazioni configurate per l'elaborazione on-premise

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="Configurazioni di esportazione di WatchDog"><figcaption></figcaption></figure>

5. **Scarica la configurazione**
   * Scarica `watchdog-config.json` e inseriscilo in `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="Scarica la configurazione"><figcaption></figcaption></figure>

</details>

**Guide correlate** · [WatchDog](README.md)

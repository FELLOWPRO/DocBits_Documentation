# WatchDog

**1. Cos’è WatchDog e dove viene eseguito**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/it.mp4" %}

**2. Come funziona e in cosa si differenzia dal cloud**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/it.mp4" %}

**3. Il percorso di un documento nel sistema**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/it.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-it.svg" alt="Schema di WatchDog: importazione, elaborazione in DocBits e destinazioni di esportazione secondo la configurazione. Diagramma esplicativo, non prova di un servizio in esecuzione."><figcaption><p>Schema di WatchDog: importazione, elaborazione in DocBits e destinazioni di esportazione secondo la configurazione. Diagramma esplicativo, non prova di un servizio in esecuzione.</p></figcaption></figure>

**WatchDog** è un servizio on-premise basato su Windows che monitora le cartelle locali alla ricerca di documenti in arrivo, li carica nel DocBits Cloud per l'elaborazione ed esporta i documenti completati in cartelle locali o sistemi ERP.

## Funzionalità Principali

* **Monitoraggio automatico delle cartelle** — controlla percorsi locali e percorsi di rete UNC alla ricerca di nuovi PDF
* **Supporto multi-configurazione** — più configurazioni di importazione/esportazione per istanza
* **6 metodi di esportazione** — cartella locale, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Aggiornamento automatico** — aggiornamenti automatici della versione con rollback in caso di errore
* **Gestione remota** — riavvio, aggiornamento e configurazione tramite l'interfaccia di DocBits

## Avvio Rapido

### 1. Scarica WatchDog

Scarica `WatchDog.exe` da **Impostazioni → WatchDog → Generale → Scarica ora** nell'applicazione DocBits.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-it.png" alt="Riquadro Scarica WatchDog con il pulsante Scarica ora"><figcaption><p>L’immagine mostra l’ambiente di prova. Scarica il programma dall’ambiente DocBits della tua organizzazione.</p></figcaption></figure>

### 2. Configura la chiave API <a href="#id-2.-configura-tramite-api-key" id="id-2.-configura-tramite-api-key"></a>

Apri il **Prompt dei comandi** come **amministratore** ed esegui:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> **Nota:** La chiave API è disponibile nelle impostazioni di DocBits, nella scheda Generale di WatchDog. Collega WatchDog alla tua organizzazione DocBits.

### 3. Installa come Servizio Windows

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Crea le Configurazioni in DocBits

Tutte le configurazioni di importazione ed esportazione vengono create direttamente nell'**applicazione DocBits**:

**Impostazioni → WatchDog → Configurazioni**

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-it.png" alt="Scheda Configurazioni con i pulsanti per creare importazioni ed esportazioni"><figcaption><p>Controlla il tipo di documento, la sotto-organizzazione e lo stato della regola.</p></figcaption></figure>

* Seleziona **Nuova configurazione di importazione** per scegliere la cartella da monitorare e il tipo di documento.
* Seleziona **Nuova configurazione di esportazione** per scegliere la destinazione, il metodo e, se necessario, un modello XSLT.

> **Importante:** Le configurazioni di esportazione richiedono un **tipo di documento** (`doc_type`). Le configurazioni senza tipo di documento verranno rifiutate.

### 5. Avvio Automatico (Facoltativo)

Per avviare WatchDog automaticamente all'avvio del sistema:

1. Apri **Servizi** (`Win + R` → `services.msc`)
2. Trova **WatchDog** nell'elenco
3. Imposta **Tipo di avvio** su **Automatico (avvio ritardato)**

<figure><img src="../../../.gitbook/assets/watchdog-route-1164-it.svg" alt="Il file è già arrivato?"><figcaption><p>Per evitare duplicati, confronta i registri e il contenuto della cartella prima di ripetere l’esportazione.</p></figcaption></figure>

## Riferimento dei Comandi

| Comando | Descrizione |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configura la chiave API e si connette a DocBits |
| `WatchDog.exe install` | Installa come servizio Windows |
| `WatchDog.exe start` | Avvia il servizio |
| `WatchDog.exe stop` | Arresta il servizio |
| `WatchDog.exe debug` | Esegue in modalità console per la risoluzione dei problemi |
| `WatchDog.exe --version` | Mostra la versione corrente |
| `WatchDog.exe --list-folders` | Elenca le cartelle monitorate configurate |
| `WatchDog.exe remove` | Disinstalla il servizio |

## Ulteriori Risorse

* [Installazione di WatchDog](watchdog-installation.md)
* [Configurazione di WatchDog](watchdog-v2-configuration.md)
* [FAQ per Amministratori di WatchDog](watchdog-admin-faq.md)

I comandi e i metodi disponibili dipendono dal pacchetto installato. Verifica la versione e la guida del pacchetto prima di eseguire i comandi.

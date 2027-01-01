# Configurazione di WatchDog

**Vecchia configurazione V2 e configurazione V3 attuale**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/it.mp4" %}

**Importare un file V2 e creare una configurazione di importazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/it.mp4" %}

**Mappatura BOD, sovrapposizioni e impostazioni di esportazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/it.mp4" %}

**Come WatchDog recupera e ricarica la configurazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/it.mp4" %}

Apri **Impostazioni** e cerca **WatchDog**. Per controllare la connessione, apri **Generale**. Per scegliere le cartelle di importazione o la destinazione dei file, apri **Configurazioni**.

<figure><img src="../../../.gitbook/assets/watchdog-tabs-1164-it.svg" alt="Le quattro schede di WatchDog"><figcaption><p>Le quattro schede di WatchDog in DocBits.</p></figcaption></figure>

## 1. Generale

**L’idea, la scheda Generale e i comandi**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/it.mp4" %}

**Riavvio, aggiornamento e come viaggiano i comandi**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/it.mp4" %}

**Regole di sicurezza, file di riavvio e registro di controllo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/it.mp4" %}

**Da dove arrivano gli aggiornamenti e il canale di rilascio**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part1/v1/it.mp4" %}

**Aggiornamenti automatici e manuali, passo per passo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part2/v1/it.mp4" %}

**Controllo dello stato, rollback e dopo l’aggiornamento**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part3/v1/it.mp4" %}

Controlla **Ultimo accesso** e **Versione corrente** per sapere quando il servizio ha contattato DocBits e quale versione è in uso. Il riquadro **Scarica WatchDog** mostra invece la versione disponibile per il download.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-it.png" alt="Stato del servizio WatchDog con ultimo accesso, versione e risorse disponibili"><figcaption><p>In linea indica che il servizio comunica con DocBits. Per controllare l’esito di una singola esportazione, apri Registri.</p></figcaption></figure>

Per una nuova installazione, fai clic su **Scarica ora** e segui la [guida all’installazione](watchdog-installation.md).

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-it.png" alt="Riquadro Scarica WatchDog con il pulsante Scarica ora"><figcaption><p>L’immagine mostra l’ambiente di prova. Scarica il programma dall’ambiente DocBits della tua organizzazione.</p></figcaption></figure>

Sostituisci `YOUR_API_KEY` con la chiave API della tua organizzazione ed esegui il comando dalla cartella del programma.

```powershell
WatchDog.exe -api YOUR_API_KEY
```

Non condividere la chiave API. Controlla le opzioni di aggiornamento automatico disponibili nella tua versione.

## 2. Configurazioni

Individua la regola per tipo di documento e sotto-organizzazione. Controlla lo stato della regola e, per l’esportazione, il campo `doc_type`, il metodo, la destinazione, l’ordine di esecuzione e le eventuali trasformazioni.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-it.png" alt="Scheda Configurazioni con i pulsanti per creare importazioni ed esportazioni"><figcaption><p>Controlla il tipo di documento, la sotto-organizzazione e lo stato della regola.</p></figcaption></figure>

### Importazione

**Impostare un’importazione e come WatchDog nota i file**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/it.mp4" %}

**File completi, nuovi tentativi e tipi di file**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/it.mp4" %}

**File Infor BOD e dove finiscono i file dopo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/it.mp4" %}

**Controlli delle cartelle e riepilogo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/it.mp4" %}

Seleziona **Nuova configurazione di importazione** e scegli la voce omonima nel menu. Seleziona la sotto-organizzazione e il tipo di documento. In **Percorso della cartella di controllo**, indica dove cercare i nuovi file. In **Percorso della cartella di successo**, indica dove spostarli dopo l’importazione.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-it.png" alt="Configurazione di importazione con i percorsi della cartella monitorata e della cartella di destinazione" width="600"><figcaption><p>WatchDog legge i file dalla cartella monitorata. Se specifichi una cartella per i file importati, li sposta lì dopo il caricamento.</p></figcaption></figure>

### Esportazione

**Nozioni di base sull’esportazione: trovare il lavoro e abbinare le configurazioni**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/it.mp4" %}

**Esportazioni su cartella e su Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/it.mp4" %}

**Esportazioni GLS840MI e REST API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/it.mp4" %}

**Stato dell’esportazione e riepilogo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/it.mp4" %}

Seleziona **Nuova configurazione di esportazione**. Scegli il tipo di documento e il metodo. A seconda del pacchetto puoi esportare in una cartella o usare Infor IDM, Infor BOD, ION API, GLS840MI o REST API. Per trasformare il file XML, associa un modello XSLT e verifica il risultato con un documento di prova.

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-it.png" alt="Configurazione di esportazione con il percorso Esportazione XML e l’opzione Esporta PDF"><figcaption><p>In questa versione la voce Cane da guardia nel campo Esportazione indica WatchDog. Inserisci il percorso in Esportazione XML e attiva Esporta PDF se vuoi ricevere anche il PDF.</p></figcaption></figure>

Configura le regole in DocBits. Il download manuale di `watchdog-config.json` riguarda la versione storica V1. La separazione tramite codici a barre e l’automazione dell’operatore dipendono dal pacchetto e dal processo.

## 3. Registri

**Heartbeat e stato del servizio in Generale**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/it.mp4" %}

**Log locali e cosa viene inviato a DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/it.mp4" %}

**Rilevamento dei crash, avvisi e la scheda Registri**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/it.mp4" %}

Inserisci l’ID del documento in **Cerca nei registri**. Imposta **Intervallo di tempo** e, se necessario, **Livello di registro**. Cerca l’inizio dell’operazione e l’esito per lo stesso ID. Se non trovi eventi, amplia l’intervallo di ricerca.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-it.png" alt="Scheda Registri con il campo di ricerca e i filtri per livello e intervallo di tempo"><figcaption><p>Cerca l’ID del documento e confronta l’evento di inizio con il risultato della stessa operazione.</p></figcaption></figure>

Per un’importazione, confronta `FILE_IMPORT_STARTED` con `FILE_IMPORT_COMPLETED` o `FILE_IMPORT_FAILED`. Per un’esportazione, cerca `EXPORT_STARTED`, poi `EXPORT_COMPLETED` o `EXPORT_FAILED`.

Altri eventi utili sono `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED` e `SERVICE_RESTART_COMPLETED`. Per interpretare gli errori, consulta le [FAQ di WatchDog](watchdog-admin-faq.md).

## 4. Modelli XSLT

**Cos’è un modello, creazione e convalida**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/it.mp4" %}

**Analisi dei campi, sicurezza e input del modello**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/it.mp4" %}

**Assegnare i modelli, processo all’esportazione e API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/it.mp4" %}

Fai clic su **Nuovo modello** per definire come trasformare il file XML. Scegli il tipo di documento e verifica il risultato prima di associare il modello alla configurazione di esportazione.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-it.png" alt="Scheda Modelli XSLT con il pulsante Nuovo modello"><figcaption><p>Seleziona Nuovo modello, poi Crea nuovo modello per aprire l’editor.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-it.png" alt="Editor XSLT con nome del modello, tipo di documento e contenuto della trasformazione"><figcaption><p>In Convalida contro scegli il tipo di documento da usare per la verifica. Inserisci il contenuto del modello e fai clic su Convalida XSLT.</p></figcaption></figure>

Prova l’esportazione con un documento di esempio. In **Registri**, verifica l’esito per lo stesso ID e controlla che il file ricevuto abbia la struttura XML prevista.

**Guide correlate** · [WatchDog](README.md)

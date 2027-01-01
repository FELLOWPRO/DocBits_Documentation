# Installazione di WatchDog

**Prima di iniziare: prerequisiti e cartelle**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part1/v1/it.mp4" %}

**Scaricare, collegare e installare il servizio**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part2/v1/it.mp4" %}

**Avviare, verificare, arrestare e rimuovere**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part3/v1/it.mp4" %}

**Opzioni da riga di comando e autenticazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part4/v1/it.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-setup-1164-it.svg" alt="Installare WatchDog in Windows"><figcaption><p>Passaggi per installare il servizio e controllare la connessione con DocBits.</p></figcaption></figure>

> **Consigliato:** Utilizza la configurazione moderna descritta di seguito. Le configurazioni di WatchDog vengono ora create direttamente nell'applicazione DocBits — non sono necessari file di configurazione locali.

## Prerequisiti

* Windows Server o Windows 10/11
* Accesso come amministratore
* Connettività di rete verso l'API di DocBits
* Chiave API di DocBits (disponibile in **Impostazioni → WatchDog → Generale**)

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

**Impostazioni → WatchDog → Generale → Scarica ora**

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-it.png" alt="Riquadro Scarica WatchDog con il pulsante Scarica ora"><figcaption><p>L’immagine mostra l’ambiente di prova. Scarica il programma dall’ambiente DocBits della tua organizzazione.</p></figcaption></figure>

Posiziona il file `WatchDog.exe` scaricato in `C:\WatchDog\`.

### 3. Configura la Connessione API

Apri il **Prompt dei comandi** come **amministratore** ed esegui:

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

Vai a **Impostazioni → WatchDog → Configurazioni** in DocBits:

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-it.png" alt="Scheda Configurazioni con i pulsanti per creare importazioni ed esportazioni"><figcaption><p>Controlla il tipo di documento, la sotto-organizzazione e lo stato della regola.</p></figcaption></figure>

* Fai clic su **Nuova configurazione di importazione** per impostare le cartelle da monitorare
* Fai clic su **Nuova configurazione di esportazione** per impostare le destinazioni di esportazione

> **Importante:** Le configurazioni di esportazione richiedono un **tipo di documento**. Tutte le configurazioni sono gestite centralmente in DocBits, non in file di configurazione locali.

### 7. Imposta l'Avvio Automatico

1. Apri **Servizi** (`Win + R` → `services.msc`)
2. Trova **WatchDog** nell'elenco dei servizi
3. Fai doppio clic per aprirne le proprietà
4. Imposta **Tipo di avvio** su **Automatico (avvio ritardato)**
5. Fai clic su **OK**

## Verifica dell'Installazione

Dopo l'installazione, controlla lo stato di WatchDog in DocBits:

**Impostazioni → WatchDog → Generale**

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-it.png" alt="Stato del servizio WatchDog con ultimo accesso, versione e risorse disponibili"><figcaption><p>In linea indica che il servizio comunica con DocBits. Per controllare l’esito di una singola esportazione, apri Registri.</p></figcaption></figure>

* ✅ **In linea** — WatchDog è connesso e invia heartbeat
* Confronta **Versione corrente** e **Ultimo accesso**. Segui la [guida alla configurazione](watchdog-v2-configuration.md) e importa un documento di prova. In caso di errore, consulta le [FAQ di WatchDog](watchdog-admin-faq.md).

## Riferimento dei Comandi

| Comando | Descrizione |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configura la chiave API |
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

Le quattro immagini seguenti mostrano la vecchia interfaccia in inglese. Per installare la versione attuale, segui la procedura sopra.

### Configurazione di WatchDog in DocBits (V1)

1. **Accedi alle impostazioni di WatchDog**
   * Vai a **Impostazioni → Sistema e amministrazione → WatchDog**
2. **Impostazioni delle cartelle**
   * Definisci i percorsi: `C:/WatchDog/Read` e `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="V1 · Cartelle di ingresso e di destinazione"><figcaption><p>Cartelle di ingresso e di destinazione (immagine di archivio della versione 1 in inglese).</p></figcaption></figure>

3. **Impostazioni generali**
   * Seleziona i tipi di documento, configura la destinazione di esportazione

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="V1 · Tipi di documento e destinazione"><figcaption><p>Tipi di documento e destinazione (immagine di archivio della versione 1 in inglese).</p></figcaption></figure>

4. **Configurazioni di esportazione**
   * Mostra le esportazioni configurate per l'elaborazione on-premise

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="V1 · Configurazioni di esportazione"><figcaption><p>Configurazioni di esportazione (immagine di archivio della versione 1 in inglese).</p></figcaption></figure>

5. **Scarica la configurazione**
   * Scarica `watchdog-config.json` e inseriscilo in `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="V1 · Download del file di configurazione"><figcaption><p>Download del file di configurazione (immagine di archivio della versione 1 in inglese).</p></figcaption></figure>

</details>

**Guide correlate** · [WatchDog](README.md)

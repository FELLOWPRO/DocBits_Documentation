# Configurazione di WatchDog

**Vecchia configurazione V2 e configurazione V3 attuale**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/it.mp4" %}

**Importare un file V2 e creare una configurazione di importazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/it.mp4" %}

**Mappatura BOD, sovrapposizioni e impostazioni di esportazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/it.mp4" %}

**Come WatchDog recupera e ricarica la configurazione**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/it.mp4" %}

Apri **Impostazioni → Sistema e amministrazione → Watchdog**. Nella versione illustrata le schede effettive sono **Generale**, **Configurazioni**, **Registri** e **Modelli XSLT**. Lo stato è mostrato in Generale; non è una quinta scheda autonoma.

<figure><img src="../../../.gitbook/assets/watchdog-configuration-it.svg" alt="Ruoli delle quattro schede attuali: Generale, Configurazioni, Registri e Modelli XSLT. OpenSearch riguarda i registri; la procedura di esportazione riguarda Configurazioni. Diagramma esplicativo, non schermata del prodotto."><figcaption><p>Ruoli delle quattro schede attuali: Generale, Configurazioni, Registri e Modelli XSLT. OpenSearch riguarda i registri; la procedura di esportazione riguarda Configurazioni. Diagramma esplicativo, non schermata del prodotto.</p></figcaption></figure>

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

Esamina istruzioni, download, stato del servizio e opzioni di aggiornamento disponibili. La versione di download e la versione installata sono informazioni diverse. Non dedurre che il servizio sia attivo dalla presenza del pulsante di download.

<figure><img src="../../../.gitbook/assets/native-watchdog-general-safe-it-20261023.png" alt="Scheda Generale di WatchDog nello stato esistente FUORI LINEA. Chiave API, comandi specifici dell’account e percorso di installazione sono nascosti. La versione proposta per il download non dimostra la versione installata o in esecuzione. Nessun comando o servizio è stato avviato."><figcaption><p>Scheda Generale di WatchDog nello stato esistente FUORI LINEA. Chiave API, comandi specifici dell’account e percorso di installazione sono nascosti. La versione proposta per il download non dimostra la versione installata o in esecuzione. Nessun comando o servizio è stato avviato.</p></figcaption></figure>

Per collegare il pacchetto all’organizzazione, segui le istruzioni della tua versione. Il comando documentato è:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

Proteggi la chiave API e verifica la configurazione prima dell’esecuzione. Le opzioni di pianificazione degli aggiornamenti dipendono dalla versione; l’immagine non dimostra intervalli universali o un aggiornamento riuscito.

## 2. Configurazioni

Le configurazioni di importazione definiscono cartella monitorata, cartella di successo, tipo di documento ed eventuale sub-organizzazione. Quelle di esportazione definiscono tipo di documento (`doc_type`), metodo, destinazione, ordine di esecuzione e trasformazioni pertinenti. Verifica i campi obbligatori nella versione installata.

<figure><img src="../../../.gitbook/assets/native-watchdog-configurations-it-20261023.png" alt="Scheda Configurazioni con sezioni e contatori esistenti. I valori delle righe sono mascherati mantenendo la struttura; gli elenchi non sono vuoti. Nessuna configurazione è stata creata, copiata o modificata."><figcaption><p>Scheda Configurazioni con sezioni e contatori esistenti. I valori delle righe sono mascherati mantenendo la struttura; gli elenchi non sono vuoti. Nessuna configurazione è stata creata, copiata o modificata.</p></figcaption></figure>

### Importazione

**Impostare un’importazione e come WatchDog nota i file**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/it.mp4" %}

**File completi, nuovi tentativi e tipi di file**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/it.mp4" %}

**File Infor BOD e dove finiscono i file dopo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/it.mp4" %}

**Controlli delle cartelle e riepilogo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/it.mp4" %}

Apri la creazione di una configurazione di importazione e identifica cartelle, tipo e ambito. Non confondere l’invio di una configurazione con l’importazione di un documento.

<figure><img src="../../../.gitbook/assets/native-watchdog-import-dialog-it-20261023.png" alt="Modulo di importazione vuoto. Nuova configurazione Importazione e Importa configurazione sono etichette poco chiare della versione illustrata; l’acronimo BOD è corretto. Nessun campo è stato compilato e nessuna configurazione è stata salvata."><figcaption><p>Modulo di importazione vuoto. Nuova configurazione Importazione e Importa configurazione sono etichette poco chiare della versione illustrata; l’acronimo BOD è corretto. Nessun campo è stato compilato e nessuna configurazione è stata salvata.</p></figcaption></figure>

### Esportazione

**Nozioni di base sull’esportazione: trovare il lavoro e abbinare le configurazioni**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/it.mp4" %}

**Esportazioni su cartella e su Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/it.mp4" %}

**Esportazioni GLS840MI e REST API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/it.mp4" %}

**Stato dell’esportazione e riepilogo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/it.mp4" %}

Seleziona il tipo di documento e il metodo previsto dalla tua integrazione. Secondo il pacchetto possono essere disponibili cartella locale, Infor IDM, Infor BOD, ION API, GLS840MI e REST API. La disponibilità di un metodo non garantisce connettività o accettazione nel sistema destinatario. Per l’esportazione XML associa il modello XSLT pertinente e verifica il risultato su un campione autorizzato.

<figure><img src="../../../.gitbook/assets/native-watchdog-export-draft-it-20261023.png" alt="Primo passaggio della creazione di una configurazione di esportazione, senza dati salvati. È una bozza vuota, non una configurazione funzionante né una prova di esportazione."><figcaption><p>Primo passaggio della creazione di una configurazione di esportazione, senza dati salvati. È una bozza vuota, non una configurazione funzionante né una prova di esportazione.</p></figcaption></figure>

Il percorso moderno usa le configurazioni gestite in DocBits; il download manuale di `watchdog-config.json` appartiene al percorso storico V1, non è un prerequisito universale. Eventuali opzioni di divisione tramite codici a barre o automazione dell’Operatore richiedono una verifica specifica del pacchetto e del processo.

## 3. Registri

**Heartbeat e la scheda di stato**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/it.mp4" %}

**Log locali e cosa viene inviato a DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/it.mp4" %}

**Rilevamento dei crash, avvisi e la scheda Registri**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/it.mp4" %}

Consulta gli eventi disponibili e il periodo selezionato. OpenSearch è il contesto di ricerca dei registri; non è una configurazione di esportazione. Un filtro temporale non certifica la conservazione completa degli eventi.

<figure><img src="../../../.gitbook/assets/native-watchdog-logs-it-20261023.png" alt="Scheda Registri con il periodo selezionato Ultime 48 ore. È un filtro della vista, non una promessa sulla conservazione o sulla frequenza universale degli eventi. Nessun risultato dimostra da solo lo stato del servizio."><figcaption><p>Scheda Registri con il periodo selezionato Ultime 48 ore. È un filtro della vista, non una promessa sulla conservazione o sulla frequenza universale degli eventi. Nessun risultato dimostra da solo lo stato del servizio.</p></figcaption></figure>

Gli identificatori tecnici comprendono `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED` e `SERVICE_RESTART_COMPLETED`. Verifica presenza, timestamp ed esito nel processo reale; l’elenco non dimostra che tutti gli eventi siano stati prodotti durante questa verifica.

## 4. Modelli XSLT

**Cos’è un modello, creazione e convalida**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/it.mp4" %}

**Analisi dei campi, sicurezza e input del modello**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/it.mp4" %}

**Assegnare i modelli, processo all’esportazione e API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/it.mp4" %}

Gestisci i modelli di trasformazione usati dalle esportazioni. Identifica modello, XML in ingresso e configurazione associata. Se la versione offre una validazione, esamina anche il risultato con un campione rappresentativo; la sola presenza dell’editor non dimostra una trasformazione valida.

<figure><img src="../../../.gitbook/assets/native-watchdog-templates-it-20261023.png" alt="Scheda Modelli XSLT con l’elenco esistente e valori privati mascherati. Nessun modello è stato creato, modificato o eliminato."><figcaption><p>Scheda Modelli XSLT con l’elenco esistente e valori privati mascherati. Nessun modello è stato creato, modificato o eliminato.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/native-watchdog-xslt-new-dialog-it-20261023.png" alt="Editor XSLT vuoto con Nome del modello e Contenuto XSLT. I nomi configurati visibili sullo sfondo sono mascherati. Nessun contenuto, modello o risultato di validazione è stato salvato."><figcaption><p>Editor XSLT vuoto con Nome del modello e Contenuto XSLT. I nomi configurati visibili sullo sfondo sono mascherati. Nessun contenuto, modello o risultato di validazione è stato salvato.</p></figcaption></figure>

La verifica ha aperto viste e moduli vuoti e li ha chiusi senza salvataggi. Non ha eseguito importazioni, esportazioni, aggiornamenti o riavvii del servizio.

**Guide correlate** · [WatchDog](README.md)

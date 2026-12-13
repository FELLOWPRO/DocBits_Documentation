# Infrastruttura

La pagina **Infrastructure** offre agli amministratori una vista di sola lettura di dove viene eseguita ogni parte della piattaforma (EU o US), di come un documento attraversa DocBits e se l'elaborazione è in salute. Nulla in questa pagina si configura qui; le uniche azioni sono i collegamenti alle pagine in cui si modifica qualcosa (**Activate**, **Edit**) e i pulsanti **Refresh** o **Retry**.

> **Access:** Infrastructure è una pagina riservata agli amministratori. Aprire **Impostazioni → Organizzazione e accesso → Infrastruttura**.

La pagina ha sei schede. **Document flow** si apre per impostazione predefinita. Ogni scheda può essere aperta direttamente tramite un collegamento, così altre pagine delle impostazioni possono indirizzarti nel punto giusto.

| Tab | Answers |
|-----|---------|
| **Document flow** | Come viaggia un documento attraverso DocBits e quali passaggi opzionali sono attivi per la tua organizzazione? |
| **Import channels** | Quali cartelle FTP e caselle e-mail alimentano di documenti la tua organizzazione? |
| **Search index** | L'indice di ricerca è attivo e quanti dei tuoi documenti sono indicizzati? |
| **Architecture** | Dove viene eseguito ogni componente e quelli critici sono in salute? (In precedenza chiamata **Topology**.) |
| **Processing** | Le fasi di elaborazione dei documenti sono in esecuzione e il lavoro si sta accumulando? |
| **Scheduled Tasks** | Le attività in background ricorrenti vengono avviate secondo la pianificazione? |

## Document flow

La scheda **Document flow** mostra un diagramma statico del percorso che un documento compie. Non è animato.

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207-it.png" alt="Diagramma del flusso dei documenti da Casella di posta elettronica, cartella FTP e Caricamento via web attraverso API, OCR, Estrazione, Corrispondenza PO, Contabilità auto ed Esportazione, con la barra Archivi di dati"><figcaption><p>La scheda Flusso dei documenti.</p></figcaption></figure>

* **Ingresso:** **Email inbox**, **FTP folder** e **Web upload**. Email e FTP mostrano un contatore come "2 of 3 active" oppure "not set up", più un badge di regione; facendo clic su di essi si apre **Import channels**. Web upload è sempre attivo.
* **Fasi:** API, OCR, Extraction, PO Matching, Auto Accounting ed Export.
* **Archivi dati:** una barra sottostante mostra **Database** e **File storage**.

PO Matching e Auto Accounting sono opzionali. Ciascuna porta un chip **Active** o **Inactive**. Una fase inattiva è in grigio e offre un collegamento **Activate**: per PO Matching porta a **Document Types**, per Auto Accounting alle impostazioni del modulo **Order & Finance**.

## Import channels

La scheda **Import channels** elenca le sorgenti che alimentano la tua organizzazione. Usa l'interruttore in alto per mostrare **FTP folder** oppure **Email inbox**. Il pulsante **Edit** apre le impostazioni di importazione, dove le modifichi.

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207-it.png" alt="Scheda Canali di importazione con l'interruttore cartella FTP, il banner della regione e una sorgente inattiva"><figcaption><p>La scheda Canali di importazione con le cartelle FTP.</p></figcaption></figure>

* **FTP folder:** un banner di regione mostra se la destinazione FTP viene eseguita nella regione della tua organizzazione e ne indica l'host. Sotto, ogni sorgente mostra il tipo e l'URL del server, un chip **Active** o **Inactive**, la directory di importazione, la directory di archivio, se le sottocartelle sono incluse e un'eventuale regione forzata, se impostata. Le credenziali non vengono mai mostrate.
* **Email inbox:** ogni casella mostra il proprio indirizzo, il protocollo, la cartella, se si tratta di una casella condivisa e un chip **Active** o **Inactive**.

Se non è configurato nulla, la scheda lo indica. Se il caricamento non riesce, usa **Retry**.

## Search index

La scheda **Search index** mostra fino a che punto i tuoi documenti sono indicizzati per la ricerca.

* Se il modulo di ricerca full-text è disattivato, un banner indica che non è attivo e offre **Activate**, che porta alle impostazioni del modulo **Dashboards & Analytics**.
* Altrimenti la scheda mostra il percorso dal database all'indice di ricerca con i badge di regione e tre barre di copertura: **slim**, **text** e **vector**. Ogni barra confronta i documenti indicizzati con i documenti nel database e mostra una percentuale. La barra vector riporta **off** quando la ricerca vettoriale non è abilitata per la tua organizzazione.
* Compare un suggerimento quando database e indice di ricerca vengono eseguiti in regioni diverse. Usa **Retry** se il caricamento non riesce.

## Architecture

La scheda **Architecture** rappresenta la piattaforma come corsie di schede dei componenti: Edge / Web, Core API, Import, Background Services, Modules, Data e Authentication. Le frecce mostrano le connessioni tra le schede. Non c'è un interruttore di vista né un comando live o di riproduzione; il diagramma è un'istantanea acquisita quando apri la scheda.

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207-it.png" alt="Scheda Architettura con le corsie dei componenti, i badge di regione e i punti di stato"><figcaption><p>La scheda Architettura.</p></figcaption></figure>

Un banner sopra il diagramma riassume il controllo delle regioni:

* **Green**: tutti i componenti vengono eseguiti nella regione della propria organizzazione e il banner ne indica il nome (per esempio **EU**). Non viene mostrato finché è presente un avviso.
* **Red**: un componente critico viene eseguito fuori dalla regione della propria organizzazione ("A component is in the WRONG region").
* **Amber**: **Cross-region (non-blocking)** indica componenti non critici che si trovano in un'altra regione. Si tratta di una differenza di regione, non di un guasto.

Ogni scheda mostra il nome del componente e un badge di regione, con l'host in un tooltip. I componenti critici (Database, Cache/Queue e Search Store) mostrano anche un punto di stato: verde con la latenza in millisecondi quando il componente risponde, rosso quando non risponde.

| Badge | Meaning |
|-------|---------|
| **EU ✓** / **US ✓** | Il componente viene eseguito nella regione della propria organizzazione. |
| **SHARED** | Un componente globale come la CDN, senza una singola regione. È previsto. |
| **EU ⓘ** / **US ⓘ** | Il componente viene eseguito in un'altra regione ed è segnalato come avviso. |
| **EU ⚠** / **US ⚠** | Il componente viene eseguito in un'altra regione ed è segnalato come errore. Segnalarlo al supporto. |
| **N/A** | La regione di questo componente non è nota. |

### Moduli opzionali

Le schede di Full-Text Search, DocFlow, Auto-Accounting e DocNet riportano un chip **Active** o **Inactive**. Un modulo inattivo offre **Activate**, che porta alle impostazioni del modulo: **Dashboards & Analytics** per Full-Text Search, **Document Integration** per DocFlow e DocNet e **Order & Finance** per Auto-Accounting. PO Matching compare solo nella scheda **Document flow**.

## Processing

La scheda **Processing** mostra quando è stata eseguita l'ultima volta ciascuna fase di elaborazione dei documenti della propria organizzazione. **Refresh** ricarica i valori.

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207-it.png" alt="Scheda Elaborazione con le fasi di elaborazione, le ultime esecuzioni e i badge di stato"><figcaption><p>La scheda Elaborazione.</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Process** | La fase di elaborazione: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction e PO Match. Una fase è elencata solo quando ha dati. |
| **Last run** | Quanto tempo è passato dall'ultima esecuzione della fase. Passare il mouse sopra per il timestamp esatto. **Never run yet** significa che nessun documento ha ancora raggiunto questa fase. |
| **Status** | Uno o più badge (vedere sotto). |

I badge di stato sono segnali indipendenti e i numeri contano attività:

* Badge rosso **Errors (N)**: `N` attività non sono riuscite in questa fase nelle ultime 24 ore.
* Badge ambra **In progress (N)**: `N` attività sono aperte (in attesa o avviate), indipendentemente dall'età. Sono incluse le attività bloccate da molto tempo, perciò un numero persistentemente alto merita un'analisi.
* Badge verde **OK**: nessun errore nelle ultime 24 ore e nessuna attività aperta.

Poiché errori e attività aperte vengono contati separatamente, una fase può mostrare entrambi i badge contemporaneamente.

## Scheduled Tasks

La scheda **Scheduled Tasks** elenca le attività in background ricorrenti che mantengono DocBits in funzione, per esempio aggiornamenti della cache, avvisi di stato, timeout dei documenti e sincronizzazioni in uscita. Questi job appartengono all'intera istanza di DocBits, non alla tua organizzazione, perciò l'elenco è lo stesso per ogni organizzazione su di essa. **Refresh** ricarica i valori.

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207-it.png" alt="Scheda Attività programmate con l'elenco dei job in background, ultima esecuzione e stato"><figcaption><p>La scheda Attività programmate.</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Task** | Il nome dell'attività pianificata, con i separatori sostituiti da spazi. |
| **Last run** | Quanto tempo è passato dall'ultima esecuzione. Passare il mouse sopra per il timestamp esatto. **Never run yet** significa che non è ancora stata avviata. |
| **Status** | Salute della pianificazione (vedere sotto). |

| Status | Meaning |
|--------|---------|
| **On schedule** (verde) | L'attività viene eseguita all'intervallo previsto. |
| **Delayed** (rosso) | La prossima esecuzione è in ritardo. Analizzarla o segnalarla al supporto. |
| **Unknown** (grigio) | Non è stato possibile determinare lo stato della pianificazione. |

**Guide correlate** · [Flusso del documento](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor Infrastruttura](../../overview-and-basics/infor-infrastructure.md)

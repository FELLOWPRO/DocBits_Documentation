# Dashboard di Analisi

## Panoramica

La Analytics Dashboard mostra quanto tempo i documenti trascorrono in ogni fase, dall'importazione all'esportazione. Puoi identificare i colli di bottiglia, confrontare organizzazioni, tipi di documento e fornitori e confrontare i tuoi risultati con la DocBits Global Average.

Ogni documento attraversa fasi distinte:

**New** (importato) → **Running** (in elaborazione) → **Ready for Validation** (in attesa di revisione da parte dell'utente) → **Pending Approval** (in attesa di approvazione) → **Export** (completato ed esportato)

Il tempo trascorre in ogni fase — la Analytics Dashboard ti dice esattamente **quanto** e **dove** concentrare i tuoi miglioramenti.

### Due tipi di colli di bottiglia

La dashboard ti aiuta a distinguere tra:

* **Colli di bottiglia di sistema** — Quanto tempo DocBits è occupato con l'elaborazione automatica (OCR ed estrazione del testo, classificazione dei documenti, estrazione dei campi, convalida automatica). Ottimizzabili tramite configurazione e risorse di sistema.
* **Colli di bottiglia dell'utente** — Tempo speso in attesa di convalida e approvazione manuale (tempo di attesa in coda, correzione manuale dei dati, revisione e convalida, flussi di approvazione). Ottimizzabili tramite flusso di lavoro e allocazione delle risorse.

## Come attivarla

La Analytics Dashboard è controllata da un'impostazione di modulo. Una volta abilitata, una voce **Analytics Dashboard** appare nella barra laterale a sinistra.

1. Naviga in **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Abilita l'opzione **Analytics Dashboard**.

<mark style="color:red;">**Note**</mark>: La Analytics Dashboard richiede un **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark>: L'accesso alla Analytics Dashboard è limitato agli utenti con diritti di **administrator**.

## Flow Types

Scegli la prospettiva giusta per la tua analisi. Ogni tipo di flusso ti offre una prospettiva diversa sugli stessi dati.

| Flow Type            | Scopo                                          | Domanda chiave                                                      |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Traccia il ciclo di vita del documento dall'importazione all'esportazione | _"Qual è il tempo complessivo dei miei documenti dall'importazione all'esportazione?"_ |
| **Processing**       | Analisi delle prestazioni tecniche dei moduli   | _"Quali fasi di elaborazione sono colli di bottiglia?"_             |
| **User Interaction** | Punti di contatto umani e tempi di attesa       | _"Quanto tempo attendono i documenti per gli utenti?"_              |

Usa l'interruttore **Flow Type** in cima alla dashboard per passare da una prospettiva all'altra.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-it.png" alt="Viste Processing, User Interaction e Status dell'analisi."><figcaption><p>Viste Processing, User Interaction e Status dell'analisi.</p></figcaption></figure>

### Status Flow

Tiene traccia del percorso del documento da **New** a **Exported** — utile per l'analisi del ciclo di vita end-to-end.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-it.png" alt="Vista Status dell'analisi."><figcaption><p>Vista Status dell'analisi.</p></figcaption></figure>

### Processing Flow

Analizza le prestazioni di tutti i **moduli tecnici di elaborazione** (OCR, classificazione, estrazione, convalida) — utile per identificare i colli di bottiglia lato sistema.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-it.png" alt="Vista Processing con le fasi del flusso aggregate."><figcaption><p>Vista Processing con le fasi del flusso aggregate.</p></figcaption></figure>

### User Interaction Flow

Si concentra sui **punti di contatto umani** — tempo di attesa in coda, convalida manuale, revisione e approvazione — utile per identificare i colli di bottiglia di flusso di lavoro e di organico.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-it.png" alt="Vista User Interaction senza dati per i filtri selezionati."><figcaption><p>Vista User Interaction senza dati per i filtri selezionati.</p></figcaption></figure>

## Opzioni di filtro

Puoi combinare più filtri. Grafici, schede e tabelle si aggiornano in tempo reale in base ai filtri attivi.

### Ricerca

Individua immediatamente qualsiasi documento tramite **nome** o **ID univoco**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-it.png" alt="Analisi filtrata con il termine Validation."><figcaption><p>Analisi filtrata con il termine Validation.</p></figcaption></figure>

### Flow Steps

Seleziona fasi specifiche per concentrare la tua analisi. L'attivazione/disattivazione delle fasi ricalcola anche le metriche temporali sugli altri componenti della dashboard.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-it.png" alt="Filtro delle fasi del flusso sopra la dashboard di analisi."><figcaption><p>Filtro delle fasi del flusso sopra la dashboard di analisi.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Confronta le prestazioni tra:

* **Sub-Organizations** — diverse unità aziendali o tenant
* **Document Types** — fatture, ordini di acquisto, bolle di consegna ecc.
* **Suppliers** — per identificare quali fornitori causano i tempi di elaborazione più lunghi
* **Groups** — per confrontare le prestazioni tra gruppi di utenti assegnati (disponibile per i tipi di flusso **Status** e **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-it.png" alt="Filtri di analisi per fasi del flusso, sotto-organizzazione, tipo di documento e fornitore."><figcaption><p>Filtri di analisi per fasi del flusso, sotto-organizzazione, tipo di documento e fornitore.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark>: Il filtro **Group** si applica solo ai documenti **assegnati direttamente a un gruppo**. I documenti assegnati a un singolo utente — anche se tale utente è membro di un gruppo — **non** sono inclusi nei risultati del filtro per gruppo.

### Solo documenti esportati

Attivo per impostazione predefinita — nelle metriche della dashboard vengono considerati solo i documenti che hanno completato l'esportazione.

<mark style="color:red;">**Note**</mark>: La disattivazione di questa opzione può comportare valori medi imprecisi, poiché nei calcoli vengono inclusi anche i documenti non ancora completati.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-it.png" alt="Interruttore Solo documenti esportati nell'analisi."><figcaption><p>Interruttore Solo documenti esportati nell'analisi.</p></figcaption></figure>

### Intervallo di tempo

Analizza qualsiasi periodo da **7 giorni** fino a un **anno intero**, oppure imposta un **intervallo personalizzato** utilizzando il selettore di date.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-it.png" alt="Intervallo di tempo personalizzato nella barra dei filtri di analisi in inglese."><figcaption><p>Intervallo di tempo personalizzato nella barra dei filtri di analisi in inglese.</p></figcaption></figure>

## Schede Flow Steps

Ogni scheda rappresenta una fase del flusso in base al **Flow Type** selezionato. Le schede si adattano alla tua selezione — mostrando le fasi del ciclo di vita per _Status_, i moduli di elaborazione per _Processing_, o i punti di contatto utente per _User Interaction_.

Ogni scheda mostra:

* I tempi **Min, Avg, Max** della fase
* Un confronto tra il **tuo Avg Time** e la **DocBits Global Average** (quando l'interruttore di confronto è attivo)
* Un cerchio di selezione per **includere o escludere** la fase dai calcoli temporali aggregati utilizzati da Average Time Chart, Time Trend Chart e Data Table

Un interruttore **Select All** nell'intestazione consente di includere o escludere tutte le fasi contemporaneamente.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-it.png" alt="Schede delle fasi del flusso con tempi di elaborazione aggregati."><figcaption><p>Schede delle fasi del flusso con tempi di elaborazione aggregati.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Attiva/disattiva fasi"><figcaption></figcaption></figure>

### Compare with Global Average

L'interruttore **Compare with Global Average** controlla se la DocBits Global Average viene mostrata sulle schede e nel grafico. Quando è abilitato, il tempo medio su ciascuna scheda è codificato a colori:

* **Green** — il tuo Avg Time è uguale o inferiore alla Global Average
* **Orange** — il tuo Avg Time è fino al **+25%** sopra la Global Average
* **Red** — il tuo Avg Time è del **+25%** o più sopra la Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-it.png" alt="Tempo di elaborazione medio confrontato con la media globale."><figcaption><p>Tempo di elaborazione medio confrontato con la media globale.</p></figcaption></figure>

## Average Time Chart

Average Time Chart visualizza come il tempo di elaborazione è distribuito tra le fasi del flusso selezionate. Usa il selettore **Group By** per confrontare tra diverse dimensioni:

* **Flow Steps** — vedi quali fasi consumano più tempo
* **Sub-Organization** — identifica le variazioni tra le unità aziendali
* **Document Type** — confronta i tempi di elaborazione tra i tipi di documento
* **Supplier** — scopri quali fornitori hanno i tempi di elaborazione più lunghi
* **Group** — confronta tra gruppi di utenti assegnati (solo per i tipi di flusso Status e User Interaction)

Quando **Compare with Global Average** è abilitato, il grafico mostra anche la DocBits Global Average come riferimento di benchmark.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

La scheda **Top Documents** elenca i singoli documenti corrispondenti al set di filtri attivo, ordinati in base al tempo totale trascorso.

* Interruttore **Sort order** — passa tra **decrescente** (i più lenti per primi) e **crescente** (i più veloci per primi).
* Menu a discesa **Page size** e paginazione — sfoglia il set di risultati.
* **Nascondi / mostra** un documento tramite l'icona dell'occhio accanto ad esso — i documenti nascosti sono esclusi da tutti i calcoli temporali della dashboard.
* **Nascondi / mostra tutti** i documenti nel filtro tramite l'icona dell'occhio nell'intestazione.
* **Fai clic su un documento** (nome file o barra di avanzamento) per copiare il suo Document ID negli appunti.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Tieni traccia delle tendenze delle prestazioni nel tempo e individua le anomalie. Time Trend Chart mostra il **Avg Time** delle fasi del flusso attualmente selezionate e può essere raggruppato per:

* **Flow Steps** — una linea per ogni fase selezionata
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (disponibile per i tipi di flusso **Status** e **User Interaction**)

Ciò rende facile rilevare un picco improvviso per uno specifico fornitore, o un aumento graduale per un determinato tipo di documento, prima che diventi un problema critico.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart raggruppato"><figcaption></figcaption></figure>

## Data Table

Data Table fornisce l'accesso completo a tutti i dati di riga sottostanti per il set di filtri attivo.

* **Trascina le colonne nel pannello Hidden Columns** (a sinistra della tabella) per rimuoverle dalla vista. Le colonne nascoste vengono utilizzate per l'aggregazione — i tempi **Min / Max / Avg** vengono ricalcolati dinamicamente in base alle colonne visibili. Trascina nuovamente un chip nella tabella (o fai clic sull'icona **+**) per ripristinare la colonna.
* **Ordina** facendo clic sulle intestazioni delle colonne e **riordina** le colonne tramite trascinamento.
* **Download CSV** tramite il pulsante nell'intestazione della scheda — vengono esportate solo le colonne attualmente visibili.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-it.png" alt="Tabella dati di analisi con intestazioni di colonna in inglese; i valori dei documenti sono nascosti."><figcaption><p>Tabella dati di analisi con intestazioni di colonna in inglese; i valori dei documenti sono nascosti.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Nascondi colonne per ricalcolare le aggregazioni"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Esporta Data Table come CSV"><figcaption></figcaption></figure>

## Touchless Intelligence

La scheda **Touchless Intelligence** mostra quanti documenti passano attraverso DocBits senza che nessuno li tocchi e perché gli altri si fermano. Vedi [Touchless Intelligence](touchless-intelligence/).

# Metriche delle prestazioni

Quanto tempo passa dalla convalida di una fattura alla sua approvazione? Quanti documenti ha elaborato il servizio di riconoscimento del testo negli ultimi giorni? Il report mostra quanto dura ogni fase e con quale frequenza intervengono i singoli servizi.

<figure><img src="../.gitbook/assets/performance-metrics-business-it-20261231.png" alt="Scheda Business View con il periodo di 30 giorni e i pulsanti Filtro e Cancella"><figcaption><p>Nella scheda Business View si sceglie il periodo di riferimento per confrontare le fasi di elaborazione.</p></figcaption></figure>

## Come aprire il report

Sono necessari i privilegi di amministratore. Il report non ha una voce dedicata nella barra laterale delle impostazioni. Si può accedere in tre modi.

1. Fare clic sulla lente di ingrandimento in fondo alla barra laterale sinistra. Nella [mappa del sito](../end-user-and-partner-section/end-user-section/sitemap.md) cercare le metriche delle prestazioni tra le impostazioni avanzate.
2. Aprire la [ricerca rapida globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) con **Ctrl+K** o **Cmd+K** su Mac. Cercare il report, selezionarlo e premere **Invio**.
3. Aprire `/settings/performance-metrics` nel proprio ambiente DocBits. Anche il vecchio indirizzo `/performance_report` porta al report.

## Come impostare i filtri

| Comando | Funzione |
| --- | --- |
| **Unità di tempo** | Scegliere **Ultimi 7 giorni**, **Ultimi 30 giorni** o **Selezionare l'intervallo di tempo**. Per impostare un intervallo personalizzato, fare clic sull’icona del calendario, selezionare la prima e l’ultima data e confermare con **Ok**. |
| **Microservizio** | Solo nella scheda **Vista IT**. Selezionare un servizio, ad esempio il riconoscimento ottico dei caratteri (OCR). Lasciare il campo vuoto per confrontare tutti i servizi. |
| **Gruppi di tempo (solo per frequenza)** | Solo nella scheda **Vista IT**. Raggruppare i documenti per ora, giorno, settimana o mese. Il raggruppamento riguarda solo il grafico della frequenza. |
| **Filtro** | Fare clic sul pulsante dopo ogni modifica per aggiornare i grafici. |
| **Cancella** | Ripristina i filtri predefiniti. I documenti rimangono invariati. |

## Tempi tra le fasi

La scheda **Business View** (vista aziendale) mostra quanto tempo trascorre tra due fasi del processo. Le durate sono espresse in ore, minuti e secondi.

| Grafico | Come interpretarlo |
| --- | --- |
| Durata media | Confrontare i tempi dalla convalida allo stato pronto, da pronto a convalidato, da convalidato ad approvato, dal secondo livello di approvazione allo stato approvato e infine dall’approvazione al completamento. |
| Durata media delle altre organizzazioni | Confrontare le stesse fasi con quelle delle altre organizzazioni, tenendo conto delle differenze nei percorsi di approvazione. |
| Riepilogo | Il minimo e il massimo mostrano la durata più breve e quella più lunga per ciascuna fase. Un massimo elevato con una media bassa può indicare ritardi isolati. |

## Prestazioni dei servizi

<figure><img src="../.gitbook/assets/performance-metrics-it-it-20261231.png" alt="Scheda Vista IT con i campi Microservizio e Gruppi di tempo (solo per frequenza)"><figcaption><p>Per confrontare i volumi giornalieri nella scheda Vista IT, impostare il raggruppamento su un giorno.</p></figcaption></figure>

Nella scheda **Vista IT** si possono confrontare il riconoscimento del testo, l’estrazione dei dati e l’esportazione.

| Grafico | Come interpretarlo |
| --- | --- |
| Durata media | Tempo medio impiegato da ciascun servizio per elaborare un documento. |
| Frequenza di elaborazione | Numero di documenti elaborati da ciascun servizio in ogni intervallo. Scegliere **1 giorno** per confrontare i giorni del mese. |
| Riepilogo | Confrontare la durata minima e massima per individuare elaborazioni particolarmente lunghe. |

Il menu in alto a destra di ciascun grafico permette di scaricare l’immagine in formato SVG o PNG e i dati in formato CSV.

## Come individuare un ritardo

* Iniziare dalla scheda **Business View**. Se passa molto tempo tra la convalida e l’approvazione, verificare se ci sono documenti in attesa di un controllo manuale.
* Impostare lo stesso periodo nella scheda **Vista IT**. Confrontare la durata dell’OCR e dell’estrazione con il volume elaborato. Un aumento del volume da solo non dimostra un malfunzionamento.
* Se un grafico è vuoto, ampliare il periodo in **Unità di tempo** e fare clic su **Filtro**. Per ripristinare i filtri, usare **Cancella**. Se appare «Not Found», la richiesta non è andata a buon fine. Il tempo di elaborazione resta sconosciuto. Annotare l’ID dell’errore, il periodo e la scheda per l’assistenza.

## Pagine correlate

* [Dashboard di analisi](analytics-dashboard/README.md) per consultare i tempi per documento, fornitore e tipo di documento.
* [Registro attività](settings/log-settings/README.md) per filtrare ed esportare gli eventi.
* [Pagina dei report](report-page.md) per consultare il numero di documenti, i campi modificati e le statistiche di esportazione.

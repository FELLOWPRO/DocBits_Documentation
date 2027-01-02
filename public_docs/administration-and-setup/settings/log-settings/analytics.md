# Analisi

> **La pagina di analisi è cambiata.** L’indirizzo `/settings/analytics` ora apre la scheda **Accesso** in **Attività e audit**. Per esaminare un tentativo non riuscito, consulta [Accessi](../global-settings/groups-users-and-permissions/users/login-analytics.md).

<figure><img src="../../../.gitbook/assets/users-signins-20261207-it.png" alt="Grafico degli accessi giornalieri ed elenco dei tentativi con i relativi esiti"><figcaption><p>Seleziona un intervallo di tempo e filtra l’elenco per esito.</p></figcaption></figure>

**Vista precedente**

Le sezioni seguenti aiutano a interpretare i report precedenti. Gli amministratori potevano analizzare i log, i tentativi di accesso e l’uso delle API. **View Event Logs** consentiva di esaminare i singoli eventi.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-it-20261030-final.png" alt="Pagina di analisi precedente con quattro schede, filtri dei log e quattro indicatori"><figcaption><p>Dati di esempio nella pagina di analisi precedente.</p></figcaption></figure>

## Schede

| Scheda | Descrizione |
|--------|-------------|
| **Logs Analytics** | Distribuzione della gravità dei log, andamento temporale e suddivisione per servizio. |
| **Auth Security** | Eventi di autenticazione, tentativi di accesso e indicatori di sicurezza. |
| **API Metrics** | Volume delle richieste API, tempi di risposta e tassi di errore. |
| **Executive Dashboard** | Panoramica per gli amministratori dell’organizzazione; la disponibilità dipende dal ruolo. |

Ogni scheda ha i propri controlli del periodo. Ricontrollate il periodo selezionato quando cambiate scheda.

## Filtri dei log

| Filtro | Descrizione |
|--------|-------------|
| **Time Range** | Scegliete **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** o **Custom**. L’opzione personalizzata mostra i campi di data e ora iniziali e finali. |
| **Severity** | Fate clic su **Debug**, **Info**, **Warning** o **Error** per includere o escludere quel livello. Il numero su ogni filtro indica il conteggio corrente. |
| **Service** | Selezionate uno o più servizi di cui volete esaminare gli eventi. |

## Riepiloghi

Sotto i filtri compaiono quattro riepiloghi:

| Riepilogo | Descrizione |
|-----------|-------------|
| **Peak Activity** | Momento con il maggior volume di log e relativo conteggio. |
| **Errors** | Numero di errori nel periodo selezionato. |
| **Warnings** | Numero di avvisi nel periodo selezionato. |
| **Top Source** | Servizio che genera più log, con il relativo conteggio. |

## Monitoraggio degli utenti reali (RUM)

Quando è disponibile la telemetria del browser, la sezione RUM mostra gli indicatori di prestazione del frontend. I dati disponibili dipendono dall’ambiente e dal periodo. Un grafico vuoto, un messaggio di dati non disponibili o un indicatore di caricamento non costituisce un risultato misurato.

## Grafici dei log e download

In **Logs Analytics**, scegliete una delle seguenti viste:

| Vista | Descrizione |
|-------|-------------|
| **Severity** | Grafico a torta con la distribuzione dei livelli dei log. |
| **Timeline** | Grafico a linee con il volume dei log nel tempo. |
| **Service** | Grafico a barre con la suddivisione per servizio. |

Nel grafico **Timeline**, aprite il menu in alto a destra e scegliete **Download SVG**, **Download PNG** o **Download CSV**. Queste opzioni riguardano il grafico visualizzato; altri grafici potrebbero non offrire la stessa barra degli strumenti.

Se non sono disponibili dati, provate un **Time Range** più ampio o meno filtri di **Severity**.

## Errori JavaScript con stack trace

Quando questo riquadro è disponibile, l’etichetta dell’ambiente indica l’ambito degli errori, ad esempio **dev only**. Il riquadro elenca le eccezioni recenti del browser, limitate a 24 ore. **Copy all JSON** copia le voci attualmente caricate in questo riquadro, non l’intero registro degli eventi. Il pulsante è disattivato quando non ci sono voci.

Per una voce disponibile, fate clic sul messaggio per espandere la traccia dello stack. Le azioni della riga copiano quella voce come JSON o ne copiano la traccia dello stack. Il collegamento a una traccia compare solo se la voce ha un ID di traccia.

**Guide correlate** · [Activity Logging](README.md)

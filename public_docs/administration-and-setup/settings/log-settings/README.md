# Registro attività

<figure><img src="../../../.gitbook/assets/dbdc-855-activity-logs-service-en-20261031.png" alt="Activity Logging nell'interfaccia inglese: le intestazioni della tabella dei log sono Timestamp, Severity, Service e Message. Service identifica il servizio che ha generato la voce e corrisponde al filtro Service sopra. Le voci del log e i metadati di esportazione non sono mostrati in questa vista."><figcaption><p>Activity Logging nell'interfaccia inglese: le intestazioni della tabella dei log sono Timestamp, Severity, Service e Message. Service identifica il servizio che ha generato la voce e corrisponde al filtro Service sopra. Le voci del log e i metadati di esportazione non sono mostrati in questa vista.</p></figcaption></figure>

Activity Logging offre una vista in tempo reale degli eventi di sistema di tutti i servizi DocBits. Usalo per monitorare l'attività di elaborazione, risolvere gli errori e verificare il comportamento del sistema. Domande tipiche a cui risponde: perché un documento non è stato importato o esportato? Quale servizio ha segnalato un errore e quando?

Aprilo da **Impostazioni → Sistema e amministrazione → Registro attività**. La pagina è disponibile per gli amministratori.

## Pagine correlate

| Pagina | Cosa mostra |
|------|---------------|
| [Analisi](analytics.md) | Grafici e metriche sul sistema, raggiungibili dal banner di questa pagina. |
| [Audit degli accessi](access-audit.md) | Chi ha avuto accesso a cosa e quando. |
| [Gestione delle attività](task-management.md) | Attività pianificate in background e orari di esecuzione. |
| [Sincronizzazione dei dati](data-synchronization.md) | Quando i dati anagrafici sono stati sincronizzati l'ultima volta. |
| [Impostazioni di ricerca full-text](fulltext-search-settings.md) | Che cosa DocBits indicizza per la ricerca. |

## Banner di analisi

In cima alla pagina, un banner rimanda alla **Dashboard di analisi** per grafici, metriche e monitoraggio in tempo reale.

## Filtri

| Filtro | Descrizione |
|--------|-------------|
| **Intervallo di tempo** | Seleziona un intervallo di tempo (ad es. Today, Last 7 Days, Last 30 Days). |
| **Gravità** | Attiva o disattiva i livelli di gravità da includere o escludere: **Debug**, **Informazioni**, **Avvertimento**, **Errore**. Ogni chip mostra il conteggio attuale. |
| **Servizio** | Filtra i log per servizio (ad es. api, auth, api-service). |
| **Search logs** | Ricerca a testo libero nei messaggi di log. |

## Tabella dei Log

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-it-20261031.png" alt="Registro attività nell’interfaccia italiana: la colonna Servizio identifica il servizio che ha generato il log e corrisponde al filtro Servizio. Le voci e i metadati di esportazione sono esclusi da questa vista."><figcaption><p>Registro attività nell’interfaccia italiana: la colonna Servizio identifica il servizio che ha generato il log e corrisponde al filtro Servizio. Le voci e i metadati di esportazione sono esclusi da questa vista.</p></figcaption></figure>

| Colonna | Descrizione |
|--------|-------------|
| **Marca temporale** | Data e ora in cui si è verificato l'evento. Ordinabile. |
| **Gravità** | Badge colorato: Info (blu), Warning (giallo), Error (rosso), Debug (grigio). |
| **Servizio** | Il servizio o il modulo che ha generato il log (ad es. api, auth, api-service). |
| **Messaggio** | Il messaggio di log completo con i dettagli dell'evento. |

I risultati sono paginati — usa i controlli in basso per scorrere le pagine.

## Dettagli del registro

Seleziona una riga del registro per aprire la vista di dettaglio. Il riepilogo mostra gravità, marca temporale, servizio e ID del log, con il messaggio dell'evento sotto.

La sezione **Dettagli del registro** contiene l'evento completo in formato JSON. A seconda dell'evento, possono essere inclusi metadati come origine, ambiente, utente, risorsa, azione e informazioni di rete o sul client. I campi senza valore possono apparire come `null`.

Seleziona l'icona di copia in basso a destra in **Dettagli del registro** per copiare il record JSON completo negli appunti. Usa la freccia indietro accanto a **Registro attività** per tornare all'elenco.

## Azioni a piè di pagina

| Azione | Descrizione |
|--------|-------------|
| **Auto-refresh** | Attiva per aggiornare automaticamente la vista dei log a intervalli regolari. |
| **Refresh Now** | Aggiorna manualmente i dati dei log. |
| **Export JSON** | Esporta i log filtrati correnti come file JSON. Imposta prima i filtri per esportare solo ciò che ti serve. |
| **Download Logs** | Scarica i dati completi dei log, indipendentemente dai filtri. |

# Registri di sistema

Se un documento non compare dopo l’importazione o se l’esportazione non riesce, cerca il numero del documento in **Registri Di Sistema**. Confronta i messaggi precedenti e successivi all’errore per individuare il servizio coinvolto, l’ora del problema e gli eventuali altri documenti interessati.

## Accesso e schede

Con i [privilegi di amministratore](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md), apri `/system-logs` nel tuo ambiente DocBits o cerca **Registri Di Sistema** nella [ricerca rapida globale](global-quick-search.md). Se non hai accesso, [apri un ticket di assistenza](technical-support-in-docbits/create-a-ticket.md). Per raccogliere i dati della sessione corrente del browser, usa il [raccoglitore di debug](debug-collector.md).

Le schede conservano i nomi inglesi. Inizia da **Log Entries**.

| Scheda | Funzione |
| --- | --- |
| **System Overview** | Esempi di indicatori sulla disponibilità del sistema e sull’elaborazione dei documenti |
| **Performance Metrics** | Grafici previsti per organizzazione e fornitore per individuare i colli di bottiglia |
| **Error Analysis** | Raggruppamento previsto degli errori ricorrenti per frequenza |
| **Real-time Monitoring** | Visualizzazione prevista delle nuove voci in tempo reale |
| **Service Health** | Indicatori di stato previsti per i singoli servizi |
| **Log Entries** | Ricerca, lettura ed esportazione dei messaggi |

<figure><img src="../../.gitbook/assets/system-logs-overview-it.png" alt="Scheda System Overview dei registri di sistema con indicatore HEALTHY"><figcaption><p>HEALTHY è un valore dimostrativo fisso. Per verificare un errore apri Log Entries.</p></figcaption></figure>

## Trovare un’operazione

1. Imposta **Data di inizio** e **Data di fine** con le icone del calendario. La ricerca iniziale copre gli ultimi sette giorni.
2. Scegli ad esempio **ERROR** in **Livello di registro**. Seleziona il componente in **Servizio**. All’apertura DocBits interroga `doc2-api` anche se il campo è vuoto.
3. Inserisci il numero del documento o l’identificativo del lotto in **Testo di ricerca**. Seleziona **Applicare i filtri**. Il pulsante **Cancella** rimuove i filtri e ripristina gli ultimi sette giorni senza eliminare le voci.

<figure><img src="../../.gitbook/assets/system-logs-filters-it.png" alt="Filtri per data, livello, servizio e testo seguiti da cinque riquadri e dalle intestazioni della tabella"><figcaption><p>I conteggi sono nascosti. Seleziona Errori per visualizzare solo le voci di quel livello.</p></figcaption></figure>

## Interpretare i conteggi e leggere i messaggi

I riquadri **Registri totali**, **Errori**, **Avvertenze**, **Informazioni** e **Debug** tengono conto del servizio e del testo cercato. Coprono sempre sette giorni, anche se cambi l’intervallo dell’elenco. Fai clic su un riquadro per filtrare per livello o sul totale per rimuovere questo filtro.

In **Vista tabella**, apri una riga per leggere data e ora, livello, servizio e messaggio completo. Usa le frecce per passare da una voce all’altra e **×** per chiudere i dettagli. Sotto la tabella puoi cambiare pagina e regolare il numero di voci per pagina.

## Esportare i registri per l’assistenza

Passa a **Vista grezza** per leggere le stesse voci in formato testo. Seleziona **Esporta registri** per richiedere un file di testo con i dati filtrati.

<figure><img src="../../.gitbook/assets/system-logs-raw-it.png" alt="Pulsante di esportazione accanto ai comandi Vista tabella e Vista grezza"><figcaption><p>Il pulsante di esportazione è disponibile nella vista grezza.</p></figcaption></figure>

Controlla il periodo e i messaggi inclusi nel file prima di allegarlo al ticket. Rimuovi i dati riservati. Se l’elenco non si carica, riporta nel ticket l’ora, il servizio e il messaggio di errore visualizzato.

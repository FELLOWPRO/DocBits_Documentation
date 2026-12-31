# Verificare la connessione WebSocket

I nuovi documenti compaiono nella [dashboard](dashboard/README.md) solo dopo aver ricaricato la pagina? Se elenchi e contatori non si aggiornano, gli amministratori possono usare **WebSocket Debug Console** prima di aprire un ticket o su richiesta del supporto.

## Aprire la console

Accedi come amministratore. Cerca **WebSocket Debug Console** nella ricerca rapida oppure apri `/debug-websocket` nel tuo ambiente, ad esempio `https://sandbox.docbits.com/debug-websocket`. Per altri problemi di connessione, il [raccoglitore di debug](debug-collector.md) registra richieste di rete, errori e informazioni sull’ambiente della sessione.

<figure><img src="../../.gitbook/assets/diagnostic-socket-it-20261231.png" alt="WebSocket Diagnostics con stato della connessione, autenticazione, origine dei dati e test manuali"><figcaption><p>I comandi rimangono in inglese anche con il profilo italiano. Alcuni dati della connessione e della sessione sono oscurati.</p></figcaption></figure>

## Capire se arrivano gli aggiornamenti

In **WebSocket Diagnostics** confronta tre indicatori.

1. **Connection Status** mostra indirizzo e stato. **Connecting...** indica un tentativo in corso, **Connected** una connessione aperta ed **Error** un errore.
2. **Authentication** indica se la sessione è autenticata e mostra la lunghezza del token. Se leggi **Connected** e **Not authenticated**, la connessione è aperta ma manca l’autenticazione. Questo può spiegare l’assenza di aggiornamenti.
3. **Dashboard Data Flow** mostra origine dei dati, ultimo aggiornamento, numero di documenti e stato dell’indicatore interno. **HTTPS API** indica che la dashboard usa singole richieste. **WebSocket** indica che usa la connessione in tempo reale.

**Real-time Logs (Last 10)** mostra fino a dieci messaggi dal più recente. Il blu indica informazioni, il verde un esito positivo, l’arancione un avviso e il rosso un errore. Salva i messaggi utili prima di svuotare l’elenco con **Clear Logs** e riprodurre il problema.

## Eseguire i test

| Comando in Manual Testing | Risultato |
| --- | --- |
| **Test WebSocket Connection** | Ristabilisce la connessione e registra l’esito. Controlla di nuovo l’autenticazione. |
| **Request Dashboard Data** | Richiede i dati tramite la connessione in tempo reale. Confronta la risposta con i documenti attesi. |
| **Export Diagnostics** | Scarica un file JSON con stato della connessione, messaggi recenti e flusso di dati. |

Usa **Live Testing** per controllare i singoli passaggi.

- **WebSocket Endpoint** mostra l’indirizzo utilizzato. **Test Endpoint Accessibility** invia una normale richiesta web. Una risposta del server non garantisce che arrivino gli aggiornamenti.
- In **Dashboard Data Request** inserisci eventuali filtri in formato JSON. Usa `{}` per provare senza filtri aggiuntivi. Se la risposta indica zero documenti, controlla organizzazione, autorizzazioni e filtri.
- In **Channel Subscription**, **Subscribe** attiva l’iscrizione al canale e **Unsubscribe** la annulla. Il canale predefinito è `dashboard`. Senza iscrizione non ricevi gli aggiornamenti del canale.
- **Last Response** mostra l’ultima risposta in JSON con data, ora ed eventuali errori.

## Preparare la richiesta di assistenza

Dopo aver provato la connessione e richiesto i dati, controlla i messaggi recenti. Rimuovi i dati riservati dal file esportato e dalle risposte copiate. Quando [crei un ticket](technical-support-in-docbits/create-a-ticket.md), specifica l’ora, il risultato atteso e quello ottenuto. Allega i dati utili.

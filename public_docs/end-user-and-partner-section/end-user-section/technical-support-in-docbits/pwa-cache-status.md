# Controllare la cache della PWA

Dopo un aggiornamento DocBits mostra una pagina bianca o carica ancora file obsoleti? Un amministratore può controllare la versione caricata, le cache e le registrazioni dei Service Worker nel browser interessato. I risultati aiutano a individuare la causa del problema.

## Aprire la pagina di diagnostica

Apri `/debug/pwa-cache-status` nell’ambiente interessato. In produzione usa `https://app.docbits.com/debug/pwa-cache-status`. La pagina non compare nella barra laterale. Dalla dashboard puoi anche aprire la [ricerca rapida globale](../global-quick-search.md) con **Ctrl + K** (**Cmd + K** su macOS), cercare **PWA Cache Status** e premere **Invio** sul risultato.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-it-20261231.png" alt="Diagnostica dei Service Worker, delle versioni e delle cache con quattro comandi di manutenzione"><figcaption><p>I comandi rimangono in inglese anche con il profilo italiano. I nomi delle cache sono oscurati. Versioni e conteggi variano in base al browser e all’ambiente.</p></figcaption></figure>

## Interpretare i risultati

- In **Service Worker**, **Available** indica se il browser supporta la funzione. **Registrations** conta le registrazioni per l’origine corrente. **Yes** non conferma che la PWA sia installata, che un Service Worker controlli la pagina o che l’app funzioni correttamente.
- **Version** confronta la versione caricata (**Current**) con il riferimento salvato nel browser (**Stored**). **Mismatch** mostra **Yes** solo se entrambi i valori sono noti e diversi. Se **Current** è vuoto o **Stored** indica **Not set**, può apparire **No** anche con file obsoleti.
- **Cached Items** elenca e conta le cache di CacheStorage per l’origine corrente. **No caches found** riguarda solo questo elenco. Il conteggio esclude i singoli file, la cache HTTP e gli altri dati del browser.

Anche una funzione non disponibile o un errore di lettura può produrre un campo vuoto o un conteggio pari a zero.

## Scegliere un intervento

**Attenzione** — L’origine comprende protocollo, host e porta. La pulizia riguarda tutti i percorsi della stessa origine e può rimuovere risorse offline di altre applicazioni. Il prossimo caricamento può richiedere più tempo e una connessione alla rete.

| Comando | Effetto |
| --- | --- |
| **Reload Page** | Ricarica normalmente la pagina. Il browser può continuare a usare le cache e i Service Worker. |
| **Clear All Caches** | Tenta di eliminare tutte le cache di CacheStorage per questa origine e aggiorna la diagnostica. |
| **Unregister Service Workers** | Tenta di annullare tutte le registrazioni dei Service Worker per questa origine e aggiorna la vista. Ricontrolla il conteggio. |
| **Emergency Cleanup** | Tenta entrambe le operazioni e programma un normale ricaricamento. DocBits prova a salvare il nuovo riferimento solo se entrambe riescono e la versione corrente è nota. Anche la scrittura può fallire. Se la pulizia fallisce, rimane il riferimento precedente. |

## Se la pagina rimane bianca

1. Annota **Current**, **Stored**, **Mismatch**, il numero di registrazioni e i nomi delle cache.
2. Prova prima **Reload Page**.
3. Se il problema persiste, controlla l’origine e valuta quali dati potresti perdere. Se è opportuno rimuoverli, seleziona **Clear All Caches**, ricarica e confronta i risultati.
4. Usa **Emergency Cleanup** solo se la pagina rimane bianca. Ricontrolla i valori anche dopo un messaggio di conferma o un ricaricamento automatico.
5. Se l’operazione fallisce, conserva il riferimento precedente per la diagnosi. Apri il [raccoglitore di debug](../debug-collector.md) con **Ctrl + Maiusc + P** e rimuovi eventuali dati riservati dal rapporto prima di inviarlo al supporto.

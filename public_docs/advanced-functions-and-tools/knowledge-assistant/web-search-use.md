# Usare la ricerca web nell'assistente

> In Impostazioni, Organizzazione, Funzioni vede lo stato. Attivo significa che l'organizzazione consente la funzione. Con Disattivo verifichi i prerequisiti. Non ancora disponibile significa che qui al momento non può attivare la funzione. Nel nostro ambiente di prova erano attivati modelli propri e servizi MCP. Ricerca web, fonti di dati esterne, ambiente di codice e canali non erano ancora disponibili. La presenza di un interruttore non prova da sola una connessione utilizzabile. [Amministrazione](administration.md)

Con la ricerca web Company Brain può cercare **informazioni pubbliche su internet** oltre ai tuoi documenti, per esempio l'indirizzo attuale di un'azienda o il tasso di interesse di riferimento attuale. Un amministratore la attiva per organizzazione. È **disattivata per impostazione predefinita**. Questa pagina è per gli **utenti**; gli amministratori trovano le impostazioni in [Attivare e controllare la ricerca web](web-search-admin.md).

{% hint style="warning" %}
La ricerca web è una funzione **best-effort**. I risultati sono link con un breve estratto di testo da siti web pubblici. Non sono verificati e non sostituiscono una consultazione in un registro ufficiale. Controlla ogni valore sulla pagina a cui rimanda il risultato.
{% endhint %}

{% hint style="info" %}
Gli esempi in questa pagina sono generici. Abbiamo misurato il comportamento qui descritto sulla nostra installazione di test DocBits Local il 28 novembre 2026. L'affidabilità della ricerca web con le tue domande e nel tuo ambiente non è oggetto di questa pagina.
{% endhint %}

## Come si presenta una ricerca

1. Fai in **Chat** una domanda che richiede informazioni pubbliche, per esempio: «Qual è la sede legale di questo fornitore?»
2. L'assistente propone un testo di ricerca. A meno che il tuo amministratore non abbia attivato **Web search without confirmation**, vedi il testo con la domanda «This search text will be sent to the web search:» e scegli **Send** o **Don't send**. Nulla lascia DocBits finché non confermi.
3. L'assistente riceve i risultati e risponde con le fonti che ha usato. I risultati web sono link a pagine pubbliche.

Lo schermo indica che la ricerca web funziona nella modalità Smart Reasoning ed è disattivata in Quick Answer. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).

Se il tuo amministratore ha attivato **Web search without confirmation**, un testo di ricerca che deriva dalla tua domanda viene inviato senza chiedere. Secondo l'avviso sullo schermo, i testi di ricerca formulati dall'assistente stesso vengono comunque sempre confermati.

## Cosa puoi chiedere

* **Verificare un fornitore:** ragione sociale e indirizzo di un fornitore che vuoi confrontare con i dati di una fattura.
* **Tassi di riferimento attuali:** per esempio il tasso di interesse di riferimento attuale quando controlli una clausola sugli interessi di mora del tuo contratto.

In entrambi i casi il risultato web è un **indizio**. Confrontalo con la fonte originale prima di usarlo.

## Fonti

Un risultato è composto da un **link e un breve estratto di testo**, non dal testo della pagina. L'assistente indica la fonte che ha usato. Valori come un tasso di interesse o un tasso di cambio quindi non sono sempre parte dell'estratto. Se un valore manca, l'assistente lo dice; apri la pagina collegata e leggi lì il valore.

I risultati web sono **contenuti web non verificati**. Se fidarti di una fonte è una tua decisione.

## Limiti del best effort

* La ricerca passa attraverso DocBits **senza chiave** ed è contrassegnata come **Best effort**: con query automatiche può essere bloccata o imprecisa e allora una ricerca non restituisce alcun risultato oppure uno scadente.
* Una ricerca può non restituire alcun risultato, un risultato obsoleto o uno errato. Le pagine possono bloccare le query automatiche.
* **Al massimo 3 ricerche per domanda.** Le ricerche rifiutate (**Don't send**) non contano ai fini delle 3, fino a 10 rifiuti.

## Cosa non funziona

* La ricerca web **non è una consultazione di registro**. Per controlli sul registro delle imprese, sul codice fiscale o sulla partita IVA usa il registro ufficiale.
* La ricerca web non fornisce **consulenza legale** e non prende decisioni di approvazione o di pagamento.
* L'assistente non legge interi siti web; lavora con link e brevi estratti.
* **Nessun numero lungo nel testo di ricerca.** L'assistente non può inserire in un testo di ricerca sequenze numeriche lunghe, come numeri di fattura, numeri di conto o IBAN. Fai la domanda senza il numero, per esempio solo con la ragione sociale.

## Messaggi che puoi vedere

| Messaggio | Cosa significa | Cosa fare |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | L'interruttore è disattivato. | Chiedi al tuo amministratore. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Il testo di ricerca conteneva una sequenza numerica lunga o altri caratteri. | Fai la domanda senza il numero, per esempio solo con la ragione sociale. |
| The web search was not sent because it was not confirmed. | Hai scelto **Don't send** o non hai confermato. | Fai di nuovo la domanda e conferma il testo di ricerca. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Il servizio di ricerca non ha risposto o non ha restituito nulla. Può succedere con una ricerca best-effort. | Riprova più tardi oppure cerca il valore direttamente sul sito web. |
| Too many web searches in a short time. | Il numero di ricerche è limitato. | Attendi un momento. |
| Web search is not allowed for this account. | Il tuo account non può usarla. | Chiedi al tuo amministratore. |

Vedi anche: [Attivare e controllare la ricerca web](web-search-admin.md), [Attività e dove trovarle](tasks-and-where-to-find-them.md), [Scegliere l'agente giusto](choose-the-right-agent.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

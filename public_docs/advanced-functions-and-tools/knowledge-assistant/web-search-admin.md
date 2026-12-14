# Attivare e controllare la ricerca web

> In Impostazioni, Organizzazione, Funzioni vede lo stato. Attivo significa che l'organizzazione consente la funzione. Con Disattivo verifichi i prerequisiti. Non ancora disponibile significa che qui al momento non può attivare la funzione. Nel nostro ambiente di prova erano attivati modelli propri e servizi MCP. Ricerca web, fonti di dati esterne, ambiente di codice e canali non erano ancora disponibili. La presenza di un interruttore non prova da sola una connessione utilizzabile. [Amministrazione](administration.md)

Con la ricerca web Company Brain può cercare **informazioni pubbliche su internet**. Un amministratore la attiva **per organizzazione**. È **disattivata per impostazione predefinita**. I tuoi utenti trovano come fare domande e leggere i risultati in [Usare la ricerca web nell'assistente](web-search-use.md).

{% hint style="warning" %}
La ricerca web è una funzione **best-effort**. I risultati sono link con un breve estratto di testo da siti web pubblici. Non sono verificati e non sostituiscono una consultazione in un registro ufficiale.
{% endhint %}

{% hint style="info" %}
Abbiamo misurato il comportamento qui descritto sulla nostra installazione di test DocBits Local il 28 novembre 2026. L'affidabilità della ricerca web nel tuo ambiente non è oggetto di questa pagina.
{% endhint %}

## Attivare la ricerca web

1. Apri **Company Brain** → **Settings** e scegli la scheda **Organisation**. Solo gli amministratori vedono questa scheda.
2. Scorri fino a **Functions**.
3. Attiva **Web search**.

L'impostazione vale per l'intera organizzazione. Se la ricerca web è disattivata, l'assistente comunica all'utente che un amministratore può attivarla in **Functions**.

L'avviso sullo schermo dice: «The assistant may search the internet. Search queries leave DocBits.» Attiva la ricerca web solo se la tua azienda lo consente.

## Ricerca senza conferma

In **Functions** c'è un secondo interruttore, **Web search without confirmation**. Richiede che la ricerca web sia attiva ed è disattivato per impostazione predefinita.

* **Disattivato (predefinito):** prima di ogni ricerca l'assistente mostra all'utente il testo di ricerca e chiede conferma (**Send** o **Don't send**). Nulla lascia DocBits finché l'utente non conferma.
* **Attivato:** un testo di ricerca che deriva dalla domanda dell'utente viene inviato senza chiedere. Secondo l'avviso sullo schermo, i testi di ricerca formulati dall'assistente stesso vengono comunque sempre confermati.

## Protezione dei dati

* **Nessun numero lungo nel testo di ricerca.** L'assistente non può inserire in un testo di ricerca sequenze numeriche lunghe, come numeri di fattura, numeri di conto o IBAN. Il testo di ricerca viene controllato prima dell'invio. Se contiene caratteri o numeri che per ragioni di protezione dei dati non vengono inviati, la ricerca non viene inviata e l'utente vede un messaggio.
* **I testi di ricerca non vengono registrati.**
* **I risultati web sono contenuti web non verificati** con una fonte. L'assistente indica la fonte; è l'utente a decidere se fidarsene.

## Provider e best effort

Per impostazione predefinita la ricerca web passa **attraverso DocBits**. Non ti serve una chiave né un account presso un provider di ricerca.

* La ricerca passa attraverso DocBits **senza chiave**. È contrassegnata come **Best effort**: con query automatiche può essere bloccata o imprecisa e allora una ricerca non restituisce alcun risultato oppure uno scadente.
* Un risultato è composto da un **link e un breve estratto di testo**, non dal testo della pagina.
* Il provider non può essere cambiato sullo schermo. L'uso di un provider di ricerca proprio con una chiave propria è **pianificato**, ma **non ancora disponibile** nell'interfaccia.

## Limiti

* **Al massimo 3 ricerche per domanda.** Le ricerche rifiutate (**Don't send**) non contano ai fini delle 3, fino a 10 rifiuti.
* La ricerca web funziona nella modalità Smart Reasoning ed è disattivata in Quick Answer. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
* La ricerca web **non è una consultazione di registro** e non fornisce **consulenza legale**.

## Messaggi che i tuoi utenti possono vedere

| Messaggio | Cosa significa | Cosa puoi fare |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | L'interruttore è disattivato. | Attiva **Web search** in **Functions**, se la tua azienda lo consente. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Il testo di ricerca conteneva una sequenza numerica lunga o altri caratteri. | L'utente deve fare la domanda senza il numero. |
| The web search was not sent because it was not confirmed. | L'utente ha scelto **Don't send** o non ha confermato. | Nulla; l'utente fa di nuovo la domanda. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Il servizio di ricerca non ha risposto o non ha restituito nulla. Può succedere con una ricerca best-effort. | L'utente riprova più tardi. |
| Too many web searches in a short time. | Il numero di ricerche è limitato. | L'utente attende un momento. |
| Web search is not allowed for this account. | L'account non può usarla. | Controlla le autorizzazioni dell'account. |

Vedi anche: [Usare la ricerca web nell'assistente](web-search-use.md), [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

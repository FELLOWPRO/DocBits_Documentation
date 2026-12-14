# Grafo della conoscenza: cosa fa e quando attivarlo

[Attivare il grafo della conoscenza](choose-the-right-agent/knowledge-graph-expert.md)

Un **grafo della conoscenza** è una mappa delle cose presenti nei tuoi documenti e di come sono collegate. Mentre legge un documento, Company Brain può individuare **entità** (aziende, persone, contratti, ordini, prodotti) e le **connessioni** tra di esse, per esempio «il fornitore emette una fattura» o «l'azienda è garante del contratto». Quando fai una domanda, l'assistente può seguire queste connessioni per trovare passaggi correlati in altri documenti che una semplice ricerca testuale non raggiungerebbe.

L'interruttore si chiama **Enable Entity-Relationship Extraction** nelle impostazioni di una base di conoscenza. Questa pagina spiega che cosa fa, quanto costa e come usare il risultato.

{% hint style="info" %}
Tutti gli esempi di questa pagina utilizzano **dati demo inventati**: aziende, numeri di contratto e persone fittizi. Non sono dati dei clienti.
{% endhint %}

## Quando è utile

Il grafo vale la pena quando le tue domande riguardano **relazioni tra documenti**:

* Quali contratti ha una parte e chi ne è garante?
* Quali società controllate sono coinvolte in un accordo?
* Quali rapporti fanno riferimento a questa lettera di vettura?

Serve a poco per domande che chiedono un solo valore in un solo documento («Qual è il periodo di preavviso nel contratto LV-2607-9239?»). La ricerca normale risponde senza grafo, più in fretta e con meno risorse. Non è nemmeno un rapporto: totali e filtri su molti documenti («tutte le fatture aperte superiori a 10.000 EUR») provengono ancora dalla dashboard di DocBits.

{% hint style="warning" %}
**Il grafo costa tempo e capacità del modello.** Quando è attivo, Company Brain effettua una chiamata aggiuntiva al modello per ogni passaggio di testo che legge. L'importazione dei documenti richiede più tempo e consuma più quota del modello. Attivalo per le basi di conoscenza in cui le connessioni contano, non per tutte.
{% endhint %}

## Due interruttori, due persone

Due impostazioni devono essere attive perché una base di conoscenza costruisca un grafo:

| Impostazione | Chi | Dove |
| --- | --- | --- |
| **Knowledge graph** (funzione per l'intera organizzazione) | Amministratore | **Company Brain** → **Settings** → **Organisation** → **Functions**. Disattivata per impostazione predefinita. Vedi [Attività e dove trovarle](tasks-and-where-to-find-them.md#attivare-company-brain-amministratore). |
| **Enable Entity-Relationship Extraction** (per base di conoscenza) | Chiunque possa modificare la base di conoscenza | Base di conoscenza > **settings** (simbolo dell'ingranaggio) > **Knowledge Graph** |

Se la sezione **Knowledge Graph** manca nelle impostazioni di una base di conoscenza, la funzione è disattivata per la tua organizzazione oppure non è disponibile un archivio per il grafo. Rivolgiti al tuo amministratore.

## Attivarlo per una base di conoscenza

1. Apri la base di conoscenza e scegli le sue **settings** (simbolo dell'ingranaggio accanto alle schede **Documents** e **Graph**).
2. Apri **Knowledge Graph**.
3. Attiva **Enable Entity-Relationship Extraction**.
4. Salva.

Una volta attivato compaiono altre impostazioni:

| Impostazione | Cosa fa |
| --- | --- |
| **Find new connection types automatically** | L'assistente propone anche tipi di connessione che nessuno aveva elencato prima. Le proposte restano nascoste finché non le approvi. Vedi [Verificare i tipi di connessione](review-connection-types.md). |
| **Additional Extraction Instructions** | Dici all'assistente che cosa cercare, con parole tue, fino a 4000 caratteri. Per esempio: «Concentrati su parti del contratto, importi, date di prestazione e responsabilità.» L'assistente restituisce comunque il risultato nel formato fisso, quindi il tuo testo non può compromettere l'estrazione. |
| **Relationship Types** | I tipi di connessione da cercare, per esempio `works_at` o `issues`. Inseriscili tu o lascia che li suggerisca l'assistente. |
| **Sample Text** | Un breve testo tuo su cui provare le impostazioni. **Start Extraction** mostra le entità e le connessioni che l'assistente trova. Usalo per verificare le tue istruzioni prima di leggere molti documenti. |

Se **disattivi** l'estrazione, il testo di esempio e l'elenco dei tipi di relazione vengono cancellati. Le tue istruzioni aggiuntive vengono conservate per la volta successiva.

## Cosa succede ai documenti già presenti

L'impostazione vale per i documenti letti **da questo momento in poi**. Quando la cambi in una base di conoscenza che contiene già documenti, DocBits chiede se **ricostruire l'indice**: legge di nuovo tutti i documenti esistenti con la nuova impostazione. Scegli **Confirm** per avviare oppure **Cancel** per lasciare i documenti come sono. Se annulli, puoi avviare la ricostruzione più tardi da **Data Sources**.

Una ricostruzione legge di nuovo ogni documento. Con molti documenti richiede un po' di tempo e usa capacità del modello come la prima importazione.

{% hint style="info" %}
La **Indexing Strategy** con le opzioni **RAG Search** e **Wiki Knowledge Base** non può essere cambiata quando una base di conoscenza contiene documenti, perché tutti i documenti dovrebbero essere indicizzati di nuovo. Il grafo della conoscenza è un'impostazione separata e offre la ricostruzione descritta sopra.
{% endhint %}

## Usare il risultato

* **Scheda Graph.** Apri la scheda **Graph** della base di conoscenza per vedere come immagine le entità e le loro connessioni.
* **Chat.** La ricerca segue automaticamente le connessioni. Per domande sulle relazioni scegli l'agente **Esperto del grafo di conoscenza**. Cerca l'entità nel grafo e poi verifica ogni nome, numero e data sui passaggi originali. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
* **Verifica.** Controlla i tipi di connessione proposti e le fonti delle connessioni come descritto in [Verificare i tipi di connessione](review-connection-types.md) e [Scegliere da dove proviene una connessione](set-connection-source.md).

## Da non confondere con il grafo del Wiki

Il **Wiki** di una base di conoscenza ha una propria immagine che mostra quali pagine del Wiki si rimandano a vicenda. È una mappa di collegamenti tra pagine. Il grafo della conoscenza di questa pagina mostra entità e connessioni che l'assistente ha **trovato nei tuoi documenti**. I due non dipendono l'uno dall'altro.

## Limiti

* Il grafo vale quanto l'estrazione. L'assistente può non rilevare una connessione o chiamare la stessa entità in modo diverso in due documenti. Controlla sempre il passaggio della fonte prima di fidarti di una connessione.
* Senza grafo, **Esperto del grafo di conoscenza** ripiega su una ricerca testuale e lo dichiara.
* Il grafo non fornisce consulenza legale e non prende decisioni su approvazioni, pagamenti o conformità.

## Domande tipiche

| Domanda | Risposta |
| --- | --- |
| Non vedo **Knowledge Graph** nelle impostazioni. | La funzione **Knowledge graph** è disattivata per la tua organizzazione oppure non è disponibile un archivio per il grafo. Rivolgiti al tuo amministratore. |
| L'ho attivato, ma la scheda Graph è vuota. | L'impostazione vale per i documenti letti da ora in poi. Carica nuovi documenti oppure accetta la ricostruzione per quelli esistenti. Attendi che lo stato dei documenti sia **Completed**. |
| Perché ora l'importazione è più lenta? | L'assistente effettua una chiamata aggiuntiva al modello per ogni passaggio di testo. Disattiva l'estrazione per le basi di conoscenza in cui non servono connessioni. |
| Posso cambiare **RAG Search** o **Wiki Knowledge Base** in seguito? | Non quando la base di conoscenza contiene documenti. Crea una nuova base di conoscenza oppure svuota prima quella esistente. |
| Il grafo sostituisce la dashboard? | No. Totali e filtri su molti documenti provengono dalla dashboard di DocBits. |

Vedi anche [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Modelli, limiti e glossario](models-limits-glossary.md).

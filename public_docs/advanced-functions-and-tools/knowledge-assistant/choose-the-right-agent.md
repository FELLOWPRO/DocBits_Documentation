# Scegliere l'agente giusto

In **Chat** scegli un **agente** sotto il campo di input. L'agente decide come viene data la risposta alla tua domanda: con una rapida consultazione dei tuoi documenti oppure in più passaggi con l'uso di strumenti. Questa pagina spiega i cinque agenti integrati e quando usare quale. Gli agenti dei modelli settoriali sono descritti alla fine.

{% hint style="info" %}
Abbiamo testato in dettaglio gli assistenti dei modelli settoriali. I cinque agenti integrati non sono stati testati in modo sistematico. Le descrizioni qui sotto seguono la loro configurazione. Verifica ogni risposta con la sua fonte, qualunque agente tu usi.
{% endhint %}

## I cinque agenti integrati

| Agente | Quando usarlo | Come funziona | Velocità e costi (indicativi) | Requisiti | Limiti |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (predefinito) | Una domanda su uno o più documenti: un valore, una clausola, una data. | Cerca i passaggi migliori nelle tue basi di conoscenza e risponde basandosi su di essi in un solo passaggio. Prima riformula la domanda per trovare più risultati. | Di solito l'agente più veloce. | Documenti in una base di conoscenza. | Un solo passaggio: non pianifica né confronta passo dopo passo. Apri la fonte per verificare il valore. |
| **Smart Reasoning** | Una domanda che richiede più passaggi: confrontare documenti, approfondire un primo risultato, leggere un documento per intero. | Lavora in un ciclo: ragiona, cerca, legge i documenti e ripete finché non può rispondere. Può anche consultare il grafo della conoscenza e farti una domanda. | In genere più lento di Quick Answer, perché lavora in più passaggi e interroga il modello più volte. | Documenti in una base di conoscenza. | Può impiegare più tempo e più passaggi di quanti la domanda ne richieda. Per una semplice consultazione usa Quick Answer. |
| **Wiki Questioner** | Domande su una base di conoscenza che ha un **Wiki**: pagine di riepilogo generate e collegate tra loro dei tuoi documenti. | Cerca e legge le pagine del Wiki e segue i collegamenti. Per le citazioni esatte apre il documento originale. | A più passaggi, come Smart Reasoning. | Una base di conoscenza con l'indicizzazione «Wiki». | Su una base di conoscenza senza Wiki non ha nulla da cercare, come nei modelli settoriali. |
| **DocBits Data Analyst** | Valori numerici da un foglio di calcolo: totali, medie, quote, conteggi in un documento **CSV o Excel**. | Legge la struttura della tabella, poi calcola con query SQL in sola lettura invece di stimare. Dichiara le ipotesi e verifica che i totali tornino. | A più passaggi; il calcolo è eseguito da una query, non dal modello. | Un documento CSV o Excel in una base di conoscenza. | Funziona solo con file CSV ed Excel. Non sostituisce la dashboard di DocBits. |
| **Knowledge Graph Expert** | Domande sulle **relazioni tra documenti**: quali contratti ha una parte, chi è garante, quali società controllate sono coinvolte. | Cerca l'elemento nel grafo della conoscenza, poi verifica ogni nome, numero e data confrontandoli con i passaggi della fonte. Se il grafo non restituisce nulla, ricorre a una ricerca testuale. | A più passaggi. | Una base di conoscenza con un **grafo della conoscenza**. | Vale quanto il grafo. Senza grafo equivale a una ricerca testuale. Non fornisce consulenza legale. |

## Quale agente devo usare?

1. **Si tratta di una domanda su un valore, una clausola o una data nei tuoi documenti?** Usa **Quick Answer**.
2. **La risposta richiede più passaggi, per esempio confrontare due versioni o seguire un riferimento?** Usa **Smart Reasoning** o un assistente del tuo modello settoriale.
3. **I dati sono una tabella CSV o Excel e ti servono valori calcolati?** Usa **DocBits Data Analyst**.
4. **La tua base di conoscenza ha un Wiki e vuoi una panoramica o un contesto collegato?** Usa **Wiki Questioner**.
5. **Vuoi sapere come persone, aziende e contratti sono collegati tra i documenti e la base di conoscenza ha un grafo della conoscenza?** Usa **Knowledge Graph Expert**.

Se hai dubbi, inizia con **Quick Answer** o con l'assistente del tuo modello e apri la fonte.

## Assistenti dei modelli settoriali

I **Custom Agents** nell'elenco sono gli assistenti dei tuoi modelli settoriali (vedi [Modelli settoriali](industry-templates/README.md)). Sono pronti per i documenti di un settore: ognuno ha istruzioni fisse e lavora con le basi di conoscenza del proprio modello. Tutti lavorano in più passaggi e usano la ricerca, la lettura e l'elenco dei documenti; alcuni possono anche farti una domanda.

Quando ne scegli uno, le sue basi di conoscenza compaiono come chip sopra il campo di input. Per domande sui documenti del tuo settore, scegli l'assistente corrispondente invece di un agente integrato.

## Scegliere le basi di conoscenza

Gli agenti integrati sono impostati per cercare in tutte le basi di conoscenza che puoi leggere. I chip sopra il campo di input mostrano quali basi di conoscenza vengono usate; puoi rimuoverne una con la sua **×** per restringere la ricerca. Poche basi di conoscenza pertinenti danno risposte più precise.

## Wiki e grafo della conoscenza: cosa aspettarsi

I due agenti specializzati sono utili solo su basi di conoscenza che hanno il relativo indice. Otto dei nove modelli settoriali usano la ricerca documentale standard («RAG Search») e non hanno né un Wiki né un grafo della conoscenza. Il modello **Diritto e contratti** costruisce un grafo della conoscenza nella sua base di conoscenza **Contracts and amendments** (vedi [Diritto e contratti](industry-templates/legal-and-contracts.md)). L'opzione Wiki e l'impostazione del grafo della conoscenza sono disponibili nelle impostazioni della base di conoscenza ed entrambi gli agenti compaiono nell'elenco degli agenti. Abbiamo testato Wiki e grafo della conoscenza su basi di conoscenza demo separate, non end-to-end sui modelli settoriali.
## Che cosa è abilitato nel suo ambiente?

In Impostazioni, Organizzazione, Funzioni vede lo stato. Attivo significa che l'organizzazione consente la funzione. Con Disattivo verifichi i prerequisiti. Non ancora disponibile significa che qui al momento non può attivare la funzione.

Nel nostro ambiente di prova erano attivati modelli propri e servizi MCP. Ricerca web, fonti di dati esterne, ambiente di codice e canali non erano ancora disponibili. La presenza di un interruttore non prova da sola una connessione utilizzabile.

[Amministrazione](administration.md) · [Come far collaborare più agenti](multi-agent.md)

## Come riconoscere un agente nell'elenco

Fai riferimento al **nome**: è lo stesso nell'elenco e sotto il campo di input. Le icone aiutano solo in parte: Wiki Questioner, DocBits Data Analyst e Knowledge Graph Expert mostrano una piccola immagine (libri, grafico a barre, rete). Quick Answer e Smart Reasoning mostrano un simbolo semplice. I Custom Agents dei modelli settoriali mostrano un riquadro colorato con la prima lettera del loro nome.

Vedi anche: [Attività e dove trovarle](tasks-and-where-to-find-them.md#fare-una-domanda-e-aprire-la-fonte) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

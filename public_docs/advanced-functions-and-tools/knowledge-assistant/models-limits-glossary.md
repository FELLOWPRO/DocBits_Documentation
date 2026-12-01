# Modelli, limiti e glossario

Questa pagina spiega che cosa usa il Knowledge Assistant per leggere, cercare e rispondere, che cosa il grafo della conoscenza non può fare e quali termini compaiono in questa sezione.

## Che cosa usa

Il Knowledge Assistant lavora con modelli dai compiti diversi. La piattaforma li mette a disposizione.

| Compito | Che cosa fa |
| --- | --- |
| **Modello di embedding** | Trasforma il testo in numeri, in modo che si possano trovare passaggi simili. Viene usato quando si leggono i documenti e quando poni una domanda |
| **Modello di reranking** | Ordina i passaggi trovati in base a quanto rispondono bene alla domanda |
| **Modello di chat** | Scrive la risposta. Legge anche i documenti per proporre i tipi di connessione del grafo della conoscenza |
| **Modello di visione** | Legge foto e immagini nei documenti |

Le domande sul luogo di elaborazione, sul modello linguistico utilizzato e sui contratti di trattamento dei dati vengono chiarite per il tuo ambiente, in modo vincolante, nella tua offerta. Questa documentazione non fa alcuna affermazione in merito.

## Dove si trova il grafo della conoscenza

Le connessioni del grafo della conoscenza sono memorizzate nello stesso sistema di ricerca dei tuoi documenti (OpenSearch). La verifica dei tipi di connessione ([Verificare i tipi di connessione](review-connection-types.md)) e le fonti ([Scegliere da dove proviene una connessione](set-connection-source.md)) lavorano con questo archivio. Se una base di conoscenza usa un altro archivio di grafi, la verifica non viene offerta.

## Limiti

* **Nascosti fino all'approvazione.** Con **Find new connection types automatically** attivato, i nuovi tipi di connessione compaiono nella ricerca e nella chat solo quando qualcuno li approva.
* **Solo documenti nuovi.** L'attivazione dell'impostazione e il salvataggio di una regola di fonte valgono per i documenti letti in seguito. Le connessioni esistenti non cambiano.
* **Una fonte per documento.** Un documento conta come documento, documento DocBits, tabella o pagina wiki, mai come due insieme.
* **Le proposte dipendono dal modello.** Quali tipi di connessione vengono proposti dipende dal modello linguistico e dai tuoi documenti. I nomi possono variare da documento a documento («emette», «emesso»). Usa **It is the same as …** per unirli.
* **Le regole per tipo di elemento** dipendono dal tipo che il modello indica. Sono meno precise delle regole sui tipi di connessione.
* **Dimensione.** La verifica elenca al massimo i 100 tipi più frequenti per elenco. L'elenco dei tipi approvati contiene al massimo 50 tipi.
* **Chi può decidere.** Solo le persone che possono modificare la base di conoscenza possono verificare e decidere.

## Glossario

| Termine | Significato |
| --- | --- |
| **Base di conoscenza** | Una raccolta di documenti sui quali puoi porre domande |
| **Grafo della conoscenza** | Le cose trovate nei documenti (elementi) e le connessioni tra di esse |
| **Elemento** | Una cosa nel grafo, ad esempio un'azienda, una fattura o un ordine |
| **Tipo di elemento** | Che cosa è un elemento, ad esempio «Ordine» o «Fornitore». Può essere usato per una regola di fonte |
| **Connessione** | Un collegamento tra due elementi, ad esempio «Mueller GmbH emette la fattura RE-2291» |
| **Tipo di connessione** | Il genere di una connessione, ad esempio «emette» |
| **Approvato, rifiutato** | La tua decisione su un tipo di connessione proposto. I tipi rifiutati sono nascosti e non vengono riproposti |
| **Fonte** | Dove è stata trovata una connessione: documento, documento DocBits, tabella o wiki |
| **Sotto-organizzazione** | Una parte della tua organizzazione in DocBits. Le basi di conoscenza e i documenti appartengono a sotto-organizzazioni. Vedi [Cosa può e cosa non può fare](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | La vista su tutte le sotto-organizzazioni. È di sola lettura e le chat restano private. Per creare una base di conoscenza o caricare documenti, scegli prima una sotto-organizzazione |

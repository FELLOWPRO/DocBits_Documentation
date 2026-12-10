# Grafo della conoscenza: che cosa fa e quando attivarlo

Un **grafo della conoscenza** è una mappa degli elementi presenti nei tuoi documenti e di come sono collegati tra loro. Mentre legge un documento, Company Brain può individuare **entità** (aziende, persone, contratti, ordini, prodotti) e le **connessioni** tra di esse, ad esempio «il fornitore emette la fattura» oppure «l'azienda è garante del contratto». Quando fai una domanda, l'assistente può seguire queste connessioni per trovare passaggi collegati in altri documenti che una semplice ricerca testuale non raggiungerebbe.

L'interruttore si chiama **Abilita l'estrazione entità-relazione** (in inglese: Enable Entity-Relationship Extraction) e si trova nelle impostazioni di una base di conoscenza. Questa pagina spiega che cosa fa, quanto costa e come usare il risultato.

{% hint style="info" %}
Tutti gli esempi di questa pagina usano **dati dimostrativi inventati**: aziende, numeri di contratto e persone fittizie. Non sono dati di clienti.
{% endhint %}

## Quando è utile

Vale la pena attivare il grafo quando le tue domande riguardano **relazioni tra documenti**:

* Quali contratti ha una parte e chi ne è garante?
* Quali società controllate sono coinvolte in un accordo?
* Quali rapporti fanno riferimento a questa lettera di vettura?

Serve a poco per domande che chiedono un solo valore in un solo documento («Qual è il termine di preavviso nel contratto LV-2607-9239?»). La ricerca normale risponde a queste domande senza un grafo, più in fretta e con meno impegno. Non è nemmeno un report: totali e filtri su molti documenti («tutte le fatture aperte superiori a EUR 10.000») continuano a provenire dalla dashboard di DocBits.

{% hint style="warning" %}
**Il grafo costa tempo e capacità del modello.** Quando è attivato, Company Brain esegue una chiamata aggiuntiva al modello per ogni passaggio di testo che legge. L'importazione dei documenti richiede più tempo e consuma una quota maggiore del tuo modello. Attivalo per le basi di conoscenza in cui le connessioni contano, non per tutte.
{% endhint %}

## Due interruttori, due persone

Prima che una base di conoscenza costruisca un grafo devono essere attive due impostazioni:

| Impostazione | Chi | Dove |
| --- | --- | --- |
| **Knowledge graph** (funzione per l'intera organizzazione) | Amministratore | **Settings** → **Module** → **Document Integration**, scheda **Company Brain**, **Functions**. Disattivata per impostazione predefinita. Vedi [Attività e dove trovarle](tasks-and-where-to-find-them.md#attivare-company-brain-amministratore). |
| **Abilita l'estrazione entità-relazione** (per ogni base di conoscenza) | Chiunque possa modificare la base di conoscenza | Base di conoscenza > **impostazioni** (simbolo dell'ingranaggio) > **Knowledge Graph** |

Se la sezione **Knowledge Graph** manca nelle impostazioni di una base di conoscenza, la funzione è disattivata per la tua organizzazione oppure non è disponibile alcuno spazio di archiviazione per il grafo. Rivolgiti al tuo amministratore.

## Attivarlo per una base di conoscenza

1. Apri la base di conoscenza e scegli le sue **impostazioni** (il simbolo dell'ingranaggio accanto alle schede **Documents** e **Graph**).
2. Apri **Knowledge Graph**.
3. Attiva **Abilita l'estrazione entità-relazione**.
4. Salva.

Una volta attivato, compaiono altre impostazioni:

| Impostazione | Che cosa fa |
| --- | --- |
| **Find new connection types automatically** | L'assistente propone anche tipi di connessione che nessuno aveva indicato in anticipo. Le proposte restano nascoste finché non le approvi. Vedi [Verificare i tipi di connessione](review-connection-types.md). |
| **Istruzioni aggiuntive per l'estrazione** | Indica all'assistente che cosa cercare, con parole tue, fino a 4000 caratteri. Ad esempio: «Concentrati su parti contraenti, importi, date di esecuzione e responsabilità.» L'assistente restituisce comunque il risultato nel formato fisso, quindi il tuo testo non può compromettere l'estrazione. |
| **Tipi di relazioni** | I generi di connessioni da cercare, ad esempio `works_at` o `issues`. Inseriscili tu stesso oppure lascia che l'assistente ne suggerisca alcuni. |
| **Testo di esempio** | Un breve testo tuo per provare le impostazioni. **Avviare l'estrazione** mostra le entità e le connessioni che l'assistente vi trova. Usalo per controllare le tue istruzioni prima di leggere molti documenti. |

**Disattivando** l'estrazione si cancellano il testo di esempio e l'elenco dei tipi di relazioni. Le tue istruzioni aggiuntive vengono conservate per la volta successiva.

## Che cosa succede ai documenti già presenti

L'impostazione si applica ai documenti letti **da ora in poi**. Quando la modifichi in una base di conoscenza che contiene già documenti, DocBits chiede se **ricostruire l'indice**: legge di nuovo tutti i documenti esistenti con la nuova impostazione. Scegli **Confermare** per avviare oppure **Cancellare** per lasciare i documenti come sono. Se annulli, puoi avviare la ricostruzione più tardi da **Data Sources**.

Una ricostruzione legge di nuovo ogni documento. Con molti documenti richiede del tempo e consuma capacità del modello come la prima importazione.

{% hint style="info" %}
La **Strategia di indicizzazione** con le opzioni **Ricerca RAG** e **Base di conoscenza Wiki** non può essere modificata quando una base di conoscenza contiene già documenti, perché tutti i documenti dovrebbero essere indicizzati di nuovo. Il grafo della conoscenza è un'impostazione separata e offre la ricostruzione descritta sopra.
{% endhint %}

## Usare il risultato

* **Scheda Graph.** Apri la scheda **Graph** della base di conoscenza per vedere come immagine le entità e le loro connessioni.
* **Chat.** La ricerca segue automaticamente le connessioni. Per domande sulle relazioni scegli l'agente **Knowledge Graph Expert**. Cerca l'entità nel grafo e poi verifica ogni nome, numero e data confrontandoli con i passaggi originali. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
* **Verifica.** Controlla i tipi di connessione proposti e le fonti delle connessioni come descritto in [Verificare i tipi di connessione](review-connection-types.md) e [Scegliere da dove proviene una connessione](set-connection-source.md).

## Non confonderlo con il grafo della Wiki

La **Wiki** di una base di conoscenza ha una propria immagine che mostra quali pagine wiki si rimandano a vicenda. È una mappa dei collegamenti tra pagine. Il grafo della conoscenza di questa pagina mostra invece entità e connessioni che l'assistente ha **trovato nei tuoi documenti**. I due non dipendono l'uno dall'altro.

## Limiti

* Il grafo vale quanto l'estrazione. L'assistente può non rilevare una connessione o chiamare un'entità in modo diverso in due documenti. Controlla sempre il passaggio della fonte prima di fare affidamento su una connessione.
* Senza un grafo, **Knowledge Graph Expert** ricorre a una ricerca testuale e lo dichiara.
* Il grafo non fornisce consulenza legale e non prende decisioni di approvazione, pagamento o conformità.

## Domande frequenti

| Domanda | Risposta |
| --- | --- |
| Non vedo **Knowledge Graph** nelle impostazioni. | La funzione **Knowledge graph** è disattivata per la tua organizzazione oppure non è disponibile alcuno spazio di archiviazione per il grafo. Rivolgiti al tuo amministratore. |
| L'ho attivato, ma la scheda Graph è vuota. | L'impostazione si applica ai documenti letti da ora in poi. Carica nuovi documenti oppure accetta la ricostruzione per quelli esistenti. Attendi che lo stato dei documenti sia **Completed**. |
| Perché ora l'importazione è più lenta? | L'assistente esegue una chiamata aggiuntiva al modello per ogni passaggio di testo. Disattiva l'estrazione per le basi di conoscenza in cui non ti servono le connessioni. |
| Posso cambiare in seguito **Ricerca RAG** o **Base di conoscenza Wiki**? | Non quando la base di conoscenza contiene già documenti. Crea una nuova base di conoscenza oppure svuota prima quella esistente. |
| Il grafo sostituisce la dashboard? | No. Totali e filtri su molti documenti provengono dalla dashboard di DocBits. |

Vedi anche [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Modelli, limiti e glossario](models-limits-glossary.md).

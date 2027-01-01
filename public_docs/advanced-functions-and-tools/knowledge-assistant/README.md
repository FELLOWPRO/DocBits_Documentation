# Company Brain

[Installare Company Brain su macOS e Windows](install-company-brain.md)

[12 casi pratici con più agenti](multi-agent-use-cases.md)

[Come lavorare con più agenti](multi-agent.md)

**Quando la collega più esperta se ne va**

Venerdì la responsabile del servizio va in pensione. Lunedì un cliente chiede quando può aspettarsi una risposta riguardo alla «Sette Blu». La nuova collega non conosce né il soprannome né la clausola di eccezione nel contratto di servizio.

[Percorso formativo · Trasferire le competenze](knowledge-transfer.md) · [Studio legale e verifica dei contratti](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-it.zip" %}
Scarica il pacchetto di esercizio · dodici PDF fittizi in quattro cartelle
{% endfile %}

**Avremo entrambi i certificati per la pompa 7 a maggio?**

L'ufficio acquisti trova un certificato che scade il 30 aprile. Cercando solo le date di scadenza si perderebbe un secondo requisito. La scheda tecnica del prodotto elenca anche un certificato del materiale, e quel certificato non ha una data di fine. L'acquirente deve **richiedere un rinnovo e chiarire una data mancante**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/de5bfb02f167/it.mp4" %}

[Guarda il video in italiano nella videoteca](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/41cfc83637771a5a/index.html?v=company-brain-certificate-review) · [Esplora nove video di settore](industry-templates/README.md)

## Provalo con tre documenti

Usa **1° aprile 2027** come data di test. Scarica questi documenti fittizi e inserisci tutti e tre nella stessa base di conoscenza.

* [Scheda tecnica P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) indica Demo Nord come fornitore ed elenca entrambi i certificati richiesti.
* [Certificato di collaudo Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) contiene una data di scadenza.
* [Certificato del materiale Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) elenca il materiale e non indica alcuna data di scadenza.

### Come la base di conoscenza ti aiuta a rispondere alla domanda

In **Knowledge Base**, [crea una base di conoscenza basata su documenti](set-up-a-knowledge-base.md) chiamata «Suppliers». In **Advanced**, scegli **RAG Search** e **Wiki** insieme mentre la base di conoscenza è ancora vuota. Per questo esempio, attiva anche il [grafo della conoscenza](knowledge-graph.md) per la tua organizzazione e l'estrazione delle relazioni per questa base di conoscenza. Carica i file e attendi l'elaborazione.

| Domanda del team | Come ti aiuta Company Brain | Cosa verificare |
| --- | --- | --- |
| «Quando scade Z17?» | **RAG** significa *retrieval-augmented generation*. La ricerca estrae i passaggi pertinenti e li fornisce al modello linguistico per rispondere alla tua domanda in [chat](chat-with-sources.md). | Apri Z17 a pagina 1 e leggi «Valid through». |
| «Che cosa fornisce Demo Nord?» | Il **wiki** crea pagine tematiche collegate. Una nuova collega può informarsi sul fornitore e sul prodotto e seguire i collegamenti ai documenti. | Conferma i dettagli nelle fonti originali. |
| «Che altro ci serve per questa pompa?» | Il **graph** può collegare Demo Nord a P7 e P7 a Z17 e Z18. Puoi scoprire il secondo certificato anche se conoscevi solo Z17. | Confronta i collegamenti con la scheda tecnica del prodotto. Il grafo può non rilevare un collegamento. |

### Salva il controllo perché tutto il team possa ripeterlo

La chat gestisce una singola domanda. Per assicurarti che tutti controllino le date mancanti sulla prossima pompa, seleziona **Agents → Create Agent**. Chiama l'[agente](agents.md) «Certificate reviewer», seleziona la base di conoscenza Suppliers e salva questa istruzione in **Prompts**.

> Usa solo la base di conoscenza Suppliers. Trova ogni certificato che la scheda tecnica richiede per il prodotto indicato. Controlla ogni certificato alla data fornita. Elenca separatamente le scadenze nei prossimi 30 giorni e le date mancanti. Indica prodotto, ID del certificato, risultato, file di origine e pagina. Segnala i documenti mancanti. Non inventare mai una data.

Scegli **Certificate reviewer** nella chat e chiedi «Controlla P7 al 1° aprile 2027». Confronta la risposta con questa **lista di controllo prevista**.

| Risultato | Prova | Passo successivo |
| --- | --- | --- |
| Z17 scade entro 30 giorni | Z17.pdf, pagina 1, valido fino al 30 aprile 2027 | Richiedi un rinnovo per maggio |
| Z18 non ha data di fine | Z18.pdf, pagina 1, nessun periodo di validità | Conferma la validità con il fornitore. Una data mancante non dimostra la scadenza. |

### Esegui la stessa verifica ogni lunedì

Seleziona **Automations → New automation**. Inserisci «Ogni lunedì alle 7, chiedi a Certificate reviewer di controllare P7 alla data di esecuzione. Mostra i problemi aperti con le fonti». Scegli il fuso orario del team e **Read only**. Usa **Run now** per provare e rivedere il risultato nella cronologia prima di attivare la [pianificazione](automations.md).

L'ufficio acquisti può iniziare ogni settimana con i problemi aperti. Quando arriva un nuovo certificato, il team aggiorna la base di conoscenza. L'agente mantiene le stesse regole di verifica. Il team decide chi contatta il fornitore e se la pompa può essere approvata.

## Altri video introduttivi

**Come si passa da una domanda a un controllo settimanale?**

Poni la domanda nella chat e verifica la risposta nel documento citato della base di conoscenza. Consulta il wiki per capire il contesto e il grafo per vedere i collegamenti tra i documenti. Prova lo stesso controllo con un agente personalizzato prima di programmarlo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4" %}

_Company Brain · Italiano · 2:26_

[Guarda il video in italiano nella videoteca](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/41cfc83637771a5a/index.html?v=company-brain-overview) · [Scarica il video Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo con dati inventati · Inglese · 1:23 min · Full HD_

[Video inglese con sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Scarica il video inglese](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain in 78 secondi: da documenti sparsi a risposte con le fonti · Demo con dati inventati · Inglese · 1:18 min · Full HD_

[Scarica il video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-it.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain nel client DocBits: le schede in alto, sotto una chat vuota.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-it.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>Una risposta con la sua fonte: il documento si apre accanto alla chat.</p></figcaption></figure>

{% hint style="info" %}
Tutti gli esempi di questa sezione utilizzano **dati demo inventati**: aziende fittizie, numeri di documento, importi e valori. Servono solo a mostrare come funziona l'assistente. Non sono dati dei clienti né una promessa di risultati con i tuoi documenti.
{% endhint %}

## I componenti

| Componente | Cos'è | Dove lo trovi |
| --- | --- | --- |
| **Knowledge base** | Uno scaffale per i tuoi documenti. DocBits li legge, anche scansioni e foto, e li rende consultabili. | Scheda **Knowledge Base**, vedi [Configurare una base di conoscenza](set-up-a-knowledge-base.md) |
| **Chat** | La conversazione. Fai una domanda, l'agente cerca e mostra la fonte di ogni risposta. | Scheda **Chat**, vedi [Chat con le fonti](chat-with-sources.md) |
| **Agent** | Uno specialista con istruzioni fisse e basi di conoscenza fisse. Esistono agenti integrati e puoi crearne di tuoi, anche da una sola frase. | Scheda **Agents**, vedi [Agenti](agents.md) |
| **Automation** | Un compito che torna da solo, per esempio un rapporto ogni lunedì alle 07:00. | Scheda **Automations**, vedi [Automazioni](automations.md) |
| **Approval** | L'assistente chiede prima di cambiare qualcosa. Scegli tu fin dove può spingersi. | **Settings** → **Assistant**, vedi [Approvazioni e livelli di accesso](approvals.md) |
| **Knowledge graph** | Una mappa di parti, contratti e date che sono collegati tra i documenti. Facoltativo. | Scheda **Graph** di una base di conoscenza, vedi [Grafo della conoscenza](knowledge-graph.md) |
| **Industry template** | Tre basi di conoscenza e tre agenti già pronti per il tuo settore. Sono disponibili nove settori. | **Settings** → **Organisation**, vedi [Modelli settoriali](industry-templates/README.md) |

## Cosa puoi fare

* **Fare domande con frasi complete.** Per esempio: «Quali termini di pagamento e quale periodo di preavviso si applicano al contratto di fornitura LV-2607-9239?» Ottieni il valore e il documento da cui è stato letto.
* **Lavorare con la versione valida.** Se un documento esiste in due versioni, l'assistente fornisce il valore di quella più recente e indica quale versione sostituisce. Se due documenti si contraddicono, riporta entrambi i valori con le relative fonti invece di sceglierne uno.
* **Ricevere «non presente nei documenti» invece di un numero inventato.** Se un'informazione non è presente nei documenti caricati, l'assistente lo dichiara. È una risposta utile: il documento manca.
* **Leggere scansioni e foto di documenti.** I PDF scansionati vengono letti tramite riconoscimento del testo e possono quindi essere consultati e interrogati.
* **Fare domande nella tua lingua.** Nei nostri test la risposta ha seguito la lingua della domanda (sono stati testati tedesco, inglese e francese), anche quando il documento era scritto in un'altra lingua.
* **Descrivere un agente in una frase.** Company Brain propone le basi di conoscenza e le istruzioni. Vedi [Agenti](agents.md).
* **Far eseguire una domanda secondo una pianificazione.** Vedi [Automazioni](automations.md).
* **Iniziare con un modello settoriale.** Un amministratore attiva un modello per uno di nove settori e ottiene basi di conoscenza e agenti già pronti. Vedi [Modelli settoriali](industry-templates/README.md).

## Come funziona in quattro passaggi

1. **Un amministratore attiva Company Brain** per la tua organizzazione e, se desiderato, un modello settoriale. Vedi [Amministrazione](administration.md).
2. **Carichi i documenti** in una knowledge base (PDF, PDF scansionati, Word, Excel, Markdown, testo, foto).
3. **Fai una domanda nella chat** e scegli un agente. Vedi [Chat con le fonti](chat-with-sources.md).
4. **Apri la fonte** sotto la risposta e confermi il valore nel documento.

Quando una domanda vale la pena di essere ripetuta, crea un agente per essa e un'automazione che la esegua secondo una pianificazione.

## Cosa non è

Company Brain è uno **strumento di ricerca con fonti**. Non sostituisce la verifica dell'originale e non decide al posto tuo.

* Non fornisce **consulenza legale** e non prende decisioni su approvazioni, pagamenti o conformità.
* Non è **un archivio**. Il tuo archivio o sistema di gestione documentale resta il luogo in cui conservare gli originali.
* Non **sostituisce report e dashboard di DocBits**. Totali, elenchi e filtri su molti documenti («tutte le fatture aperte superiori a 10.000 EUR») provengono dalla dashboard di DocBits e dai campi estratti.
* Non è **un sistema convalidato**. In ambiti regolamentati, per esempio nelle scienze della vita, utilizzalo solo come strumento di consultazione.

Leggi [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md) prima di affidarti a esso per decisioni importanti.

## In questa sezione

| Pagina | A cosa serve |
| --- | --- |
| [Che cos'è la base di conoscenza DocBits?](what-is-the-knowledge-base.md) | Capire la base di conoscenza come scaffale per i tuoi documenti |
| [Configurare una base di conoscenza](set-up-a-knowledge-base.md) | Scegliere tipo, indicizzazione, descrizione e tipo di documento quando crei una base di conoscenza |
| [Chat con le fonti](chat-with-sources.md) | Fare una domanda, scegliere un agente, aprire la fonte e leggere che cosa mostra ogni risposta |
| [Agenti](agents.md) | Scegliere un agente integrato, descrivere un nuovo agente in una frase o far collaborare più agenti su un compito |
| [Automazioni](automations.md) | Eseguire una domanda secondo una pianificazione e leggere il risultato |
| [Approvazioni e livelli di accesso](approvals.md) | Decidere fin dove può agire l'assistente e approvare o rifiutare le sue modifiche |
| [Grafo della conoscenza](knowledge-graph.md) | Attivare la mappa di parti, contratti e date e fare domande tra più documenti |
| [Modelli settoriali](industry-templates/README.md) | Vedere che cosa offre il modello del tuo settore, con esempi di domande |
| [Crediti e fatturazione](credits-and-billing.md) | Vedere come l'importazione dei documenti usa i crediti |
| [Amministrazione](administration.md) | Amministratori: attivare Company Brain, modelli, funzioni e sotto-organizzazioni |
| [Attività e dove trovarle](tasks-and-where-to-find-them.md) | Trovare dove fare clic per ogni attività |
| [Scegliere l'agente giusto](choose-the-right-agent.md) | Comprendere gli agenti integrati e scegliere quello adatto alla tua domanda |
| [Verificare i tipi di connessione](review-connection-types.md) | Approvare, modificare o rifiutare i tipi di connessione che l'assistente propone per il grafo della conoscenza e annullare ogni decisione |
| [Scegliere da dove proviene una connessione](set-connection-source.md) | Consentire un tipo di connessione o un tipo di elemento solo da determinate fonti |
| [Farsi spiegare in chat le differenze nelle unità di misura](uom-reconcile.md) | Chiedere perché quantità, unità o prezzo di una fattura differiscono da ordine, ricevimento e polizza di carico |
| [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md) | Chiedere perché una fattura è stata pagata in ritardo e leggere la risposta con i giorni per ogni fase |
| [Configurare i tempi di elaborazione delle fatture](invoice-processing-times-setup.md) | Amministratori: attivare la funzione per organizzazione e verificarla |
| [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md) | Amministratori: attivare la funzione per organizzazione e verificare dati anagrafici e tolleranze |
| [Basi di conoscenza: cosa viene letto e come fare domande](knowledge-bases-and-search.md) | Scoprire che cosa DocBits legge da un documento e come chiedere un numero esatto |
| [Risoluzione dei problemi](troubleshooting.md) | Cercare un sintomo e l'azione che aiuta a risolverlo |
| [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md) | Comprendere i limiti e ciò che è stato testato |
| [Modelli, limiti e glossario](models-limits-glossary.md) | Vedere quali tipi di modelli vengono usati, dove si trova il grafo della conoscenza, i suoi limiti e i termini impiegati |
| [Usare la ricerca web nell'assistente](web-search-use.md) | Utenti: fare domande che richiedono informazioni pubbliche e conoscere i limiti |
| [Attivare e controllare la ricerca web](web-search-admin.md) | Amministratori: attivare la ricerca web opzionale e comprendere protezione dei dati e limiti |

{% hint style="warning" %}
I documenti demo che abbiamo testato sono brevi e puliti. Prova un progetto pilota con alcuni dei tuoi documenti, soprattutto contratti lunghi, appunti scritti a mano o copie di scarsa qualità. Confronta le risposte con gli originali.
{% endhint %}

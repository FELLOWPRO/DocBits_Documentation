# Company Brain

[12 casi pratici con più agenti](multi-agent-use-cases.md)

[Come far collaborare più agenti](multi-agent.md)

**Quando se licenzia la collega più esperta**

Venerdì la responsabile del servizio va in pensione. Lunedì un cliente chiede quando può aspettarsi una risposta riguardo alla «Sette Blu». La nuova collega non conosce né il soprannome né la clausola di eccezione nel contratto di servizio.

[Percorso formativo · Trasferire le competenze](knowledge-transfer.md) · [Studio legale e verifica dei contratti](industry-templates/legal-and-contracts.md)

[Scarica il pacchetto di esercizio · dodici PDF fittizi in quattro cartelle](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/Company-Brain-12-it.zip)

**Trova la risposta e metti la conoscenza al lavoro.**

Company Brain è la parte di DocBits che lavora con i tuoi documenti: contratti, certificati, rapporti, manuali, verbali e scansioni. Fai domande con frasi normali e ottieni la risposta insieme al passaggio dell'originale. Ogni risposta indica il documento da cui proviene e un clic apre il documento accanto alla risposta. Non devi fidarti alla cieca: apri la fonte e verificala.

Poi la conoscenza si mette al lavoro. Un agente si occupa di una domanda ricorrente, un'automazione la consegna ogni lunedì e il grafo della conoscenza mostra che cosa è collegato tra i documenti.

*Lingua del video · inglese*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo con dati inventati · Inglese · 1:23 min · Full HD_

[Video inglese con sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Scarica il video inglese](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4" %}

_Company Brain: dalla conoscenza condivisa all'automazione con gli agenti · Italiano · 2:26 min_

[Scarica il video Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-it.png" alt="Company Brain con le schede Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space e Settings e una chat vuota con il campo di input"><figcaption><p>Company Brain nel client DocBits: le schede in alto, sotto una chat vuota.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-it.png" alt="Risposta italiana nella chat con la fonte aperta a destra e l'indicazione Trovato sulla pagina 1"><figcaption><p>Una risposta con la sua fonte: il documento si apre accanto alla chat.</p></figcaption></figure>

{% hint style="info" %}
Tutti gli esempi di questa sezione utilizzano **dati demo inventati**: aziende fittizie, numeri di documento, importi e valori. Servono solo a mostrare come funziona l'assistente. Non sono dati dei clienti né una promessa di risultati con i tuoi documenti.
{% endhint %}

## I componenti

| Componente | Cos'è | Dove lo trovi |
| --- | --- | --- |
| **Base di conoscenza** | Uno scaffale per i tuoi documenti. DocBits li legge, anche scansioni e foto, e li rende consultabili. | Scheda **Knowledge Base**, vedi [Configurare una base di conoscenza](set-up-a-knowledge-base.md) |
| **Chat** | La conversazione. Fai una domanda, l'agente cerca e mostra la fonte di ogni risposta. | Scheda **Chat**, vedi [Chat con le fonti](chat-with-sources.md) |
| **Agente** | Uno specialista con istruzioni fisse e basi di conoscenza fisse. Esistono agenti integrati e puoi crearne di tuoi, anche da una sola frase. | Scheda **Agents**, vedi [Agenti](agents.md) |
| **Automazione** | Un compito che torna da solo, per esempio un rapporto ogni lunedì alle 07:00. | Scheda **Automations**, vedi [Automazioni](automations.md) |
| **Approvazione** | L'assistente chiede prima di cambiare qualcosa. Scegli tu fin dove può spingersi. | **Settings** → **Assistant**, vedi [Approvazioni e livelli di accesso](approvals.md) |
| **Grafo della conoscenza** | Una mappa di parti, contratti e date che sono collegati tra i documenti. Facoltativo. | Scheda **Graph** di una base di conoscenza, vedi [Grafo della conoscenza](knowledge-graph.md) |
| **Modello settoriale** | Tre basi di conoscenza e tre agenti già pronti per il tuo settore. Sono disponibili nove settori. | **Settings** → **Organisation**, vedi [Modelli settoriali](industry-templates/README.md) |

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
I documenti demo utilizzati nei nostri test sono brevi e puliti. Solo un progetto pilota con i tuoi documenti può mostrare come funzionerà l'assistente, per esempio con contratti lunghi, scrittura a mano o copie di scarsa qualità.
{% endhint %}

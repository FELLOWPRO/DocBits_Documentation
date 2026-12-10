# DocBits Company Brain

Company Brain risponde alle domande usando **i tuoi documenti**, direttamente nel client DocBits. Ogni risposta indica il documento da cui proviene e un clic apre il documento accanto alla risposta, nel punto in cui è stata trovata l'informazione. Non devi fidarti alla cieca della risposta: apri la fonte e verificala.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo con dati inventati · Inglese · 1:23 min · Full HD_

[Video inglese con sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Scarica il video inglese](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4" %}

_Company Brain: dalla conoscenza condivisa all'automazione con gli agenti · Italiano · 2:26 min_

[Scarica il video Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/it.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-it.png" alt="Risposta italiana nella chat con la fonte aperta a destra e l'indicazione Trovato sulla pagina 1"><figcaption><p>Una risposta con la sua fonte: il documento si apre accanto alla chat.</p></figcaption></figure>

{% hint style="info" %}
Tutti gli esempi di questa sezione utilizzano **dati demo inventati**: aziende fittizie, numeri di documento, importi e valori. Servono solo a mostrare come funziona l'assistente. Non sono dati dei clienti né una promessa di risultati con i tuoi documenti.
{% endhint %}

## Cosa puoi fare

* **Fare domande con frasi complete.** Per esempio: «Quali termini di pagamento e quale periodo di preavviso si applicano al contratto di fornitura LV-2607-9239?» Ottieni il valore e il documento da cui è stato letto.
* **Lavorare con la versione valida.** Se un documento esiste in due versioni, l'assistente fornisce il valore di quella più recente e indica quale versione sostituisce. Se due documenti si contraddicono, riporta entrambi i valori con le relative fonti invece di sceglierne uno.
* **Ricevere «non presente nei documenti» invece di un numero inventato.** Se un'informazione non è presente nei documenti caricati, l'assistente lo dichiara. È una risposta utile: il documento manca.
* **Leggere scansioni e foto di documenti.** I PDF scansionati vengono letti tramite riconoscimento del testo e possono quindi essere consultati e interrogati.
* **Fare domande nella tua lingua.** Nei nostri test la risposta ha seguito la lingua della domanda (sono stati testati tedesco, inglese e francese), anche quando il documento era scritto in un'altra lingua.
* **Iniziare con un modello settoriale.** Un amministratore attiva un modello per otto settori e ottiene knowledge base e assistenti già pronti. Vedi [Modelli settoriali](industry-templates/README.md).

## Come funziona in quattro passaggi

1. **Un amministratore attiva Company Brain** per la tua organizzazione e, se desiderato, un modello settoriale. Vedi [Attività e dove trovarle](tasks-and-where-to-find-them.md#attivare-company-brain-amministratore).
2. **Carichi i documenti** in una knowledge base (PDF, PDF scansionati, Word, Excel, Markdown, testo, foto).
3. **Fai una domanda nella chat** e scegli un agente. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
4. **Apri la fonte** sotto la risposta e confermi il valore nel documento.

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
| [Attività e dove trovarle](tasks-and-where-to-find-them.md) | Trovare dove fare clic per ogni attività: configurazione, caricamento, domande, verifica delle fonti e gestione delle knowledge base |
| [Scegliere l'agente giusto](choose-the-right-agent.md) | Comprendere gli agenti integrati e scegliere quello adatto alla tua domanda |
| [Grafo della conoscenza](knowledge-graph.md) | Capire che cosa fa l'interruttore **Abilita l'estrazione entità-relazione**, quanto costa e come usare il risultato |
| [Verificare i tipi di connessione](review-connection-types.md) | Approvare, modificare o rifiutare i tipi di connessione che l'assistente propone per il grafo della conoscenza e annullare ogni decisione |
| [Scegliere da dove proviene una connessione](set-connection-source.md) | Consentire un tipo di connessione o un tipo di elemento solo da determinate fonti, ad esempio ordini solo dalla tabella |
| [Farsi spiegare in chat le differenze nelle unità di misura](uom-reconcile.md) | Chiedere perché quantità, unità o prezzo di una fattura differiscono da ordine, ricevimento e polizza di carico, e leggere la risposta |
| [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md) | Chiedere perché una fattura è stata pagata in ritardo e leggere la risposta con i giorni per ogni fase |
| [Configurare i tempi di elaborazione delle fatture](invoice-processing-times-setup.md) | Amministratori: attivare la funzione per organizzazione e verificarla |
| [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md) | Amministratori: attivare la funzione per organizzazione e verificare dati anagrafici e tolleranze |
| [Risoluzione dei problemi](troubleshooting.md) | Cercare un sintomo e l'azione che aiuta a risolverlo |
| [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md) | Comprendere i limiti e ciò che è stato testato |
| [Modelli, limiti e glossario](models-limits-glossary.md) | Vedere quali tipi di modelli vengono usati, dove si trova il grafo della conoscenza, i suoi limiti e i termini impiegati |
| [Usare la ricerca web nell'assistente](web-search-use.md) | Utenti: fare domande che richiedono informazioni pubbliche, leggere le fonti e conoscere i limiti |
| [Attivare e controllare la ricerca web](web-search-admin.md) | Amministratori: attivare la ricerca web opzionale, impostare la conferma e comprendere protezione dei dati e limiti |
| [Modelli settoriali](industry-templates/README.md) | Vedere cosa offre il modello del tuo settore, con esempi di domande |

{% hint style="warning" %}
I documenti demo utilizzati nei nostri test sono brevi e puliti. Solo un progetto pilota con i tuoi documenti può mostrare come funzionerà l'assistente, per esempio con contratti lunghi, scrittura a mano o copie di scarsa qualità.
{% endhint %}

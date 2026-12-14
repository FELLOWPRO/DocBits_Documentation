# Amministrazione

In Impostazioni, Organizzazione, Funzioni vedi lo stato di ogni funzione. **Attivato:** l'organizzazione consente la funzione. **Disattivato:** la funzione è offerta, ma disattivata; verifica i prerequisiti, poi un amministratore può attivarla. **Non ancora disponibile:** la funzione al momento non è offerta nel tuo ambiente e non può essere attivata. [Come far collaborare più agenti](multi-agent.md)

Questa pagina è per gli amministratori. Elenca tutto ciò che configuri per Company Brain e dove trovarlo. I membri senza diritti di amministratore usano la Chat, le basi di conoscenza e gli agenti che metti a disposizione.

## Attivare Company Brain

1. Apri **Settings** → **Module** → **Document Integration**.
2. Trova la scheda **Company Brain** e attivala.

La voce **Company Brain** compare quindi nel menu a sinistra. La scheda indica anche dove si trovano le funzioni: «The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions.» Un pulsante apre quelle impostazioni.

## La scheda Organisation

Tutto il resto che imposti per l'intera organizzazione si trova in **Company Brain** → **Settings** → **Organisation**. Solo gli amministratori vedono questa scheda. Accanto, **My settings** contiene le tue impostazioni personali. Vedi [Approvazioni e livelli di accesso](approvals.md).

La scheda ha tre parti: **Model Settings**, **Industry templates** e **Functions**.

### Model Settings

L'elenco mostra i modelli della tua organizzazione per tipo: **Chat**, **Embedding**, **ReRank** e **Vision**. I modelli standard di DocBits sono **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** e **DocBits Reranker**. Con **Add Model** aggiungi un modello tuo. Un modello proprio vale per l'intera organizzazione, comprese tutte le sotto-organizzazioni. Ogni membro può usarlo e nessuno può leggere la chiave. Le domande e il contenuto dei documenti vanno al fornitore di quel modello.

### Industry templates

Nove schede, una per settore. **Switch on** crea tre basi di conoscenza e tre agenti per l'intera organizzazione. **Switch off** rimuove di nuovo gli agenti. Le basi di conoscenza e i documenti restano. Vedi [Modelli settoriali](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-it.png" alt="Sezione Industry templates con le schede Construction, Chemicals, Electrical, Trade, Food, Life sciences, Mechanical engineering, Legal and contracts e Transport, ciascuna con l'indicazione 3 agents e 3 knowledge bases e un pulsante Switch on"><figcaption><p>I nove modelli settoriali. Le schede dei modelli disattivati offrono Switch on.</p></figcaption></figure>

### Functions

Alcune funzioni inviano dati fuori da DocBits o vengono eseguite fuori dalla tua organizzazione. Ognuna è disattivata finché non la attivi e l'impostazione vale per l'intera organizzazione, comprese tutte le sotto-organizzazioni. Le funzioni si impostano solo qui, non nelle impostazioni del modulo.

<figure><img src="../../.gitbook/assets/cb-functions-it.png" alt="Sezione Functions con interruttori per Web search, Web search without confirmation, Import from web addresses, Data sources e altre funzioni"><figcaption><p>Le funzioni di Company Brain. Ogni interruttore vale per l'intera organizzazione.</p></figcaption></figure>

| Funzione | Cosa fa |
| --- | --- |
| **Ricerca sul web** (Web search) | L'assistente può cercare su internet. I testi di ricerca escono da DocBits. Vedi [Attivare e controllare la ricerca web](web-search-admin.md). |
| **Ricerca sul web senza conferma** (Web search without confirmation) | Un testo di ricerca che deriva dalla domanda stessa viene inviato senza chiedere. Richiede che la ricerca web sia attiva. |
| **Importazione da indirizzi web** (Import from web addresses) | Le pagine di indirizzi web possono essere aggiunte alle basi di conoscenza. DocBits preleva questi indirizzi da internet. |
| **Fonti di dati** (Data sources) | Collega servizi esterni come fonte di documenti. I dati vengono scambiati con questi servizi. |
| **Sandbox di codice** (Code sandbox) | L'assistente esegue codice in un ambiente isolato e può crearvi dei file. |
| **Competenze** (Skills) | Installa ed esegui abilità aggiuntive per l'assistente. Provengono da fonti esterne. Richiede la code sandbox. |
| **Browser locale** (Local browser) | L'assistente può controllare un browser su un computer collegato e aprirvi pagine web. |
| **Memoria** (Memory) | L'assistente ricorda dettagli sulle persone da una conversazione all'altra e li memorizza. |
| **Input vocale** (Voice input) | L'input vocale viene inviato a un servizio vocale e trasformato in testo. |
| **Modelli personali** (Own models) | Usa i tuoi modelli di IA con la tua chiave. |
| **Canali** (Channels) | Rende l'assistente raggiungibile dall'esterno, per esempio tramite servizi di chat. |
| **Servizi MCP** (MCP services) | Servizi di strumenti esterni che l'assistente può chiamare. Domande e dati vengono inviati a questi servizi. |
| **Immagini e documenti con foto** (Images and documents with pictures) | Le immagini delle domande e dei documenti vengono inviate al servizio di IA della piattaforma per essere descritte. Le foto possono mostrare persone. |
| **Grafo della conoscenza** (Knowledge graph) | Entità e relazioni vengono estratte dai documenti con il modello di IA e memorizzate con la base di conoscenza. Necessario per le parti dei contratti e le domande sul grafo. Vedi [Grafo della conoscenza](knowledge-graph.md). |
| **Importazione automatica dei documenti DocBits** (Automatic import of DocBits documents) | I documenti dei tipi scelti vengono copiati in una base di conoscenza quando raggiungono lo stato scelto. Eliminare un documento in DocBits rimuove la copia. |
| **Invoice processing times** | L'assistente può ricostruire dove sono andati i giorni di una fattura. Vedi [Configurare i tempi di elaborazione delle fatture](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | L'assistente confronta riga per riga fattura, ordine d'acquisto, ricevimento merci e polizza di carico. Sola lettura. Vedi [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md). |
| **Supply chain investigations** | Cinque strumenti di indagine su modifiche agli ordini d'acquisto, ricevimento merci, scadenze, riconciliazione e qualità dei fornitori. Solo indagine, nessuna registrazione. |

Alcuni interruttori mostrano **Non ancora disponibile.** nel tuo ambiente. Quella funzione lì non è offerta. I modelli che hai aggiunto sono utilizzabili solo finché **Modelli personali** (Own models) è su **Attivato**. Non promettiamo la ricerca sul web, i canali, la sandbox di codice, le fonti di dati né un canale o connettore specifico per il tuo ambiente; la schermata Funzioni mostra ciò che la tua organizzazione può usare. Nel nostro ambiente di sviluppo, nell'ultima verifica, **Modelli personali** mostrava **Attivato**, mentre **Ricerca sul web** (Web search), **Canali** (Channels), **Sandbox di codice** (Code sandbox) e **Fonti di dati** (Data sources) mostravano **Non ancora disponibile.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Sotto-organizzazioni

Una base di conoscenza appartiene a una sotto-organizzazione. Così documenti e risposte restano separati tra le unità di una stessa organizzazione.

* Nell'organizzazione principale puoi leggere e assegnare, ma non si può creare né caricare nulla. Crea le basi di conoscenza e carica i documenti in una sotto-organizzazione.
* Le basi di conoscenza senza sotto-organizzazione sono contrassegnate **Organisation-wide** e sono in sola lettura nella vista della sotto-organizzazione. Il banner «organisation-wide knowledge bases without a sub-organisation, read-only in this view» ha il pulsante **Assign**. Una scheda offre **Assign to sub-organisation**.
* Agenti e automazioni seguono la stessa assegnazione. Un membro vede le basi di conoscenza, gli agenti e le automazioni della sotto-organizzazione in cui lavora.
* Funzioni e modelli valgono per l'intera organizzazione, comprese tutte le sotto-organizzazioni.

## Ruoli

* **Administrator:** attiva e disattiva il modulo, i modelli settoriali e le funzioni, e imposta il limite del livello di accesso.
* **Contributor (ruolo predefinito dei membri):** carica, modifica ed elimina le proprie basi di conoscenza e ne crea di nuove.
* **Viewer:** legge e fa domande. Caricare, modificare, eliminare, creare e scaricare è bloccato.

## Checklist per iniziare

1. Attiva **Company Brain** in **Settings** → **Module** → **Document Integration**.
2. Apri **Company Brain** → **Settings** → **Organisation** e attiva il modello del tuo settore.
3. Decidi quali funzioni ti servono. Lascia disattivato il resto.
4. Controlla l'**Highest access level** in **My settings** → **Assistant**.
5. Crea o scegli una sotto-organizzazione e carica i primi documenti.
6. Fai tre domande di cui conosci la risposta e una su qualcosa che non è nei documenti.

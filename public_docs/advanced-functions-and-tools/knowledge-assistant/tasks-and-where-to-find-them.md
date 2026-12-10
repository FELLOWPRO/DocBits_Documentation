# Attività e dove trovarle

Tutto inizia nel client DocBits sotto **Company Brain**. Il menu a sinistra mostra **Chat**, **Knowledge Base**, **Agents**, **Automations**, **Toolbox**, **Shared Space** e **Settings**. Fai le domande in **Chat**, gestisci i documenti nella **Knowledge Base** e un amministratore attiva i modelli settoriali in **Settings**. **Toolbox** e **Shared Space** non sono trattati in questa documentazione.

Le schermate seguono la lingua del tuo utente DocBits. Abbiamo controllato inglese e tedesco; i nomi qui sotto sono quelli inglesi, esattamente come compaiono sullo schermo. I nomi delle basi di conoscenza e degli assistenti che arrivano con un modello settoriale sono attualmente in tedesco, anche nell'interfaccia inglese.

<figure><img src="../../.gitbook/assets/ka-chat-start-en.png" alt="Menu di Company Brain con Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space e Settings, e la chat vuota con il campo di input e la selezione dell'agente Quick Answer"><figcaption><p>Il menu di Company Brain e una chat vuota.</p></figcaption></figure>

Colonna Stato: **Disponibile** funziona nei nostri test. **Limitato** funziona con la limitazione indicata. **Non disponibile** è volutamente disattivato o non offerto.

## Attività e percorso dei clic

| Attività | Percorso dei clic | Cosa succede | Stato |
| --- | --- | --- | --- |
| Attivare Company Brain | Settings → Module → Document Integration → scheda **Company Brain** (amministratore) | La voce **Company Brain** compare nel menu a sinistra. | Disponibile |
| Attivare la ricerca web (facoltativo) | Settings → Module → Document Integration → scheda **Company Brain** → **Functions** → **Web search** (amministratore) | L'assistente può cercare su internet pubblico; per impostazione predefinita ogni testo di ricerca richiede la tua conferma. Vedi [Attivare e controllare la ricerca web](web-search-admin.md). | Limitato: best effort |
| Usare la ricerca web in una domanda | Company Brain → Chat → agente **Smart Reasoning** → fai una domanda che richiede informazioni pubbliche | L'assistente propone un testo di ricerca; lo confermi con **Send**, a meno che il tuo amministratore abbia disattivato la conferma. Vedi [Usare la ricerca web nell'assistente](web-search-use.md). | Limitato: best effort |
| Attivare un modello settoriale | Company Brain → Settings → **Industry templates** (amministratore) | Vengono create tre basi di conoscenza e tre assistenti. | Disponibile |
| Attivare la riconciliazione delle unità di misura (facoltativo) | Settings → Module → Document Integration → scheda **Company Brain** → **Functions** → **Unit of measure reconcile** (amministratore) | L'assistente può spiegare le differenze di unità, formato della confezione, quantità e prezzo di una singola fattura rispetto a ordine, entrata merci e polizza di carico. Vedi [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md). | Limitato: una fattura per domanda, sola lettura |
| Attivare i tempi di elaborazione delle fatture (facoltativo) | Settings → Module → Document Integration → scheda **Company Brain** → **Functions** → **Invoice processing times** (amministratore) | L'assistente può spiegare passo dopo passo il tempo di elaborazione di una singola fattura. Vedi [Configurare i tempi di elaborazione delle fatture](invoice-processing-times-setup.md). | Limitato: una fattura per domanda |
| Chiedere perché una fattura è stata pagata in ritardo | Company Brain → Chat → agente **Smart Reasoning** → fai la domanda con il numero di fattura o l'ID del documento | Ottieni i giorni per ogni fase. Vedi [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md). | Limitato: nessun importo, nessuna valutazione su molte fatture |
| Chiedere perché quantità o unità di una fattura non coincidono | Company Brain → Chat → agente **Smart Reasoning** → fai la domanda con il numero di fattura, il nome del file o l'ID del documento | Ottieni i documenti per riga, il fattore di conversione con la sua fonte e la tolleranza. Vedi [Farsi spiegare in chat le differenze nelle unità di misura](uom-reconcile.md). | Limitato: una fattura per domanda, nessuna modifica ai fattori |
| Fare una domanda | Company Brain → Chat → scegli un agente sotto il campo di input → scrivi la domanda | Ottieni una risposta con un riferimento alla fonte. | Disponibile |
| Aprire una fonte | Chat → clicca sul riferimento alla fonte sotto la risposta | Il documento si apre a destra, con la pagina in cui è stata trovata la risposta. | Disponibile; limitato per Excel e immagini |
| Iniziare una nuova conversazione | **New chat** (il pulsante **+** accanto all'elenco delle chat) | Una conversazione vuota senza la cronologia precedente. | Disponibile |
| Creare una base di conoscenza | Knowledge Base → **Create Knowledge Base** | Scegli tipo e indicizzazione e inserisci un nome. | Disponibile |
| Caricare documenti | Knowledge Base → apri una base di conoscenza → **Add Document** → **Upload Document** | I file vengono letti e resi ricercabili. | Disponibile; foto non ricontrollate |
| Caricare un'intera cartella | **Add Document** → **Upload Folder** | La struttura delle cartelle viene mantenuta. | Limitato: la struttura è stata testata, la finestra di selezione no |
| Scrivere testo direttamente | **Add Document** → **Online Edit** | Scrivi un documento Markdown e lo rilasci con **Publish**. | Disponibile |
| Aggiungere documenti da DocBits | Apri una base di conoscenza → **From DocBits** | Selezioni documenti DocBits e li aggiungi alla base di conoscenza. | Limitato: vedi sotto |
| Leggere lo stato di elaborazione | Base di conoscenza → elenco dei documenti, colonna **Status** | Completed, Failed o May be stuck; un clic sul documento mostra i suoi dettagli e la sua pipeline di elaborazione. | Disponibile |
| Elaborare di nuovo un documento | Seleziona un documento → **Rebuild Document** | Il documento viene letto di nuovo. | Disponibile |
| Cartelle e tag | Base di conoscenza → albero delle cartelle a sinistra; **Add tags** nella riga del documento | I documenti possono essere ordinati e filtrati. | Disponibile |
| Spostare documenti tra cartelle | Seleziona documenti → **Move to folder** | Il documento cambia cartella senza essere letto di nuovo. | Disponibile |
| Scaricare più documenti | Seleziona documenti → **Download selected** | Ottieni un file ZIP con gli originali. | Disponibile |
| Modificare sezioni di testo | Apri un documento → **View Chunks** → matita sulla sezione | Il testo modificato viene usato subito per le risposte. | Disponibile |
| Gestire i metadati | Apri un documento → **Custom metadata** → matita | Fino a 20 campi personalizzati per documento. | Disponibile |
| Tracciare le modifiche | Base di conoscenza → simbolo dell'ingranaggio → **Management & Audit** → **Activity** | Un elenco di creazioni, caricamenti e modifiche con ora e persona. | Disponibile |
| Visualizzare le immagini dei documenti | Base di conoscenza → scheda **Gallery** | Mostra le immagini incorporate nei documenti. | Limitato |
| Panoramica settimanale | Company Brain → **Automations** | Un assistente compila una panoramica dei documenti in scadenza. | Limitato |
| Copiare una base di conoscenza | Funzione **Copy** della base di conoscenza | La copia viene creata in background, incluse le cartelle. | Limitato: il percorso sullo schermo non è stato controllato separatamente |
| Spostare documenti tra basi di conoscenza | – | Non offerto nella selezione multipla. | Non disponibile |
| Recuperare un documento tramite indirizzo web | – | L'importazione tramite indirizzo web è disattivata. | Non disponibile |

## Attivare Company Brain (amministratore)

1. Apri **Settings** → **Module** → **Document Integration**.
2. Trova la scheda **Company Brain** e attivala. La scheda riporta: «Chat with your documents. Answers cite their sources. Includes knowledge bases, agents and automations.» e «After you switch this on, Company Brain appears in the left menu.»

<figure><img src="../../.gitbook/assets/ka-module-card-en.png" alt="Settings, Module, Document Integration: la scheda Company Brain con la sua descrizione e un interruttore attivato"><figcaption><p>La scheda Company Brain in Document Integration.</p></figcaption></figure>

{% hint style="info" %}
Se la voce **Company Brain** manca nel menu a sinistra, il modulo non è attivato per la tua organizzazione. Chiedi al tuo amministratore.
{% endhint %}

## Attivare un modello settoriale (amministratore)

Apri **Company Brain** → **Settings** → **Industry templates**. Esistono modelli per edilizia, chimica, prodotti elettrici, commercio, alimenti, scienze della vita, ingegneria meccanica e trasporti. Vedi [Modelli settoriali](industry-templates/README.md) per ciò che offre ciascuno.

<figure><img src="../../.gitbook/assets/ka-industry-templates-en.png" alt="Company Brain Settings, scheda Industry templates: otto schede, ciascuna contrassegnata On, con 3 agents e 3 knowledge bases e un pulsante Switch off"><figcaption><p>La scheda Industry templates con tutti gli otto modelli attivati.</p></figcaption></figure>

1. Apri la scheda del tuo settore e attivala. La scheda mostra poi «On» e «3 agents · 3 knowledge bases».
2. Carica i documenti nelle basi di conoscenza.
3. Per disattivarlo, scegli **Switch off**. Gli assistenti scompaiono; basi di conoscenza e documenti restano. Riattivandolo non vengono creati duplicati.

Solo gli amministratori vedono la scheda **Industry templates**. I membri senza diritti di amministratore usano la Chat e gli assistenti esistenti. **Settings** contiene anche le schede **Assistant**, **Chat history**, **Memory** e **Models**; non sono trattate qui.

## Fare una domanda e aprire la fonte

Apri **Chat**. Sotto il campo di input il pulsante mostra l'agente selezionato; **Quick Answer** è quello predefinito. Scegli un agente in **Custom Agents** per usare un assistente di un modello settoriale. Le basi di conoscenza di quell'assistente compaiono poi come chip sopra il campo di input. Scrivi la domanda e inviala. [Scegliere l'agente giusto](choose-the-right-agent.md) spiega in cosa differiscono gli agenti integrati.

<figure><img src="../../.gitbook/assets/ka-agent-picker-en.png" alt="La selezione dell'agente sotto l'input della chat con l'intestazione Select Agent e l'elenco dei Custom Agents"><figcaption><p>Scegli un agente: prima gli agenti integrati, poi i Custom Agents dei tuoi modelli.</p></figcaption></figure>

Ogni risposta con un luogo di origine mostra un riferimento alla fonte sotto il testo. Un clic apre l'anteprima a destra. Mostra il documento, la sua base di conoscenza e la pagina in cui è stata trovata la risposta. PDF, PDF scansionati, Word, Markdown e testo hanno mostrato nei nostri test il punto in cui è stata trovata la risposta.

<figure><img src="../../.gitbook/assets/ka-chat-answer-en.png" alt="Risposta in chat a una domanda su un ordine di modifica con la quantità aggiuntiva e il prezzo unitario, e un riferimento alla fonte sotto il testo"><figcaption><p>Una risposta con il suo riferimento alla fonte.</p></figcaption></figure>

* **Excel:** il file si apre, ma la riga non è evidenziata. L'anteprima dice «Could not pinpoint the cited passage; the original is open».
* **Immagini e foto:** l'anteprima mostra l'immagine. Il testo al suo interno non è confermato («exact text not confirmed»).
* I riferimenti alle fonti possono comparire anche accanto a «non presente nei documenti». Elencano i documenti che l'assistente ha controllato; non sono una prova di un valore.
* **Sii preciso**, per esempio usando il numero del documento. Se chiedi di un numero che non esiste, l'assistente risponde «non presente nei documenti» invece di fornire il valore di un numero simile.

## Caricare documenti e leggere lo stato

La base di conoscenza mostra i suoi documenti in un elenco con nome, tag e stato. **Add Document** apre un menu con **Upload Document**, **Upload Folder** e **Online Edit**.

<figure><img src="../../.gitbook/assets/ka-knowledge-base-list-en.png" alt="Elenco delle basi di conoscenza con una descrizione e il numero di documenti su ogni scheda"><figcaption><p>Le basi di conoscenza della tua organizzazione.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-add-document-menu-en.png" alt="Elenco dei documenti di una base di conoscenza con il menu Add Document aperto che mostra Upload Document, Upload Folder e Online Edit"><figcaption><p>Il menu Add Document.</p></figcaption></figure>

1. Knowledge Base → apri una base di conoscenza → **Add Document** → **Upload Document**.
2. Scegli i file. Nella pagina di conferma puoi impostare tag e opzioni, per esempio se creare un riepilogo. Poi scegli **Upload and parse**.
3. Il pannello di caricamento mostra contatori («Parsing 0 of 7») e stati intermedi («Waiting to parse», «Generating summary...», «Searchable, still optimizing», «Done»). Puoi lasciare la pagina; l'elaborazione continua.

Note sui file:

* La schermata indica un massimo di **50 MB per file** per PDF, formati office, testo e Markdown. Non abbiamo testato file di tali dimensioni.
* Nei nostri test PDF, PDF scansionati, Word, Excel, Markdown, testo e foto sono stati letti. I file e-mail (.eml) e i file XML vengono rifiutati, così come i file vuoti.
* Il ricaricamento dello stesso file viene rifiutato; quello esistente resta invariato.
* **Foto:** la lettura di una foto come testo ha funzionato nei nostri test. Il caricamento di una foto sullo schermo era bloccato nelle prime build di test finché non veniva attivata l'elaborazione delle immagini («Multimodal») e scelto un modello. Non lo abbiamo ricontrollato nella versione attuale.

### Stato

| Visualizzazione | Significato | Cosa fare |
| --- | --- | --- |
| Completed | Letto e ricercabile. | Nulla. |
| Failed | L'elaborazione non è riuscita; il messaggio è mostrato sulla scheda. | Seleziona il documento → **Rebuild Document**. Se fallisce di nuovo, vedi [Risoluzione dei problemi](troubleshooting.md). |
| May be stuck | Nessun progresso da un po' di tempo. | Apri la pipeline di elaborazione, scegli **Stop parsing**, poi **Rebuild Document**. Senza intervento il documento viene impostato automaticamente su Failed dopo un po'. |

Clicca su un documento per vederne i dettagli: **Basic info**, **Custom metadata**, **Summary** e **File Content** con **Preview** e **View Chunks**. Il simbolo della pipeline in alto nei dettagli apre la **Processing pipeline**. Mostra la durata, le fasi principali e le fasi in una cronologia: **Document parsing**, **Chunking**, **Vectorization**, **Multimodal recognition** e **Post-processing**. Il simbolo di informazione mostra quale configurazione di parsing ha usato l'esecuzione, per esempio «Using knowledge base defaults».

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-en.png" alt="Pipeline di elaborazione di un documento con stato Done, durata, fasi principali, una cronologia delle fasi e il tooltip Parse config for this run: Using knowledge base defaults"><figcaption><p>La pipeline di elaborazione di un documento completato.</p></figcaption></figure>

Quando viene rilevato un blocco, compare un avviso: «No progress for N minutes; this may be stuck». Quando un blocco termina automaticamente, il messaggio di errore riporta «task stuck in processing…». Usa **Rebuild Document** per riprovare. Abbiamo visto questi messaggi nelle prime build di test.

## Aggiungere documenti da DocBits

Usa **From DocBits** accanto a **Add Document** per aggiungere documenti che DocBits già possiede, come le fatture, senza caricarli di nuovo. Il pannello «Add documents from DocBits» elenca i tuoi documenti DocBits con un campo di ricerca, un contatore («0 of 20 selected») e il pulsante **Add N documents**. Sotto, «Copies from DocBits in this knowledge base» elenca ciò che hai aggiunto in precedenza.

{% hint style="warning" %}
Chiunque possa aprire questa base di conoscenza può leggere il contenuto dei documenti che aggiungi, anche se non può aprirli in DocBits. Aggiungi solo documenti che tutti i lettori della base di conoscenza possono vedere.
{% endhint %}

Stato: abbiamo verificato il trasferimento di documenti DocBits tramite l'interfaccia per sviluppatori (API) e visto il pannello di selezione sullo schermo. Nei nostri controlli non abbiamo aggiunto documenti tramite il pannello.

## Creare una base di conoscenza

Knowledge Base → **Create Knowledge Base**. Scegli:

* **Tipo di contenuto:** Documents o FAQ.
* **Indicizzazione (Indexing Strategy):** «RAG Search» per cercare nei documenti, «Wiki» per pagine wiki collegate. Il grafo della conoscenza è un'impostazione separata (**Knowledge Graph**).
* **Immagini:** **Image Processing** controlla come vengono elaborate le immagini all'interno dei documenti.

Per aprire le impostazioni di una base di conoscenza esistente, usa il simbolo dell'ingranaggio accanto alle schede **Documents** e **Gallery**. Le impostazioni sono raggruppate in **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) e **Management & Audit** (Activity).

I modelli per embedding, riepilogo ed elaborazione delle immagini sono predefiniti; non scegli un modello di embedding. Puoi cambiare l'indicizzazione finché la base di conoscenza è vuota, ma non dopo («The indexing strategy cannot be changed once the knowledge base contains content»).

{% hint style="warning" %}
**Salvare la dimensione delle sezioni:** nei nostri test il salvataggio della dimensione delle sezioni (**Chunking Settings**) con **Save and Close** non funzionava in modo affidabile: la modifica non aveva effetto e le impostazioni esistenti potevano essere reimpostate. Non lo abbiamo ricontrollato nella versione attuale. Controlla i valori dopo il salvataggio e non modificarli senza necessità.
{% endhint %}

## Cartelle e tag

* L'**albero delle cartelle** è a sinistra nella base di conoscenza. Sposta i documenti con **Move to folder**; non vengono letti di nuovo.
* Lo spostamento di una cartella nella propria sottocartella viene rifiutato. Abbiamo testato la ridenominazione, lo spostamento e l'unione di cartelle tramite l'interfaccia per sviluppatori (API), non separatamente sullo schermo.
* **Tag:** usa **Add tags** nella riga del documento, oppure seleziona più documenti e scegli **Batch Tag**. Attenzione: **Batch Tag sostituisce i tag esistenti** dei documenti selezionati.
* Il filtro per più tag mostra i documenti che hanno uno qualsiasi dei tag (OR).
* I tag automatici (Auto-Tag, al massimo 3 per documento) sono facoltativi, disattivati per impostazione predefinita e riguardano solo i documenti elaborati dopo la loro attivazione.

## Selezionare più documenti

Seleziona i documenti con le caselle di controllo. Una barra in basso mostra quanti sono selezionati e le azioni **Download selected**, **Rebuild Document**, **Batch Tag**, **Move to folder** e **Delete selected**.

<figure><img src="../../.gitbook/assets/ka-multi-select-en.png" alt="Elenco dei documenti con due documenti selezionati e la barra delle azioni con Download selected, Rebuild Document, Batch Tag, Move to folder e Delete selected"><figcaption><p>La barra delle azioni per i documenti selezionati.</p></figcaption></figure>

{% hint style="warning" %}
**Delete selected** rimuove i documenti selezionati. Controlla la selezione prima di confermare.
{% endhint %}

## Modificare le sezioni di testo

In un documento, **View Chunks** mostra le sezioni di testo. Ogni sezione ha una matita, la cronologia e un interruttore. Dopo il salvataggio la sezione viene indicizzata di nuovo e le risposte usano il nuovo testo. Le versioni precedenti restano nella cronologia e possono essere ripristinate. Se due persone modificano la stessa sezione contemporaneamente, la seconda riceve un messaggio di conflitto («Chunk was modified by another user») e deve ricaricare. Dopo una modifica puoi rigenerare il riepilogo del documento o inserirlo a mano.

## Metadati

Ogni documento può avere fino a 20 campi personalizzati (mostrati come «20/20»). Un 21° campo viene rifiutato.

## Copiare, spostare e scaricare

* **La copia di una base di conoscenza** viene eseguita in background e include documenti e cartelle. La copia ha lo stesso nome dell'originale; rinominala per distinguerle.
* **Download in blocco:** solo i ruoli con diritti di modifica (Contributor e superiori) possono scaricare; i Viewer no. Il file ZIP mantiene i nomi originali dei file.
* Non abbiamo testato il download di più di 200 documenti o di volumi molto grandi.

## Wiki, grafo della conoscenza e galleria

* **Gallery** (scheda accanto a **Documents**): mostra le immagini **incorporate nei documenti** (per esempio in PDF o Word), a condizione che l'elaborazione delle immagini sia attiva. Le foto caricate da sole non vi compaiono; vengono lette tramite riconoscimento del testo e sono disponibili per le domande. Le descrizioni delle immagini erano vuote nei nostri test («No caption»).
* **Grafo della conoscenza:** attivalo per ogni base di conoscenza in **impostazioni** → **Knowledge Graph** (**Abilita l'estrazione entità-relazione**) dopo che un amministratore ha attivato la funzione **Knowledge graph**. Che cosa fa e quanto costa: [Grafo della conoscenza](knowledge-graph.md).
* **Wiki e grafo della conoscenza:** un assistente del grafo indica, per un documento, i documenti correlati con le fonti, per esempio quali rapporti si riferiscono a una lettera di vettura. Lo abbiamo testato su una base di conoscenza demo separata, non ancora sui modelli settoriali. Consideralo realizzato, ma non ancora testato end-to-end.

## Panoramica settimanale (Automations)

**Automations** elenca una pianificazione settimanale per ogni modello settoriale («Every Mon at 07:00»). Ogni pianificazione inizia come **Paused**. L'assistente che vi sta dietro compila ciò che sta per scadere in base ai tuoi documenti, con il luogo di origine e un'annotazione dove manca una data. Nei nostri test la panoramica è stata eseguita con successo con avvio manuale in tutti gli otto settori.

<figure><img src="../../.gitbook/assets/ka-automations-en.png" alt="Elenco di Automations con otto pianificazioni settimanali, ciascuna Every Mon at 07:00 e contrassegnata Paused"><figcaption><p>Le pianificazioni settimanali dei modelli settoriali, tutte in pausa.</p></figcaption></figure>

Limitazioni: il risultato compare nella cronologia dell'assistente; non c'è consegna via e-mail. Non abbiamo testato separatamente l'avvio dalla schermata **Automations**. Abbiamo controllato il risultato per esito e forma, non ogni riga per correttezza.

## Ruoli

* **Amministratore:** attiva e disattiva il modulo e i modelli settoriali.
* **Contributor (ruolo predefinito dei membri):** carica, modifica ed elimina le proprie basi di conoscenza e ne crea di nuove.
* **Viewer:** legge e fa domande. Caricamento, modifica, eliminazione, creazione e download sono bloccati per i Viewer e non vengono offerti sullo schermo.

Queste regole sui ruoli derivano dai nostri test su un'installazione di test separata; non le abbiamo ritestate sull'attuale ambiente di sviluppo.

Vedi anche: [Risoluzione dei problemi](troubleshooting.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

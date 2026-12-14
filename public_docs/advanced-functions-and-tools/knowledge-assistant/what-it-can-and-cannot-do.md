# Cosa può e cosa non può fare

Company Brain è uno **strumento di ricerca con fonti**. Trova ciò che è nei tuoi documenti e mostra dove. Non sostituisce né la verifica alla fonte né una decisione professionale, legale o di garanzia della qualità. In particolare per chimica, scienze della vita e merci pericolose: **apri la fonte e leggi tu stesso il passaggio prima di ogni decisione.**

I nostri test hanno usato documenti demo inventati, brevi e puliti (30 per settore in otto settori; dieci contratti di prova per Diritto e contratti). La maggior parte è stata eseguita su un'installazione di test separata nel novembre 2026. Sull'attuale ambiente di sviluppo abbiamo inoltre controllato le schermate, una domanda di esempio con la sua anteprima della fonte, i modelli settoriali e l'elenco dei documenti. L'eliminazione dei documenti, i ruoli, la separazione delle organizzazioni e l'elaborazione dei caricamenti non sono stati ritestati lì. Quanto bene funzioni l'assistente con i tuoi documenti può mostrarlo solo un progetto pilota con i tuoi documenti.

Etichette usate di seguito:

* **Provato nel test:** osservato così nei nostri test (novembre 2026).
* **Limite noto:** vale oggi; lo dichiariamo esplicitamente.

## Risposte

| Affermazione | Etichetta |
| --- | --- |
| Le risposte provengono dai tuoi documenti caricati e indicano il documento. Un clic apre il punto in cui è stata trovata la risposta. Nei test l'assistente ha indicato la fonte per le domande a cui si poteva rispondere, con due eccezioni isolate che non si sono ripetute. | Provato nel test |
| Su circa 650 domande di test, 654 su 656 hanno ricevuto una risposta corretta tramite l'interfaccia di programmazione e 143 su 144 nel browser. Gli errori sono stati un numero di pagina sbagliato di uno, una risposta senza riferimento alla fonte e una domanda di differenza poco riuscita. Questo è un risultato con documenti demo brevi, non una promessa per i tuoi documenti. | Provato nel test |
| Un modello linguistico può sbagliare. Per i numeri che riguardano denaro, sicurezza o scadenze, apri la fonte. | Limite noto |
| Se un dettaglio manca, l'assistente dice «non presente nei documenti» (88 su 88 domande di test di questo tipo senza un valore inventato). Significa: non presente nei documenti caricati, non: non esiste. In questo caso possono comparire riferimenti alle fonti; sono documenti che sono stati controllati, non una prova. | Provato nel test |
| In caso di contraddizioni tra due versioni l'assistente indica quella più recente e rimanda a quella più vecchia; per due valori diversi indica entrambi con le rispettive fonti. | Provato nel test |
| Domande di validità: se un documento scaduto riporta esso stesso la nota «valid», la risposta a volte resta prudente. Con l'aggiunta «Rispondi con sì o no e indica la data di validità.» è stata chiara nei casi verificati. | Provato nel test |
| Le domande di calcolo su più documenti (differenza di due valori) hanno ricevuto una risposta corretta nel test. Una domanda di differenza su un numero di sezione, che non è una quantità, no. | Provato nel test |
| Totali, elenchi e filtri su molti documenti («tutte le fatture aperte superiori a 10.000 EUR») provengono dalla dashboard di DocBits e dai campi estratti, non da Company Brain. | Limite noto |
| Company Brain non prende decisioni e non fornisce consulenza legale. Approvare, pagare e valutare restano compito dei tuoi specialisti. Non è un archivio; gli originali restano nel tuo archivio o sistema di gestione documentale. | Limite noto |
| Company Brain non è un sistema convalidato. Per usi GxP, per esempio nelle scienze della vita, usalo solo come strumento di consultazione, non come base convalidata per decisioni. | Limite noto |

## Documenti e formati

| Affermazione | Etichetta |
| --- | --- |
| PDF, PDF scansionati, Word, Excel, Markdown, testo e foto (come testo) sono stati letti e hanno ricevuto risposta con una fonte. L'anteprima della fonte funziona per questi formati; per Excel la riga non è evidenziata, per le immagini il testo non è confermato. | Provato nel test |
| I file e-mail (.eml) e i file XML vengono rifiutati al caricamento. L'importazione tramite indirizzo web è disattivata. | Limite noto |
| Il tempo di elaborazione è stato da 8 a 23 secondi per documento per file piccoli (da 2 a 137 KB). Non abbiamo misurato i tempi per file di grandi dimensioni. | Provato nel test |
| La schermata indica un massimo di 50 MB per file. Non abbiamo testato file di tali dimensioni, né molti file grandi contemporaneamente. | Limite noto |
| Volume: abbiamo testato con 30 documenti per set di basi di conoscenza. Non abbiamo testato basi di conoscenza con centinaia o migliaia di documenti. | Limite noto |
| Contratti lunghi e ricchi di clausole, corrispondenza, scrittura a mano, timbri e copie di scarsa qualità non sono stati testati; qui verifica sempre con la fonte. | Limite noto |
| La breve descrizione automatica dei documenti Excel e CSV a volte non riesce. Il contenuto viene comunque letto e permette di rispondere alle domande. | Limite noto |

## Tabelle PDF

| Affermazione | Etichetta |
| --- | --- |
| Le tabelle nei PDF vengono lette **riga per riga**. Nei nostri test le domande su una singola voce, sul valore più alto e più basso e sul numero di righe di una tabella riepilogativa erano corrette. Celle unite, più tabelle in una pagina e tabelle distribuite su più pagine non sono state testate; qui verifica i valori nell'anteprima. | Limite noto |

## Scansioni

| Affermazione | Etichetta |
| --- | --- |
| I PDF scansionati vengono letti tramite riconoscimento del testo e sono poi ricercabili. Vale per scansioni stampate, pulite e a pagina intera. | Provato nel test |
| Senza riconoscimento del testo raggiungibile una scansione resta senza testo; il documento termina allora con un messaggio di errore invece di restare in sospeso. Un'immagine che copre solo parte della pagina non viene trattata come scansione. | Provato nel test |
| Verifica con la fonte scrittura a mano, timbri e copie di scarsa qualità. | Limite noto |

## Numeri di pagina

| Affermazione | Etichetta |
| --- | --- |
| Per i documenti lunghi (circa 30 pagine) il numero di pagina era corretto per tutte e dieci le domande nell'esecuzione ripetuta; nella prima esecuzione uno era sbagliato di una pagina. Un numero di pagina non è garantito: conferma la pagina nell'anteprima. | Limite noto |

## Immagini e galleria

| Affermazione | Etichetta |
| --- | --- |
| La galleria mostra solo le immagini **incorporate nei documenti** (per esempio in PDF o Word) e solo se l'elaborazione delle immagini è attiva. Le foto e le scansioni caricate da sole non vi compaiono. | Limite noto |
| Le descrizioni delle immagini della galleria sono attualmente vuote («No caption»); la ricerca di testo di descrizione nella galleria non restituisce nulla. | Limite noto |
| Le foto caricate da sole vengono lette tramite riconoscimento del testo. Le domande sul testo scritto nella foto erano corrette in 24 esecuzioni su 24. L'assistente non valuta il contenuto dell'immagine (per esempio «Il pallet è danneggiato?»). | Provato nel test |
| Nelle prime build di test il caricamento di una foto sullo schermo era bloccato finché l'elaborazione delle immagini non era attiva. Non lo abbiamo ricontrollato nella versione attuale. Le foto possono essere lette come testo. | Limite noto |

## Organizzazioni, autorizzazioni e dati

| Affermazione | Etichetta |
| --- | --- |
| Ogni organizzazione ha la propria area. Una seconda organizzazione non ha ottenuto accesso alla base di conoscenza, ai documenti, ai download e agli assistenti della prima. | Provato nel test |
| Ruoli: chi può solo leggere (Viewer) non può caricare, modificare, eliminare né scaricare. I membri hanno per impostazione predefinita i diritti di Contributor. | Provato nel test |
| I documenti eliminati non compaiono più nelle risposte; lo spazio di archiviazione viene liberato. | Provato nel test |
| **Le sotto-organizzazioni sono separate.** Una base di conoscenza appartiene alle sotto-organizzazioni che vi hanno accesso e ogni documento appartiene a esattamente una sotto-organizzazione. Un utente che lavora in una sotto-organizzazione vede i dati di quella sotto-organizzazione e i dati validi per l'intera organizzazione, non i dati di un'altra sotto-organizzazione; ogni sotto-organizzazione legge e modifica solo i propri documenti. La vista **CROSS** mostra tutte le sotto-organizzazioni. È di sola lettura e le chat restano private; per creare una base di conoscenza o caricare documenti scegli prima una sotto-organizzazione. Ciò deriva dal programma e dai suoi controlli di isolamento automatici. Non lo abbiamo testato end-to-end in un ambiente reale, quindi verificalo in un progetto pilota prima di archiviare documenti riservati. | Limite noto |
| Esiste una quota di archiviazione per organizzazione; quando viene superata il caricamento viene rifiutato. | Provato nel test |

Le domande sul luogo di elaborazione, sul modello linguistico utilizzato e sui contratti di trattamento dei dati ricevono una risposta per il tuo ambiente, in modo vincolante, nella tua offerta. Questa documentazione non fa alcuna affermazione in merito.

## Lingua

| Affermazione | Etichetta |
| --- | --- |
| Sono stati testati tedesco, inglese e francese. In tutti i test la lingua della risposta ha seguito quella della domanda, anche quando il documento era scritto in un'altra lingua. Questo **non è garantito**; se necessario indica nella domanda la lingua desiderata. Non abbiamo testato altre lingue. | Provato nel test |
| Le schermate seguono la lingua del tuo utente DocBits. Abbiamo controllato inglese e tedesco. Nelle prime build di test alcuni messaggi comparivano in cinese. | Limite noto |

## Utilizzo e funzioni

| Affermazione | Etichetta |
| --- | --- |
| Il salvataggio della dimensione delle sezioni nelle impostazioni della base di conoscenza non funzionava in modo affidabile nei nostri test; non lo abbiamo ricontrollato nella versione attuale. | Limite noto |
| I diagrammi Mermaid nei documenti Markdown non vengono disegnati. | Limite noto |
| Sullo schermo i documenti non possono essere spostati tra basi di conoscenza; tra cartelle all'interno di una stessa base di conoscenza sì. | Limite noto |
| La copia di una base di conoscenza ha lo stesso nome dell'originale. | Limite noto |
| Documenti DocBits (fatture, bolle di consegna, contratti) come fonte di conoscenza senza ricaricarli (**From DocBits**): il trasferimento è stato verificato tramite l'interfaccia per sviluppatori e il pannello di selezione esiste. Non abbiamo aggiunto documenti tramite il pannello. Chiunque possa aprire la base di conoscenza può leggere i contenuti aggiunti. | Limite noto |
| La panoramica settimanale (Automations) è disattivata per impostazione predefinita, consegna il risultato nella cronologia dell'assistente e non invia e-mail. Nei test è stata eseguita con avvio manuale in otto dei nove settori. | Provato nel test |
| Gli strumenti che richiedono l'accesso a un servizio esterno attualmente non possono essere autenticati in Company Brain. | Limite noto |
| Il grafo della conoscenza fa parte del modello settoriale Diritto e contratti. È stato testato su basi di conoscenza demo separate; per i dieci contratti di prova del modello esistono risultati attesi, ma non ancora un collaudo completo. | Limite noto |

## Tempi di risposta

| Affermazione | Etichetta |
| --- | --- |
| Il tempo di risposta è stato in media da 6 a 9 secondi, per singole risposte fino a 25 secondi (più test sono stati eseguiti contemporaneamente). Le domande sulle contraddizioni hanno richiesto più tempo (da 11 a 15 secondi). Nessuna risposta ha richiesto più di 60 secondi. | Provato nel test |
## Che cosa è abilitato nel suo ambiente?

In Impostazioni, Organizzazione, Funzioni vede lo stato di ogni funzione. Vale per la sua organizzazione e può differire dal nostro ambiente di prova.

* **Attivo:** l'organizzazione consente la funzione. Ad esempio, i modelli che ha aggiunto lei stesso sono utilizzabili solo finché la funzione dei modelli propri (**Own models**) è su **Attivo**.
* **Disattivo:** la funzione è offerta, ma disattivata. Verifichi i prerequisiti; poi un amministratore può attivarla.
* **Non ancora disponibile:** la funzione al momento non è offerta nel suo ambiente e non può attivarla.

Nel nostro ambiente di prova (verificato il 14 dicembre 2026) erano attivati modelli propri e servizi MCP. Ricerca web, fonti di dati esterne, ambiente di codice e canali mostravano Non ancora disponibile. È un esempio, non una promessa: non ci impegniamo su queste funzioni né su un canale o connettore specifico per il suo ambiente. Fa fede ciò che viene mostrato in Impostazioni, Organizzazione, Funzioni. La presenza di un interruttore non prova da sola una connessione utilizzabile.

[Amministrazione](administration.md) · [Come far collaborare più agenti](multi-agent.md)

## Non testato (nessuna affermazione possibile)

* Carico da più organizzazioni contemporaneamente, importazioni molto grandi, caricamenti paralleli di file superiori a 20 MB.
* Download di più di 200 documenti o di volumi molto grandi.
* Comportamento in caso di guasto del servizio di riepilogo o di embedding durante una modifica del testo.

Vedi anche: [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Risoluzione dei problemi](troubleshooting.md).

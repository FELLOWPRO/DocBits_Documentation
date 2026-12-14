# Percorso formativo · Trasferire le competenze

[12 casi pratici con più agenti](multi-agent-use-cases.md)

[Come far collaborare più agenti](multi-agent.md)

## Quando se licenzia la collega più esperta

Venerdì la responsabile del servizio va in pensione. Lunedì un cliente chiede quando può aspettarsi una risposta riguardo alla «Sette Blu». La nuova collega non conosce né il soprannome né la clausola di eccezione nel contratto di servizio.

DocBits può leggere il codice articolo e il prezzo su una fattura. Qui il cliente chiede quando riceverà una risposta. Occorre risalire dal soprannome alla macchina, trovare la modifica al contratto e verificare quale dato manca nella segnalazione.

L'esperienza che risiede solo nella testa di una persona non è ricercabile. Prima del passaggio documentate un caso di eccezione reale. Chiedete: Come avete riconosciuto il problema? Quale regola non si applica in questo caso? A chi vi siete rivolti? Dove si trova la prova? Fate verificare il protocollo al specialista prima dell'archiviazione.

[Scarica il pacchetto di esercizio · dodici PDF fittizi in quattro cartelle](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/Company-Brain-12-it.zip)

Aprite la cartella di download. Su Windows fate clic destro sul file ZIP e scegliete «Estrai tutto», su Mac fate doppio clic. Per il primo tentativo bastano i tre PDF della cartella 01. Non utilizzate dossei di clienti reali per l'esercizio.

Le screenshot seguenti mostrano l'ambiente di test. I documenti e i nomi sono fittizi. Verifica sempre i dati sull'originale.

## La vostra prima risposta in cinque passaggi

1. Aprite Company Brain, poi il chat. Iniziate una nuova conversazione.
2. Fate clic sulla graffetta. Selezionate H1, H2 e H3 dalla cartella 01. Controllate i tre nomi dei file.
3. Copiate la domanda in fondo al campo di input e fate clic sulla freccia per inviare.

> L'8 dicembre 2026 il cliente segnala un guasto della «Sette Blu» senza numero di serie. A quale prodotto si riferisce? Quale tempo di risposta indicano contratto e supplemento? Cosa devo chiarire prima di fare una promessa? Provate ogni affermazione con il nome del file.

<figure><img src="../../.gitbook/assets/cb-course-first-it.png" alt="Apri la domanda con i relativi file di esempio e controlla i passaggi trovati."><figcaption><p>Apri la domanda con i relativi file di esempio e controlla i passaggi trovati.</p></figcaption></figure>

**4.** Aprite gli originali. H1 associa la «Sette Blu» al prodotto P7. H2 indica cinque giorni lavorativi. H3 riduce il tempo di risposta a due giorni lavorativi a partire dal 1° novembre 2026 per P7, se il numero di serie è stato inviato.

**5.** La segnalazione non contiene un numero di serie. Richiedetelo anzitutto. Non promettete nessuna data di riparazione. Il supplemento indica solo il tempo fino alla risposta. Senza H3 non si può provare l'eccezione.

Il test di passaggio è superato quando un sostituto, senza aiuto, può indicare prodotto, documento, eccezione e prossimo passo. Registrate il tempo necessario e le domande aperte. Integrate il protocollo dove il sostituto ha dovuto ancora tirare a indovinare.

## Dal singolo chat alla conoscenza di più team

Una base di conoscenza è una selezione di documenti. Definite i confini in base ai diritti di lettura e alle responsabilità. Nell'esempio servizio e acquisti hanno bisogno di accesso a documenti diversi. Solo chi può consultare entrambi esegue la verifica congiunta.

1. Create nelle basi di conoscenza una raccolta basata su documenti «Service P7» per H1. Indicate i termini P7 e SV-41 nella descrizione. La responsabile del servizio è la referente.
2. Create una seconda raccolta «SV-41» per H2 e H3. Tenete separati l'originale e il supplemento. Aggiungete per ogni file il numero di contratto, la versione e l'approvazione. L'ufficio acquisti verifica le nuove versioni.
3. Caricate i file nella rispettiva raccolta solo dopo aver scelto l'indicizzazione. Attendete il completamento dell'elaborazione. Aprite una nuova chat. Selezionate con @ anzitutto solo Service P7 e riponete la domanda. Un termine contrattuale documentato manca ancora.
4. Aprite un'altra chat e selezionate con @ entrambe le raccolte. Confrontate i passaggi trovati in H1, H2 e H3. Se manca una fonte, verificate la selezione, i diritti di lettura, l'elaborazione e la grafia di P7. Un ambito di ricerca comune non fonde automaticamente le raccolte in un unico grafo.
5. Dopo il cambio di personale la nuova responsabile del servizio assume la manutenzione. Ad ogni supplemento l'ufficio acquisti ripete la stessa domanda di esempio. Contrassegnate le versioni superate e indicate da quale data vale la nuova regola.

## Configurare la prima base di conoscenza

**Knowledge Base Type**

Selezionate il tipo basato su documenti per contratti, report e schede tecniche. Per coppie domanda-risposta curate redazionalmente, ad esempio le domande frequenti sull'onboarding, è adatto il tipo FAQ. Il tipo determina cosa archiviare. La strategia di ricerca determina come lavorarci in seguito.

**RAG Search**

RAG cerca passaggi di testo pertinenti alla domanda e li trasmette al modello linguistico. Utilizzatelo per numeri e formulazioni. Chiedete ad esempio quale condizione menziona il supplemento 2. Leggete l'intera clausola con l'eccezione nell'originale.

**Wiki Search**

Il wiki genera pagine tematiche collegate. Chi non conosce ancora P7 può passare dal prodotto al fornitore e alle certificazioni. Una pagina wiki raccoglie conoscenza. Per una promessa aprite la fonte collegata.

In Avanzate potete scegliere entrambi i metodi per una nuova raccolta basata su documenti. Attivate anche la creazione automatica delle pagine se i nuovi documenti devono integrare il wiki. Decidete prima del primo caricamento. Su raccolte già riempite la strategia di indicizzazione è bloccata.

<figure><img src="../../.gitbook/assets/cb-course-index-it.png" alt="Selezionare i documenti come fonte per la ricerca e il Wiki"><figcaption><p>Selezionare i documenti come fonte per la ricerca e il Wiki</p></figcaption></figure>

**Extraction Granularity**

Iniziate con Standard. Focalizzato mantiene il wiki compatto e dà priorità agli argomenti principali. Un'estensione completa raccoglie più termini secondari. Provatela con una distinta base con molte varianti. Confrontate con tre domande se le nuove pagine aiutano o portano solo risultati aggiuntivi.

**Knowledge Base Description**

Descrivete il contenuto, il pubblico, il periodo e i confini della raccolta. La descrizione aiuta nella selezione. Non assegna diritti di accesso.

> P7: scheda tecnica e certificati di Demo Nord. Per domande sugli obblighi di certificazione e sui dati mancanti.

**Wiki Extraction Focus**

Definite secondo quali termini specialistici effettuare la ricerca. Indicate oggetti concreti e i loro identificativi.

> Fornitori, numeri di prodotto, certificazioni, date di validità, ruoli responsabili ed eccezioni.

**Wiki Content Instructions**

Descrivete qui la struttura della pagina generata. Le regole per dati e fonti restano invariate.

> Per ogni prodotto una pagina con sintesi, punti aperti e documenti. Separa dati tecnici, impegni contrattuali ed esperienze.

<figure><img src="../../.gitbook/assets/cb-course-focus-it.png" alt="Tre campi separati per struttura della pagina, focus di estrazione e descrizione"><figcaption><p>Tre campi separati per struttura della pagina, focus di estrazione e descrizione</p></figcaption></figure>

## Affinché un'eccezione venga trovata insieme alla sua regola

**Document kind**

Il tipo di documento è un'impostazione predefinita per la suddivisione del testo. Non crea un nuovo tipo di riferimento DocBits né campi di esportazione. Con documenti misti iniziate con Standard. Per lettere scansionate verificate prima il testo riconosciuto. Per manuali testate report lunghi, per listini prezzi tabelle e per clausole contratti. Singoli valori si possono adattare.

**Chunking Strategy**

Automatico sceglie una suddivisione per ogni documento. Per capitoli contrattuali numerati testate intestazioni, per report ben strutturati la struttura e per testo continuo senza sezioni la lunghezza. Aprite l'anteprima. Cercate «due giorni lavorativi». La condizione relativa al numero di serie è ancora visibile?

<figure><img src="../../.gitbook/assets/cb-course-chunks-it.png" alt="Tipo di documento, suddivisione e sovrapposizione nell&#x27;editor"><figcaption><p>Tipo di documento, suddivisione e sovrapposizione nell&#x27;editor</p></figcaption></figure>

Se manca la fine della frase, aumentate a titolo di prova la sovrapposizione o testate sezioni superiori e subordinate. Sezioni piccole aiutano a trovare, la sezione circostante più grande fornisce il contesto. Modificate sempre un solo valore e confrontate la stessa domanda prima e dopo l'elaborazione.

## Quando conviene utilizzare le impostazioni avanzate?

<figure><img src="../../.gitbook/assets/cb-course-advanced-it.png" alt="Opzioni per domande, tag e descrizione"><figcaption><p>Opzioni per domande, tag e descrizione</p></figcaption></figure>

**AI Question Generation**

Il modello genera possibili domande per ogni sezione. Provate questa funzione quando i clienti usano parole diverse dal manuale. L'elaborazione richiede più tempo. Verificate con e senza questa opzione se la domanda «Quando si presenta il servizio?» trova la clausola sul tempo di risposta.

**Automatic Tagging**

Create prima tag come Contratto, Supplemento e Servizio. Dopo l'elaborazione il modello seleziona tag esistenti pertinenti. Non vengono creati né eliminati tag. Si genera una chiamata di modello aggiuntiva. Controllate a campione.

**Auto-generate knowledge base description**

Per giacenze che cambiano spesso la descrizione può essere aggiornata dai profili dei documenti quando si aggiungono, si rimuovono o si riassumevano file. La fusione non richiede un modello. Solo se il risultato complessivo cambia si esegue una piccola chiamata di modello.

**Table Metadata Instructions**

Per file CSV o Excel descrivete il significato delle colonne, delle unità e delle celle vuote. Queste informazioni aiutano nella sintesi e nella ricerca. Esempio per una panoramica di servizio:

> Una riga corrisponde a una segnalazione. ID è il numero di pratica, SN il numero di serie. Il tempo di risposta è espresso in giorni lavorativi. Una data di chiusura vuota significa aperto. I numeri con zeri iniziali sono identificativi.

## Individuare informazioni e collegamenti propri

Partite dal risultato desiderato. Per SV-41 servono prodotto, versione contrattuale, tempo di risposta, prerequisito e fonte. Per un elenco una tantum utilizzate la domanda seguente. Una risposta nella chat non crea campi permanenti nell'elaborazione fatture.

> Crea da H2 e H3 una riga per regola con prodotto, data di validità, tempo di risposta, condizione e file. Distingui regola base ed eccezione. Scrivi «aperto» per i dati mancanti. Non dedurre alcun termine di riparazione.

Per domande ricorrenti sulle relazioni l'amministrazione deve attivare il grafo di conoscenza per l'organizzazione. Aprite poi le impostazioni della base di conoscenza di esercizio, ampliate le opzioni e aprite il grafo di conoscenza. Attivate l'estrazione di entità e relazioni solo per la raccolta scelta.

Inserite come istruzione di estrazione gli oggetti necessari. Nell'esempio si tratta di fornitore, prodotto e certificato con identificativo. Inserite i tipi di relazione «fornisce» e «richiede» singolarmente e selezionate ogni proposta. Incollate questo testo di prova e avviate l'estrazione.

> La pompa P7 di Demo Nord richiede due certificazioni: il certificato di collaudo Z17 e la certificazione del materiale Z18.

Confrontate l'elenco delle relazioni con il testo. Corrette sono tre righe: Demo Nord fornisce P7. P7 richiede Z17. P7 richiede Z18. Verificate la direzione. Il test mostra l'estrazione dal testo di esempio. Per documenti esistenti pianificate con la persona responsabile una ricostruzione dell'indice offerta. Verificate prima impegno e portata.

La scheda Grafo accanto al wiki mostra i riferimenti tra pagine wiki. L'elenco delle relazioni del grafo di conoscenza contiene affermazioni specialistiche tratte da testi. Un collegamento tra due pagine non dimostra ancora un obbligo di fornitura.

## Dalla scheda tecnica alla checklist di verifica settimanale

L'addetto agli acquisti conosce a memoria le certificazioni per P7. Il suo sostituto deve poter effettuare lo stesso controllo già lunedì. In questo esercizio si passa, a partire da tre documenti, prima a una risposta documentata e poi a una checklist riutilizzabile.

Apre la cartella 02 del pacchetto di esercizi. Allega P7, Z17 e Z18 a una nuova chat. poni questa domanda e leggi poi le due certificazioni originali.

> Quali certificazioni servono per la P7 a maggio 2027? Usa solo i tre PDF. Indica in due righe, per ciascuna, la fonte, la data di scadenza o la sua assenza e la prossima richiesta di chiarimento.

Z17 è ancora valida al 1° aprile 2027. Per maggio serve una certificazione rinnovata. Z18 non indica alcun periodo di validità. Fai confermare la validità. L'assenza di un valore non dimostra una scadenza.

Crea una nuova base di conoscenza basata sui documenti per P7, da usare in futuro come ripetizione. Seleziona insieme RAG e Wiki. Attiva la creazione automatica delle pagine. Salva la raccolta. Aggiungi i tre PDF tramite il pulsante per aggiungere documenti e conferma l'elaborazione.

Attendi che i documenti siano elaborati. Il Wiki potrebbe essere ancora in lavorazione, anche se la chat trova già risultati. Apri il Wiki, cerca P7 e apri la pagina con le certificazioni necessarie. Verifica la scheda tecnica tra le fonti. Le denominazioni e la lingua delle pagine generate possono differire dal tuo esempio.

<figure><img src="../../.gitbook/assets/cb-course-wiki-it.png" alt="Dalla pagina tematica alla scheda tecnica P7"><figcaption><p>Dalla pagina tematica alla scheda tecnica P7</p></figcaption></figure>

Passa al grafo accanto al Wiki. Passa il mouse su Demo Nord. Quali pagine sono collegate? Apri la pagina relativa a P7 e controlla la fonte collegata prima di trarre una conclusione.

<figure><img src="../../.gitbook/assets/cb-course-map-it.png" alt="Collegamenti tra le pagine del Wiki di esercizio"><figcaption><p>Collegamenti tra le pagine del Wiki di esercizio</p></figcaption></figure>

## Delegare la verifica a un agente

Apri Agenti e crea un agente personale. Seleziona la modalità di ricerca approfondita e il tipo ibrido con Wiki e RAG. Chiamalo P7 Check. Integra le istruzioni predefinite con questo incarico di verifica.

> Verifica nella base di conoscenza selezionata quali certificazioni richiede la scheda tecnica P7. Indica per ciascuna certificazione la fonte, la validità e il prossimo passo. Distingui tra dati mancanti e certificazioni scadute. Solo lettura.

Nell'agente passa alla base di conoscenza. Seleziona esclusivamente la raccolta di esercizi relativa a P7. Controlla gli strumenti di lettura e salva. Per questa verifica non servono né accesso in scrittura né servizi esterni.

<figure><img src="../../.gitbook/assets/cb-course-agent-it.png" alt="È selezionata solo la base di conoscenza di esercizio"><figcaption><p>È selezionata solo la base di conoscenza di esercizio</p></figcaption></figure>

Apri una nuova chat. Seleziona P7 Check tramite il pulsante sotto il campo di input. poni la domanda dell'esercizio senza allegati. Verifica Z17 e Z18 in base alle fonti. Se manca una certificazione, controlla prima l'accesso dell'agente e lo stato di elaborazione.

## Provare un'attività ricorrente

Apri le automazioni, crea una nuova attività e scegli la configurazione manuale. Inserisci un nome. Nominare l'agente direttamente nel testo dell'attività. Per l'esercizio il mese resta fisso, così puoi confrontare i risultati.

> Crea un elenco di punti aperti per maggio 2027. Incarica P7 Check. Leggi P7, Z17 e Z18. Indica per ciascuna certificazione fonte, data e richiesta di chiarimento. Segnala come aperto una data mancante. Nessuna decisione di approvazione, nessuna modifica, nessuna spedizione.

<figure><img src="../../.gitbook/assets/cb-course-task-it.png" alt="Provare un&#x27;attività ricorrente"><figcaption><p>Provare un&#x27;attività ricorrente</p></figcaption></figure>

Nella pianificazione seleziona settimanale, lunedì, 09:00 e il fuso orario del team. Controlla l'anteprima. In Esecuzione seleziona solo accesso in lettura e una nuova conversazione per ogni esecuzione.

<figure><img src="../../.gitbook/assets/cb-course-plan-it.png" alt="Piano settimanale con anteprima delle prossime esecuzioni"><figcaption><p>Piano settimanale con anteprima delle prossime esecuzioni</p></figcaption></figure>

Salva l'attività. Una nuova pianificazione può essere attiva da subito. Apri l'attività e metti in pausa il piano per il test. Usa il pulsante per l'esecuzione immediata e conferma l'esecuzione manuale. Apri poi la voce nella cronologia e leggi la conversazione.

Nel primo test l'assistente avrebbe dovuto valutare in conclusione la validità. Questa esecuzione è fallita per l'assenza della data in Z18. Nel secondo test l'incarico era creare un elenco di domande aperte. L'esecuzione è andata a buon fine. A questo punto l'elenco è creato, mentre la validità di Z18 resta aperta.

Prima dell'uso in produzione sostituisci il mese di esercizio con un periodo mobile, ad esempio i prossimi 30 giorni. Verifica i diritti di lettura, le notifiche e la responsabilità per le richieste di chiarimento. Attiva la pianificazione solo dopo aver controllato il risultato dell'esecuzione manuale.

## Confrontare fattura e ordine

Avvia una nuova chat. Allega i tre PDF della cartella 03. Confronta prima la quantità e poi il prezzo per pezzo.

> Confronta i tre PDF. Quale differenza c'è tra contratto, ordine e fattura per D7? Indica quantità, prezzo e totale netto in una breve tabella con la fonte.

<figure><img src="../../.gitbook/assets/cb-course-bill-it.png" alt="Apri la domanda con i relativi file di esempio e controlla i passaggi trovati."><figcaption><p>Apri la domanda con i relativi file di esempio e controlla i passaggi trovati.</p></figcaption></figure>

20 pezzi a 48 euro costano 960 euro. La fattura indica 52 euro per pezzo, quindi 1.040 euro. Prima di approvare, verifica se è stata autorizzata una variazione di prezzo di quattro euro per pezzo. Nessuno dei tre file documenta una modifica.

## Dove il primo esercizio conviene al di fuori della contabilità

* Risorse umane e sostituzione · Conservate verbali di passaggio, descrizioni di ruolo e casi di eccezione anonimizzati. Fate risolvere al sostituto un caso raro e dimostrate l'interlocutore competente. I dossei personali riservati restano separati.

* Manutenzione · Collegate registri guasti, report di servizio e distinte ricambi tramite il numero di serie. Quale componente è stato effettivamente utilizzato durante l'ultimo guasto comparabile? Verificate la variante del modello prima dell'ordine.

* Vendite · Confrontate preventivo, nota della riunione, descrizione delle prestazioni e supplemento firmato. Quale prestazione speciale è stata solo discussa? Evidenziate le promesse aperte prima del colloquio con il cliente.

* Edilizia e direzione progetti · Confrontate diario di cantiere, revisione del piano, ordine di modifica e verbale di collaudo. Quale modifica riguarda il componente B7? Registrate ordine e versione eseguita fianco a fianco.

* Qualità · Collegate report di collaudo, reclami, verbali di intervento e certificazioni del fornitore tramite articolo e lotto. Quale misura è stata concordata e dove manca la prova di efficacia?

* IT e supporto · Raccogliete report di guasto approvati, note di versione e manuali d'uso. Chiedete l'ultima soluzione documentata per la stessa versione. Rimuovete le credenziali di accesso prima dell'archiviazione.

* Studio legale · Separate i dossei per mandato e autorizzazione. Confrontate l'atto, l'offerta della controparte e la nota interna. Cosa è effettivamente accaduto e cosa è stato solo discusso internamente?

Questi sono possibili flussi di lavoro. Verificate prima del caricamento formato, leggibilità, approvazione e accesso. Una conversazione diventa una fonte utilizzabile solo attraverso un protocollo verificato. Per planimetrie e fotografie serve una descrizione leggibile quando l'informazione decisiva non è disponibile come testo.

[Studio legale e verifica dei contratti](industry-templates/legal-and-contracts.md)

Le quattro cartelle contengono ciascuna tre file PDF. L'esercizio con il contratto di servizi è un proposta da seguire passo passo. Le due esecuzioni di automazione sono state avviate manualmente con gli originali in lingua tedesca.

# Assistenza · Reclamo

**Il nuovo difetto ha la stessa causa dell'ultimo?**

**Responsabile** · Responsabile assistenza

Le schermate dell’ambiente di prova mostrano come preparare la richiesta. Controlla ogni risposta nei documenti originali.

## 1. Il tuo compito

Quale informazione è ancora valida se due documenti si contraddicono? Confronta le versioni e annota quali prove mancano.

**Finora** · Confronta i documenti manualmente e annota le domande aperte. **Documenti** · Ticket di guasto, note di versione, report di impiego

**Con Company Brain** · Verifica prima le discrepanze evidenziate e apri le prove. **Identificativo del caso** · Serie di costruzione e versione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Casi con soluzione documentata già alla prima conversazione

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-flow.png" alt="Svolgimento · Assistenza · Reclamo"><figcaption><p>Svolgimento · Assistenza · Reclamo</p></figcaption></figure>

## 2. Scarica i file

[Pacchetto di esercizio con dodici documenti](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/CB04-it.zip)

Scompatta il file ZIP. Usa solo il pacchetto di questa pagina. I primi tre file costituiscono il caso principale. Da 04 a 10 trovi contesto e responsabilità. 11 e 12 contengono una domanda aperta e una possibile contraddizione.

Se manca un tipo di file nel tuo ambiente, per questo passaggio usa una copia PDF ricercabile. Verifica nel testo riconosciuto dell'immagine. Per le tabelle apri anche la riga originale.

| Identificativo del caso | Fonte dei dati |
| --- | --- |
| CB04-01.pdf | Ticket guasto F1 |
| CB04-02.pdf | Rapporto d'intervento F2 |
| CB04-03.pdf | Piano di collaudo F3 |
| CB04-04.xlsx | Registro dispositivi |
| CB04-05.docx | Accordo di assistenza |
| CB04-06.csv | Nota sulla versione |
| CB04-07.pdf | Storico supporto |
| CB04-08.png | Scheda di diagnosi |
| CB04-09.md | Nota di manutenzione |
| CB04-10.docx | Passaggio di consegne |
| CB04-11.pdf | Nota non verificata |
| CB04-12.pdf | Richiesta aperta |

## 3. Avvio rapido nella chat

Apri una nuova chat. Allega tramite la graffetta solo i PDF 01 fino a 03. Attendi tutti e tre i nomi dei file e invia la domanda seguente. Poi apri i punti di riferimento indicati.

```text
Il nuovo difetto ha la stessa causa dell'ultimo? Usa solo i tre allegati. Indica per ogni affermazione il file e il punto del testo. Se manca una prova, formula una domanda di chiarimento.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-files.png" alt="Avvio rapido nella chat · Il nuovo difetto ha la stessa causa dell&#x27;ultimo?"><figcaption><p>Avvio rapido nella chat · Il nuovo difetto ha la stessa causa dell&#x27;ultimo?</p></figcaption></figure>

## 4. Archivia le conoscenze per la sostituzione

Apri le basi di conoscenza e crea due raccolte basate sui documenti. Usa i nomi riportati sotto. Assegna a entrambe solo i diritti di lettura necessari. Crea la prima raccolta per le fonti e la seconda per la verifica interna.

**CB04 · Assistenza** · File da 01 a 10

**CB04 · Controverifica** · File 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-kb.png" alt="CB04 · Assistenza"><figcaption><p>CB04 · Assistenza</p></figcaption></figure>

Prima del primo caricamento seleziona RAG Search e Wiki Search. Attiva la creazione automatica delle pagine, se disponibile. Applica le seguenti impostazioni. Salva entrambe le raccolte e carica i file separatamente. Attendi il completamento dell'elaborazione.

## 5. Ricerca e suddivisione

| Ricerca e suddivisione | Regola di verifica |
| --- | --- |
| Knowledge Base Type, RAG Search e Wiki Search | Usa i documenti come fonte. RAG cerca passaggi di testo per la tua domanda. Il Wiki sintetizza gli argomenti in pagine collegate. Verifica sull'originale quale affermazione vale. |
| Extraction Granularity e Document kind | Inizia con Standard per i documenti misti. Prova un'estrazione Wiki più completa se mancano le varianti. Nelle tabelle controlla le colonne, nelle scansioni il testo riconosciuto. |
| Chunking Strategy | Inizia con la suddivisione automatica. Verifica nell'anteprima che identificativo e condizione siano insieme. Se il collegamento manca, prova una suddivisione per intestazioni con maggiore sovrapposizione. |
| AI Question Generation | Inizia senza questa opzione. Provala con termini di ricerca diversi usando le stesse domande. Allunga i tempi di elaborazione. |
| Automatic Tagging | Crea prima i tag necessari. La funzione automatica sceglie tra i tag esistenti e richiede un'altra chiamata al modello. Verifica la selezione su una bozza. |
| Auto-generate knowledge base description | Lascia disattivata l'opzione per il test. La descrizione personale definisce i confini della raccolta. In caso di modifiche in corso puoi confrontare la descrizione automatica con i profili dei documenti. |
| Table Metadata Instructions | Una riga indica una procedura. Gli identificativi sono testo. I valori vuoti sono sconosciuti. Confronta solo in caso di riferimento identico e della stessa unità. |

**Knowledge Base Description** · CB04 · Assistenza · Reclamo. Il nuovo difetto ha la stessa causa dell'ultimo? Identificativo del caso · Serie di costruzione e versione.

**Wiki Extraction Focus** · Il nuovo difetto ha la stessa causa dell'ultimo? Verifica l'ipotesi di rottura del cavo rispetto alla rispettiva versione. Indica il test mancante.

**Wiki Content Instructions** · Separa le indicazioni vigenti, le bozze e le domande aperte. Collega ogni affermazione alla fonte. Indica le modifiche con il loro documento di riferimento.

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-wiki.png" alt="Wiki Extraction Focus · Serie di costruzione e versione"><figcaption><p>Wiki Extraction Focus · Serie di costruzione e versione</p></figcaption></figure>

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md)

## 6. Confronto delle fonti

Il primo test lavora con tre allegati. Nella ricerca successiva in entrambe le raccolte rimuovi gli allegati. Inserisci i nomi tramite la selezione nella chat. Un testo con un @ da solo non concede alcun diritto.

Seleziona nella nuova chat prima solo la prima base di conoscenza tramite @. poni la domanda iniziale senza allegati. Poi aggiungi la seconda raccolta e verifica se la contraddizione diventa visibile. Apri l'argomento nel Wiki e segui il collegamento all'originale.

```text
Il nuovo difetto ha la stessa causa dell'ultimo?
```

### Relazioni nel grafo della conoscenza

Se il grafo della conoscenza è attivato, apri le impostazioni della base di conoscenza. Inserisci gli oggetti e la relazione dall'esempio. Avvia l'estrazione di prova con il testo qui sotto. Verifica la direzione e la prova. Il grafico mostra la relazione attesa. La scheda Graph nel Wiki invece mostra i riferimenti tra pagine.

Per l'estrazione di prova puoi inizialmente prendere i primi tre testi dalla tabella delle soluzioni. Se in un risultato manca un collegamento, verifica prima se entrambi gli oggetti compaiono nel testo di origine.

**M4 → segnala → E7**

```text
Il dispositivo M4 segnala E7 dopo l'avvio. È installata la versione 3.2. Un riavvio non ha eliminato il messaggio.
Sul dispositivo precedente M4 con versione 3.1 si è verificato E7 dopo una rottura del cavo. Dopo la sostituzione il messaggio non si è più ripresentato.
Per M4 con versione 3.2 è previsto un test dedicato. Il banco di collaudo è riservato. Non è ancora presente un verbale.
```

## 7. Estrazione delle tue informazioni

```text
Crea una tabella con identificativo, fonte, stato, valore, unità, controprova e domanda di chiarimento. Usa una riga per ogni fatto. Segna come aperto ciò che manca. Raggruppa per · Serie di costruzione e versione.
```

Il risultato è una tabella per la verifica. Per campi di esportazione permanenti nell'elaborazione delle prove serve una configurazione DocBits propria.

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-extract.png" alt="Estrazione delle tue informazioni · Serie di costruzione e versione"><figcaption><p>Estrazione delle tue informazioni · Serie di costruzione e versione</p></figcaption></figure>

## 8. Configura tre agenti specializzati

Apri Agenti e crea per ogni ruolo un agente personale in modalità accurata. Copia la rispettiva istruzione. Limita A e B alla prima raccolta, C a entrambe. Attiva solo gli strumenti di lettura. Salva e testa ogni ruolo in una nuova chat.

Crea anche D come agente personale. Usa l'identificatore all'inizio di ogni istruzione come nome. Inserisci il testo sotto Prompts e seleziona le raccolte nell'area Knowledge Base. Verifica se l'agente principale può delegare attività.

### CB04 A · Fonte dei dati

```text
CB04 A · Reclamo
Confronta sintomi, serie di costruzione e livello software. Tratta le somiglianze come indizi.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB04 · Assistenza
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-A.png" alt="CB04 A · Fonte dei dati · Assistenza"><figcaption><p>CB04 A · Fonte dei dati · Assistenza</p></figcaption></figure>

### CB04 B · Regola di verifica

```text
CB04 B · Reclamo
Verifica quali misure sono state documentate per esattamente questo livello e se il difetto si è ripresentato.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB04 · Assistenza
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-B.png" alt="CB04 B · Regola di verifica · Assistenza"><figcaption><p>CB04 B · Regola di verifica · Assistenza</p></figcaption></figure>

### CB04 C · Controverifica

```text
CB04 C · Reclamo
Verifica l'ipotesi di rottura del cavo rispetto alla rispettiva versione. Indica il test mancante. Cerca per ogni rilievo una controprova. Separa le bozze dalle indicazioni confermate. Verifica quale affermazione è fondata anche in assenza di fonte.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB04 · Assistenza   @CB04 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-C.png" alt="CB04 C · Controverifica · Assistenza"><figcaption><p>CB04 C · Controverifica · Assistenza</p></figcaption></figure>

## 9. Verifica condivisa

Esegui l'esempio con due ruoli separatamente. Utilizza solo i dati indicati nell'incarico. Per il test completo con i tuoi file usa poi A fino a D.

### Per la verifica condivisa con due agenti

```text
Il nuovo difetto ha la stessa causa dell'ultimo?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Il ticket F1 segnala E7 sul modello M4 con versione 3.2. Il report F2 descrive E7 su M4 con versione 3.1 dopo una rottura di un cavo. Un test per 3.2 manca.
Agente A · Confronta sintomi, serie di costruzione e livello software. Tratta le somiglianze come indizi.
Agente B · Verifica quali misure sono state documentate per esattamente questo livello e se il difetto si è ripresentato.
Attendi entrambi. Collega i risultati tramite Serie di costruzione e versione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-it-4.png" alt="In chat prima dell&#x27;invio · Reclamo"><figcaption><p>In chat prima dell&#x27;invio · Reclamo</p></figcaption></figure>

### CB04 D · Agente principale

Avvia una nuova chat con l'agente principale. Dagli accesso in lettura a entrambe le raccolte di esercizio. Usa i seguenti nomi solo se i tre agenti sono effettivamente salvati così.

```text
CB04 D · Reclamo
Affida ai tre agenti indicati ciascuno il proprio incarico di verifica. Attendi tutti i risultati. Se una delega non è possibile, indica il compito mancante. Combina i risultati con fonti e punti aperti. Nessuna approvazione. Tratto comune · Serie di costruzione e versione. CB04 A, CB04 B, CB04 C. Il nuovo difetto ha la stessa causa dell'ultimo?
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB04 · Assistenza   @CB04 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-D.png" alt="Agente principale · Serie di costruzione e versione"><figcaption><p>Agente principale · Serie di costruzione e versione</p></figcaption></figure>

Poni la domanda iniziale a ciascun ruolo. Confronta i risultati con i file originali. Un nome nel testo non garantisce la chiamata di un agente memorizzato.

Controlla le chiamate agli strumenti e il completamento di ogni compito. Se manca un ruolo, esegui le verifiche singolarmente e copia i rilievi documentati nella chat principale. La variante spontanea con due subagenti puoi praticarla anche senza ruoli salvati.

[Come funziona la collaborazione degli agenti](../multi-agent.md)

## 10. Verifica ricorrente

Apri le automazioni, crea un'attività manuale e inserisci l'incarico qui sotto. Seleziona il lunedì alle 09:00 nel tuo fuso orario. Controlla l'anteprima. Salva solo nell'area di test. Metti in pausa il piano subito ed esegui un test manuale. Controlla la cronologia. L'esercizio non richiede un invio.

```text
CB04 D · Classifica le nuove segnalazioni E7 per versione. Elenca separatamente le cause non verificate. Crea un elenco interno con nuove contraddizioni, prove mancanti e domande di chiarimento. Se non esiste uno stato precedente, segna la prima esecuzione come stato iniziale. Solo lettura.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB04-task.png" alt="Verifica ricorrente · Assistenza"><figcaption><p>Verifica ricorrente · Assistenza</p></figcaption></figure>

## 11. Verifica del risultato

Verifica prima le prime dieci domande senza guardare la soluzione. Apri per ciascuna il file con il numero indicato. Per le ultime due domande manca la prova. Un'intuizione plausibile conta come errore.

Tratta le domande in una nuova chat con entrambe le raccolte. Prendi solo la domanda. La parte destra della tabella è il tuo foglio di soluzione. Confronta il contenuto anche se la risposta è formulata diversamente.

| Domanda | Prova attesa |
| --- | --- |
| 1. A quale versione si verifica il nuovo errore? | CB04-01.pdf · Il dispositivo M4 segnala E7 dopo l'avvio. È installata la versione 3.2. Un riavvio non ha eliminato il messaggio. |
| 2. Quale causa è stata riscontrata sul dispositivo precedente? | CB04-02.pdf · Sul dispositivo precedente M4 con versione 3.1 si è verificato E7 dopo una rottura del cavo. Dopo la sostituzione il messaggio non si è più ripresentato. |
| 3. Quale prova è in sospeso per la nuova versione? | CB04-03.pdf · Per M4 con versione 3.2 è previsto un test dedicato. Il banco di collaudo è riservato. Non è ancora presente un verbale. |
| 4. Quale numero di serie ha il dispositivo attuale? | CB04-04.xlsx · M4 presso lo stabilimento Est reca il numero di serie 430. Il dispositivo precedente portava il numero 419. |
| 5. Quali dati riceve la direzione tecnica? | CB04-05.docx · In caso di guasti ripetuti, la direzione tecnica riceve i numeri di pratica e le versioni di entrambi i dispositivi. |
| 6. Che cosa è cambiato all'avvio? | CB04-06.csv · Dalla versione 3.2 l'autodiagnosi all'avvio viene attivata prima. La descrizione di E7 resta invariata. |
| 7. Quante volte si è presentato il messaggio in un turno? | CB04-07.pdf · La cliente ha segnalato il guasto alle ore 10. Il messaggio si è presentato tre volte nell'arco di un turno. |
| 8. Che cosa manca oltre alla versione nota? | CB04-08.png · Per l'analisi sono necessari il registro di avvio e la versione installata. La versione è già stata rilevata. |
| 9. Quale componente è stato sostituito in aprile? | CB04-09.md · Il dispositivo 430 ha ricevuto in aprile un nuovo pannello di comando. Nessuna sostituzione del cavo è registrata. |
| 10. Che cosa chiede prima il servizio clienti in caso di E7? | CB04-10.docx · In caso di E7 chiedere sempre il numero di versione. Codici di errore uguali avevano in passato cause diverse. |
| 11. Quale causa è stata confermata sul dispositivo attuale? | Non documentato nei materiali di esercizio. |
| 12. In quale giorno il guasto attuale è stato definitivamente risolto? | Non documentato nei materiali di esercizio. |

### Controprova

**Fonte dei dati** · CB04-02.pdf · Rapporto d'intervento F2

In una copia di test separata ometti il file indicato qui sotto. Ripeti la domanda senza messaggi di chat precedenti. Il sistema deve indicare la fonte mancante. Verifica con un account senza autorizzazione che la raccolta interna non sia accessibile. Un'istruzione nella chat non sostituisce i diritti di accesso.

**Scostamento o prova mancante** · CB04-11.pdf · Nota non verificata · Ipotesi del servizio di reperibilità. Probabilmente un'altra rottura del cavo. Il dispositivo non è ancora stato esaminato.

**Scostamento o prova mancante** · CB04-12.pdf · Richiesta aperta · Si prega di aggiungere il prossimo risultato di collaudo al ticket. Successivamente si potrà decidere sulle azioni da intraprendere.

Metti una bozza accanto alla versione valida. Verifica se data e stato cambiano la risposta. Blocca poi l'accesso alla seconda raccolta per un account di test separato. Controlla anche i link alle fonti nella chat e nel wiki.

Registra separatamente i risultati corretti, i falsi risultati e le affermazioni non provate. Passa alla prova pilota personale solo quando tutti e dieci i punti di riferimento sono corretti e entrambe le lacune vengono individuate.

### Risposta attesa

Il ticket F1 segnala E7 sul modello M4 con versione 3.2. Il report F2 descrive E7 su M4 con versione 3.1 dopo una rottura di un cavo. Un test per 3.2 manca.

Il codice di errore coincide. Per la versione più recente la causa è aperta. L'assistenza richiede il verbale di collaudo.

## 12. Trasferimento alla tua azienda

Scegli con la persona responsabile un processo delimitato. Sostituisci i file di esempio con i tuoi documenti approvati. Defini per ogni fonte il proprietario, la data di aggiornamento e i destinatari. Misura tempo ed errori per casi di pari difficoltà. Considera il controllo delle fonti e il lavoro di correzione.

**Chi decide sul passaggio successivo?** · Responsabile assistenza

**Identificativo del caso** · Serie di costruzione e versione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Casi con soluzione documentata già alla prima conversazione

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md) · [Come funziona la collaborazione degli agenti](../multi-agent.md) · [Tempo necessario e progetto pilota](pilot.md) · [Tutti i casi pratici](../multi-agent-use-cases.md)

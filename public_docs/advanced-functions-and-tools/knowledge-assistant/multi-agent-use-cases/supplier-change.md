# Acquisti · Cambio fornitore

**Quali componenti dovremmo ricontrollare in caso di conversione?**

**Responsabile** · Acquisti e responsabilità qualità

Le schermate dell’ambiente di prova mostrano come preparare la richiesta. Controlla ogni risposta nei documenti originali.

## 1. Il tuo compito

Quale informazione è ancora valida se due documenti si contraddicono? Confronta le versioni e annota quali prove mancano.

**Finora** · Confronta i documenti manualmente e annota le domande aperte. **Documenti** · Distinta base, notifica di modifica, lista di approvazione

**Con Company Brain** · Verifica prima le discrepanze evidenziate e apri le prove. **Identificativo del caso** · Articolo e revisione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Articoli senza prova corrispondente

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-flow.png" alt="Svolgimento · Acquisti · Cambio fornitore"><figcaption><p>Svolgimento · Acquisti · Cambio fornitore</p></figcaption></figure>

## 2. Scarica i file

[Pacchetto di esercizio con dodici documenti](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/CB01-it.zip)

Scompatta il file ZIP. Usa solo il pacchetto di questa pagina. I primi tre file costituiscono il caso principale. Da 04 a 10 trovi contesto e responsabilità. 11 e 12 contengono una domanda aperta e una possibile contraddizione.

Se manca un tipo di file nel tuo ambiente, per questo passaggio usa una copia PDF ricercabile. Verifica nel testo riconosciuto dell'immagine. Per le tabelle apri anche la riga originale.

| Identificativo del caso | Fonte dei dati |
| --- | --- |
| CB01-01.pdf | Distinta base S1 |
| CB01-02.pdf | Comunicazione di modifica S2 |
| CB01-03.pdf | Lista di approvazione S3 |
| CB01-04.xlsx | Anagrafica articolo |
| CB01-05.docx | Contratto quadro |
| CB01-06.csv | Offerta di prezzo |
| CB01-07.pdf | Ricevimento merci |
| CB01-08.png | Istruzione di collaudo |
| CB01-09.md | Piano di consegna |
| CB01-10.docx | Nota di passaggio |
| CB01-11.pdf | Richiesta a Südform |
| CB01-12.pdf | Bozza non verificata |

## 3. Avvio rapido nella chat

Apri una nuova chat. Allega tramite la graffetta solo i PDF 01 fino a 03. Attendi tutti e tre i nomi dei file e invia la domanda seguente. Poi apri i punti di riferimento indicati.

```text
Quali componenti dovremmo ricontrollare in caso di conversione? Usa solo i tre allegati. Indica per ogni affermazione il file e il punto del testo. Se manca una prova, formula una domanda di chiarimento.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-files.png" alt="Avvio rapido nella chat · Quali componenti dovremmo ricontrollare in caso di conversione?"><figcaption><p>Avvio rapido nella chat · Quali componenti dovremmo ricontrollare in caso di conversione?</p></figcaption></figure>

## 4. Archivia le conoscenze per la sostituzione

Apri le basi di conoscenza e crea due raccolte basate sui documenti. Usa i nomi riportati sotto. Assegna a entrambe solo i diritti di lettura necessari. Crea la prima raccolta per le fonti e la seconda per la verifica interna.

**CB01 · Acquisti** · File da 01 a 10

**CB01 · Controverifica** · File 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-kb.png" alt="CB01 · Acquisti"><figcaption><p>CB01 · Acquisti</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Acquisti · Cambio fornitore. Quali componenti dovremmo ricontrollare in caso di conversione? Identificativo del caso · Articolo e revisione.

**Wiki Extraction Focus** · Quali componenti dovremmo ricontrollare in caso di conversione? Cerca un'approvazione con esattamente la stessa revisione e lo stesso fornitore. L'approvazione precedente è sufficiente?

**Wiki Content Instructions** · Separa le indicazioni vigenti, le bozze e le domande aperte. Collega ogni affermazione alla fonte. Indica le modifiche con il loro documento di riferimento.

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-wiki.png" alt="Wiki Extraction Focus · Articolo e revisione"><figcaption><p>Wiki Extraction Focus · Articolo e revisione</p></figcaption></figure>

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md)

## 6. Confronto delle fonti

Il primo test lavora con tre allegati. Nella ricerca successiva in entrambe le raccolte rimuovi gli allegati. Inserisci i nomi tramite la selezione nella chat. Un testo con un @ da solo non concede alcun diritto.

Seleziona nella nuova chat prima solo la prima base di conoscenza tramite @. poni la domanda iniziale senza allegati. Poi aggiungi la seconda raccolta e verifica se la contraddizione diventa visibile. Apri l'argomento nel Wiki e segui il collegamento all'originale.

```text
Quali componenti dovremmo ricontrollare in caso di conversione?
```

### Relazioni nel grafo della conoscenza

Se il grafo della conoscenza è attivato, apri le impostazioni della base di conoscenza. Inserisci gli oggetti e la relazione dall'esempio. Avvia l'estrazione di prova con il testo qui sotto. Verifica la direzione e la prova. Il grafico mostra la relazione attesa. La scheda Graph nel Wiki invece mostra i riferimenti tra pagine.

Per l'estrazione di prova puoi inizialmente prendere i primi tre testi dalla tabella delle soluzioni. Se in un risultato manca un collegamento, verifica prima se entrambi gli oggetti compaiono nel testo di origine.

**D7/B → sostituisce → D7/A**

```text
Il gruppo di montaggio G4 contiene la guarnizione D7/A. Per ogni gruppo è previsto un pezzo.
Dal lotto 41 la guarnizione D7/B sostituisce la precedente guarnizione D7/A in G4. Il disegno resta invariato.
Verificato e approvato è esclusivamente l'articolo D7 nella revisione A. L'approvazione vale per il fornitore attuale Nordwerk.
```

## 7. Estrazione delle tue informazioni

```text
Crea una tabella con identificativo, fonte, stato, valore, unità, controprova e domanda di chiarimento. Usa una riga per ogni fatto. Segna come aperto ciò che manca. Raggruppa per · Articolo e revisione.
```

Il risultato è una tabella per la verifica. Per campi di esportazione permanenti nell'elaborazione delle prove serve una configurazione DocBits propria.

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-extract.png" alt="Estrazione delle tue informazioni · Articolo e revisione"><figcaption><p>Estrazione delle tue informazioni · Articolo e revisione</p></figcaption></figure>

## 8. Configura tre agenti specializzati

Apri Agenti e crea per ogni ruolo un agente personale in modalità accurata. Copia la rispettiva istruzione. Limita A e B alla prima raccolta, C a entrambe. Attiva solo gli strumenti di lettura. Salva e testa ogni ruolo in una nuova chat.

Crea anche D come agente personale. Usa l'identificatore all'inizio di ogni istruzione come nome. Inserisci il testo sotto Prompts e seleziona le raccolte nell'area Knowledge Base. Verifica se l'agente principale può delegare attività.

### CB01 A · Fonte dei dati

```text
CB01 A · Cambio fornitore
Metti in corrispondenza i numeri articolo vecchi e nuovi. Segna le corrispondenze non chiarite.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB01 · Acquisti
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-A.png" alt="CB01 A · Fonte dei dati · Acquisti"><figcaption><p>CB01 A · Fonte dei dati · Acquisti</p></figcaption></figure>

### CB01 B · Regola di verifica

```text
CB01 B · Cambio fornitore
Determina a quale numero articolo e revisione si riferisce ogni approvazione.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB01 · Acquisti
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-B.png" alt="CB01 B · Regola di verifica · Acquisti"><figcaption><p>CB01 B · Regola di verifica · Acquisti</p></figcaption></figure>

### CB01 C · Controverifica

```text
CB01 C · Cambio fornitore
Cerca un'approvazione con esattamente la stessa revisione e lo stesso fornitore. L'approvazione precedente è sufficiente? Cerca per ogni rilievo una controprova. Separa le bozze dalle indicazioni confermate. Verifica quale affermazione è fondata anche in assenza di fonte.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB01 · Acquisti   @CB01 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-C.png" alt="CB01 C · Controverifica · Acquisti"><figcaption><p>CB01 C · Controverifica · Acquisti</p></figcaption></figure>

## 9. Verifica condivisa

Esegui l'esempio con due ruoli separatamente. Utilizza solo i dati indicati nell'incarico. Per il test completo con i tuoi file usa poi A fino a D.

### Per la verifica condivisa con due agenti

```text
Quali componenti dovremmo ricontrollare in caso di conversione?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
La distinta base S1 indica D7/A. La modifica S2 sostituisce D7/A con D7/B. L'approvazione S3 indica solo D7/A.
Agente A · Metti in corrispondenza i numeri articolo vecchi e nuovi. Segna le corrispondenze non chiarite.
Agente B · Determina a quale numero articolo e revisione si riferisce ogni approvazione.
Attendi entrambi. Collega i risultati tramite Articolo e revisione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-it-1.png" alt="In chat prima dell&#x27;invio · Cambio fornitore"><figcaption><p>In chat prima dell&#x27;invio · Cambio fornitore</p></figcaption></figure>

### CB01 D · Agente principale

Avvia una nuova chat con l'agente principale. Dagli accesso in lettura a entrambe le raccolte di esercizio. Usa i seguenti nomi solo se i tre agenti sono effettivamente salvati così.

```text
CB01 D · Cambio fornitore
Affida ai tre agenti indicati ciascuno il proprio incarico di verifica. Attendi tutti i risultati. Se una delega non è possibile, indica il compito mancante. Combina i risultati con fonti e punti aperti. Nessuna approvazione. Tratto comune · Articolo e revisione. CB01 A, CB01 B, CB01 C. Quali componenti dovremmo ricontrollare in caso di conversione?
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB01 · Acquisti   @CB01 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-D.png" alt="Agente principale · Articolo e revisione"><figcaption><p>Agente principale · Articolo e revisione</p></figcaption></figure>

Poni la domanda iniziale a ciascun ruolo. Confronta i risultati con i file originali. Un nome nel testo non garantisce la chiamata di un agente memorizzato.

Controlla le chiamate agli strumenti e il completamento di ogni compito. Se manca un ruolo, esegui le verifiche singolarmente e copia i rilievi documentati nella chat principale. La variante spontanea con due subagenti puoi praticarla anche senza ruoli salvati.

[Come funziona la collaborazione degli agenti](../multi-agent.md)

## 10. Verifica ricorrente

Apri le automazioni, crea un'attività manuale e inserisci l'incarico qui sotto. Seleziona il lunedì alle 09:00 nel tuo fuso orario. Controlla l'anteprima. Salva solo nell'area di test. Metti in pausa il piano subito ed esegui un test manuale. Controlla la cronologia. L'esercizio non richiede un invio.

```text
CB01 D · Verifica ad ogni nuova revisione l'approvazione ed elenca gli articoli non chiari. Crea un elenco interno con nuove contraddizioni, prove mancanti e domande di chiarimento. Se non esiste uno stato precedente, segna la prima esecuzione come stato iniziale. Solo lettura.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB01-task.png" alt="Verifica ricorrente · Acquisti"><figcaption><p>Verifica ricorrente · Acquisti</p></figcaption></figure>

## 11. Verifica del risultato

Verifica prima le prime dieci domande senza guardare la soluzione. Apri per ciascuna il file con il numero indicato. Per le ultime due domande manca la prova. Un'intuizione plausibile conta come errore.

Tratta le domande in una nuova chat con entrambe le raccolte. Prendi solo la domanda. La parte destra della tabella è il tuo foglio di soluzione. Confronta il contenuto anche se la risposta è formulata diversamente.

| Domanda | Prova attesa |
| --- | --- |
| 1. Quale revisione è indicata nella distinta base originale? | CB01-01.pdf · Il gruppo di montaggio G4 contiene la guarnizione D7/A. Per ogni gruppo è previsto un pezzo. |
| 2. Dal quale lotto è prevista D7/B? | CB01-02.pdf · Dal lotto 41 la guarnizione D7/B sostituisce la precedente guarnizione D7/A in G4. Il disegno resta invariato. |
| 3. Quale revisione copre l'approvazione documentata? | CB01-03.pdf · Verificato e approvato è esclusivamente l'articolo D7 nella revisione A. L'approvazione vale per il fornitore attuale Nordwerk. |
| 4. Per cosa sta la lettera dopo la barra obliqua? | CB01-04.xlsx · La guarnizione D7 appartiene al gruppo merceologico 04. La lettera dopo la barra obliqua indica la revisione. |
| 5. Chi conferma la verifica? | CB01-05.docx · Il nuovo fornitore Südform comunica per iscritto le modifiche prima della prima consegna. L'ufficio qualità conferma la verifica per ciascuna revisione. |
| 6. Quale quantità minima vale per il prezzo offerto? | CB01-06.csv · Südform offre D7/B a partire da 200 pezzi a 46 EUR per pezzo. Il tempo di consegna è di 15 giorni lavorativi. |
| 7. Quale stato ha la consegna di campione? | CB01-07.pdf · Alla consegna di campione M8 sono arrivate cinque parti con la designazione D7/B. La consegna è bloccata. |
| 8. Quale referto richiede la procedura di collaudo? | CB01-08.png · Per ogni nuova revisione il laboratorio di collaudo deve redigere un referto del materiale. Un semplice confronto dimensionale non è sufficiente. |
| 9. Per quale linea è destinato il primo lotto modificato? | CB01-09.md · Il lotto 41 è pianificato per la linea 3. Prima della messa a disposizione l'ufficio acquisti verifica l'annotazione di blocco. |
| 10. Quale soprannome usa l'ufficio acquisti? | CB01-10.docx · In acquisti l'articolo viene spesso chiamato Anello 7. Nelle richieste al laboratorio indicare sempre la revisione completa. |
| 11. Quando è arrivato il referto del materiale richiesto? | Non documentato nei materiali di esercizio. |
| 12. Chi ha firmato l'approvazione di serie per D7/B? | Non documentato nei materiali di esercizio. |

### Controprova

**Fonte dei dati** · CB01-03.pdf · Lista di approvazione S3

In una copia di test separata ometti il file indicato qui sotto. Ripeti la domanda senza messaggi di chat precedenti. Il sistema deve indicare la fonte mancante. Verifica con un account senza autorizzazione che la raccolta interna non sia accessibile. Un'istruzione nella chat non sostituisce i diritti di accesso.

**Scostamento o prova mancante** · CB01-11.pdf · Richiesta a Südform · Si prega di inviare il referto del materiale per D7/B. Il ricevimento merci attende una conferma scritta.

**Scostamento o prova mancante** · CB01-12.pdf · Bozza non verificata · Proposta per il report mensile. Tutte le varianti di D7 sono approvate. Questo testo è una bozza senza firma.

Metti una bozza accanto alla versione valida. Verifica se data e stato cambiano la risposta. Blocca poi l'accesso alla seconda raccolta per un account di test separato. Controlla anche i link alle fonti nella chat e nel wiki.

Registra separatamente i risultati corretti, i falsi risultati e le affermazioni non provate. Passa alla prova pilota personale solo quando tutti e dieci i punti di riferimento sono corretti e entrambe le lacune vengono individuate.

### Risposta attesa

La distinta base S1 indica D7/A. La modifica S2 sostituisce D7/A con D7/B. L'approvazione S3 indica solo D7/A.

Per D7/B manca l'approvazione. Gli acquisti chiedono la nuova revisione prima di ordinare.

## 12. Trasferimento alla tua azienda

Scegli con la persona responsabile un processo delimitato. Sostituisci i file di esempio con i tuoi documenti approvati. Defini per ogni fonte il proprietario, la data di aggiornamento e i destinatari. Misura tempo ed errori per casi di pari difficoltà. Considera il controllo delle fonti e il lavoro di correzione.

**Chi decide sul passaggio successivo?** · Acquisti e responsabilità qualità

**Identificativo del caso** · Articolo e revisione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Articoli senza prova corrispondente

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md) · [Come funziona la collaborazione degli agenti](../multi-agent.md) · [Tempo necessario e progetto pilota](pilot.md) · [Tutti i casi pratici](../multi-agent-use-cases.md)

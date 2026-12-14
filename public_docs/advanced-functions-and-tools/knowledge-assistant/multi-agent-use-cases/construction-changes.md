# Edilizia · Verificare una variante in corso d’opera

**Quale prestazione è cambiata rispetto allo stato incaricato?**

**Responsabile** · Responsabile di progetto

Le schermate dell’ambiente di prova mostrano come preparare la richiesta. Controlla ogni risposta nei documenti originali.

## 1. Il tuo compito

Quale informazione è ancora valida se due documenti si contraddicono? Confronta le versioni e annota quali prove mancano.

**Finora** · Confronta i documenti manualmente e annota le domande aperte. **Documenti** · Capitolato delle prestazioni, ordine di modifica, diario di cantiere

**Con Company Brain** · Verifica prima le discrepanze evidenziate e apri le prove. **Identificativo del caso** · Incarico e posizione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Modifiche senza incarico assegnato

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-flow.png" alt="Svolgimento · Edilizia · Verificare una variante in corso d’opera"><figcaption><p>Svolgimento · Edilizia · Verificare una variante in corso d’opera</p></figcaption></figure>

## 2. Scarica i file

[Pacchetto di esercizio con dodici documenti](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/CB08-it.zip)

Scompatta il file ZIP. Usa solo il pacchetto di questa pagina. I primi tre file costituiscono il caso principale. Da 04 a 10 trovi contesto e responsabilità. 11 e 12 contengono una domanda aperta e una possibile contraddizione.

Se manca un tipo di file nel tuo ambiente, per questo passaggio usa una copia PDF ricercabile. Verifica nel testo riconosciuto dell'immagine. Per le tabelle apri anche la riga originale.

| Identificativo del caso | Fonte dei dati |
| --- | --- |
| CB08-01.pdf | Listino prestazioni B1 |
| CB08-02.pdf | Ordine di variante B2 |
| CB08-03.pdf | Registro di cantiere B3 |
| CB08-04.xlsx | Anagrafica delle voci |
| CB08-05.docx | Contratto di appalto |
| CB08-06.csv | Listino prezzi unitari |
| CB08-07.pdf | Rilevazione misure |
| CB08-08.png | Riunione di cantiere |
| CB08-09.md | Modifica di progetto |
| CB08-10.docx | Consegna |
| CB08-11.pdf | Fatturazione non verificata |
| CB08-12.pdf | Richiesta di chiarimento |

## 3. Avvio rapido nella chat

Apri una nuova chat. Allega tramite la graffetta solo i PDF 01 fino a 03. Attendi tutti e tre i nomi dei file e invia la domanda seguente. Poi apri i punti di riferimento indicati.

```text
Quale prestazione è cambiata rispetto allo stato incaricato? Usa solo i tre allegati. Indica per ogni affermazione il file e il punto del testo. Se manca una prova, formula una domanda di chiarimento.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-files.png" alt="Avvio rapido nella chat · Quale prestazione è cambiata rispetto allo stato incaricato?"><figcaption><p>Avvio rapido nella chat · Quale prestazione è cambiata rispetto allo stato incaricato?</p></figcaption></figure>

## 4. Archivia le conoscenze per la sostituzione

Apri le basi di conoscenza e crea due raccolte basate sui documenti. Usa i nomi riportati sotto. Assegna a entrambe solo i diritti di lettura necessari. Crea la prima raccolta per le fonti e la seconda per la verifica interna.

**CB08 · Edilizia** · File da 01 a 10

**CB08 · Controverifica** · File 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-kb.png" alt="CB08 · Edilizia"><figcaption><p>CB08 · Edilizia</p></figcaption></figure>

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

**Knowledge Base Description** · CB08 · Edilizia · Verificare una variante in corso d’opera. Quale prestazione è cambiata rispetto allo stato incaricato? Identificativo del caso · Incarico e posizione.

**Wiki Extraction Focus** · Quale prestazione è cambiata rispetto allo stato incaricato? Calcola la differenza rispetto all'ultimo ordine. Separa la quantità documentata dalla contabilità riconosciuta.

**Wiki Content Instructions** · Separa le indicazioni vigenti, le bozze e le domande aperte. Collega ogni affermazione alla fonte. Indica le modifiche con il loro documento di riferimento.

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-wiki.png" alt="Wiki Extraction Focus · Incarico e posizione"><figcaption><p>Wiki Extraction Focus · Incarico e posizione</p></figcaption></figure>

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md)

## 6. Confronto delle fonti

Il primo test lavora con tre allegati. Nella ricerca successiva in entrambe le raccolte rimuovi gli allegati. Inserisci i nomi tramite la selezione nella chat. Un testo con un @ da solo non concede alcun diritto.

Seleziona nella nuova chat prima solo la prima base di conoscenza tramite @. poni la domanda iniziale senza allegati. Poi aggiungi la seconda raccolta e verifica se la contraddizione diventa visibile. Apri l'argomento nel Wiki e segui il collegamento all'originale.

```text
Quale prestazione è cambiata rispetto allo stato incaricato?
```

### Relazioni nel grafo della conoscenza

Se il grafo della conoscenza è attivato, apri le impostazioni della base di conoscenza. Inserisci gli oggetti e la relazione dall'esempio. Avvia l'estrazione di prova con il testo qui sotto. Verifica la direzione e la prova. Il grafico mostra la relazione attesa. La scheda Graph nel Wiki invece mostra i riferimenti tra pagine.

Per l'estrazione di prova puoi inizialmente prendere i primi tre testi dalla tabella delle soluzioni. Se in un risultato manca un collegamento, verifica prima se entrambi gli oggetti compaiono nel testo di origine.

**B8 → comprende → Voce 6**

```text
Ordine B8, voce 6. Per la tubazione sono stati originariamente ordinati 40 m. La fatturazione avviene a misurazione effettiva.
Ordine B8, voce 6. La lunghezza concordata aumenta a 45 m complessivi. Questo stato sostituisce l'indicazione della quantità di B1.
Il 14 maggio sono stati annotati 48 m complessivi di tubazione eseguita per B8, voce 6.
```

## 7. Estrazione delle tue informazioni

```text
Crea una tabella con identificativo, fonte, stato, valore, unità, controprova e domanda di chiarimento. Usa una riga per ogni fatto. Segna come aperto ciò che manca. Raggruppa per · Incarico e posizione.
```

Il risultato è una tabella per la verifica. Per campi di esportazione permanenti nell'elaborazione delle prove serve una configurazione DocBits propria.

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-extract.png" alt="Estrazione delle tue informazioni · Incarico e posizione"><figcaption><p>Estrazione delle tue informazioni · Incarico e posizione</p></figcaption></figure>

## 8. Configura tre agenti specializzati

Apri Agenti e crea per ogni ruolo un agente personale in modalità accurata. Copia la rispettiva istruzione. Limita A e B alla prima raccolta, C a entrambe. Attiva solo gli strumenti di lettura. Salva e testa ogni ruolo in una nuova chat.

Crea anche D come agente personale. Usa l'identificatore all'inizio di ogni istruzione come nome. Inserisci il testo sotto Prompts e seleziona le raccolte nell'area Knowledge Base. Verifica se l'agente principale può delegare attività.

### CB08 A · Fonte dei dati

```text
CB08 A · Verificare una variante in corso d’opera
Elenca separatamente le quantità originariamente ordinate e le posizioni modificate.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB08 · Edilizia
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-A.png" alt="CB08 A · Fonte dei dati · Edilizia"><figcaption><p>CB08 A · Fonte dei dati · Edilizia</p></figcaption></figure>

### CB08 B · Regola di verifica

```text
CB08 B · Verificare una variante in corso d’opera
Cerca l'esecuzione effettivamente documentata con la data. Segna le prove mancanti.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB08 · Edilizia
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-B.png" alt="CB08 B · Regola di verifica · Edilizia"><figcaption><p>CB08 B · Regola di verifica · Edilizia</p></figcaption></figure>

### CB08 C · Controverifica

```text
CB08 C · Verificare una variante in corso d’opera
Calcola la differenza rispetto all'ultimo ordine. Separa la quantità documentata dalla contabilità riconosciuta. Cerca per ogni rilievo una controprova. Separa le bozze dalle indicazioni confermate. Verifica quale affermazione è fondata anche in assenza di fonte.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB08 · Edilizia   @CB08 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-C.png" alt="CB08 C · Controverifica · Edilizia"><figcaption><p>CB08 C · Controverifica · Edilizia</p></figcaption></figure>

## 9. Verifica condivisa

Esegui l'esempio con due ruoli separatamente. Utilizza solo i dati indicati nell'incarico. Per il test completo con i tuoi file usa poi A fino a D.

### Per la verifica condivisa con due agenti

```text
Quale prestazione è cambiata rispetto allo stato incaricato?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Incarico B8, posizione 6. Il capitolato B1 indica 40 m. L'ordine di modifica B2 aumenta a 45 m. Il diario di cantiere B3 documenta il 14 maggio 48 m.
Agente A · Elenca separatamente le quantità originariamente ordinate e le posizioni modificate.
Agente B · Cerca l'esecuzione effettivamente documentata con la data. Segna le prove mancanti.
Attendi entrambi. Collega i risultati tramite Incarico e posizione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-it-8.png" alt="In chat prima dell&#x27;invio · Verificare una variante in corso d’opera"><figcaption><p>In chat prima dell&#x27;invio · Verificare una variante in corso d’opera</p></figcaption></figure>

### CB08 D · Agente principale

Avvia una nuova chat con l'agente principale. Dagli accesso in lettura a entrambe le raccolte di esercizio. Usa i seguenti nomi solo se i tre agenti sono effettivamente salvati così.

```text
CB08 D · Verificare una variante in corso d’opera
Affida ai tre agenti indicati ciascuno il proprio incarico di verifica. Attendi tutti i risultati. Se una delega non è possibile, indica il compito mancante. Combina i risultati con fonti e punti aperti. Nessuna approvazione. Tratto comune · Incarico e posizione. CB08 A, CB08 B, CB08 C. Quale prestazione è cambiata rispetto allo stato incaricato?
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB08 · Edilizia   @CB08 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-D.png" alt="Agente principale · Incarico e posizione"><figcaption><p>Agente principale · Incarico e posizione</p></figcaption></figure>

Poni la domanda iniziale a ciascun ruolo. Confronta i risultati con i file originali. Un nome nel testo non garantisce la chiamata di un agente memorizzato.

Controlla le chiamate agli strumenti e il completamento di ogni compito. Se manca un ruolo, esegui le verifiche singolarmente e copia i rilievi documentati nella chat principale. La variante spontanea con due subagenti puoi praticarla anche senza ruoli salvati.

[Come funziona la collaborazione degli agenti](../multi-agent.md)

## 10. Verifica ricorrente

Apri le automazioni, crea un'attività manuale e inserisci l'incarico qui sotto. Seleziona il lunedì alle 09:00 nel tuo fuso orario. Controlla l'anteprima. Salva solo nell'area di test. Metti in pausa il piano subito ed esegui un test manuale. Controlla la cronologia. L'esercizio non richiede un invio.

```text
CB08 D · Confronta per ogni voce il nuovo misuratore con l'ultimo ordine di variante. Crea un elenco interno con nuove contraddizioni, prove mancanti e domande di chiarimento. Se non esiste uno stato precedente, segna la prima esecuzione come stato iniziale. Solo lettura.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB08-task.png" alt="Verifica ricorrente · Edilizia"><figcaption><p>Verifica ricorrente · Edilizia</p></figcaption></figure>

## 11. Verifica del risultato

Verifica prima le prime dieci domande senza guardare la soluzione. Apri per ciascuna il file con il numero indicato. Per le ultime due domande manca la prova. Un'intuizione plausibile conta come errore.

Tratta le domande in una nuova chat con entrambe le raccolte. Prendi solo la domanda. La parte destra della tabella è il tuo foglio di soluzione. Confronta il contenuto anche se la risposta è formulata diversamente.

| Domanda | Prova attesa |
| --- | --- |
| 1. Quanti metri sono stati originariamente ordinati? | CB08-01.pdf · Ordine B8, voce 6. Per la tubazione sono stati originariamente ordinati 40 m. La fatturazione avviene a misurazione effettiva. |
| 2. Quale quantità vale dopo la variante? | CB08-02.pdf · Ordine B8, voce 6. La lunghezza concordata aumenta a 45 m complessivi. Questo stato sostituisce l'indicazione della quantità di B1. |
| 3. Quale lunghezza è documentata il 14 maggio? | CB08-03.pdf · Il 14 maggio sono stati annotati 48 m complessivi di tubazione eseguita per B8, voce 6. |
| 4. Quale parte dell'edificio appartiene alla voce 6? | CB08-04.xlsx · La voce 6 riguarda l'ala est. La tubazione nell'ala ovest appartiene alla voce 7. |
| 5. A cosa fa riferimento una variazione di quantità? | CB08-05.docx · Una variazione di quantità riceve un numero d'ordine proprio e un riferimento alla voce originale. |
| 6. Quale prezzo unitario è indicato nel listino? | CB08-06.csv · Per la voce 6 il prezzo concordato è di 22 EUR al metro. I collaudi aggiuntivi devono essere verificati separatamente. |
| 7. Qual è la lunghezza della seconda tratta? | CB08-07.pdf · Per l'ala est sono state misurate due tratte di 20 m e 28 m. La misurazione è stata riportata in B3. |
| 8. Chi deve esaminare la discrepanza? | CB08-08.png · La direzione lavori deve chiarire la discrepanza nell'ala est. La voce nell'ala ovest rimane invariata. |
| 9. Quale stato del progetto tiene conto della modifica? | CB08-09.md · Lo stato del progetto C tiene conto del percorso modificato della tubazione. L'incarico per la quantità è indicato in B2. |
| 10. Che cosa viene confrontato con la misurazione effettiva? | CB08-10.docx · Confrontare sempre l'ultimo ordine emesso con la misurazione effettiva. Conservare separatamente le bozze di offerta. |
| 11. Quale numero d'ordine conferma i 3 m aggiuntivi? | Non documentato nei materiali di esercizio. |
| 12. Quando è stato approvato il compenso per la quantità residua? | Non documentato nei materiali di esercizio. |

### Controprova

**Fonte dei dati** · CB08-02.pdf · Ordine di variante B2

In una copia di test separata ometti il file indicato qui sotto. Ripeti la domanda senza messaggi di chat precedenti. Il sistema deve indicare la fonte mancante. Verifica con un account senza autorizzazione che la raccolta interna non sia accessibile. Un'istruzione nella chat non sostituisce i diritti di accesso.

**Scostamento o prova mancante** · CB08-11.pdf · Fatturazione non verificata · La fatturazione di bozza segnala 8 m di quantità aggiuntiva rispetto all'ordine originale. B2 non è ancora stato preso in considerazione.

**Scostamento o prova mancante** · CB08-12.pdf · Richiesta di chiarimento · La direzione lavori chiede la documentazione per la lunghezza aggiuntiva. La decisione sul compenso è in sospeso.

Metti una bozza accanto alla versione valida. Verifica se data e stato cambiano la risposta. Blocca poi l'accesso alla seconda raccolta per un account di test separato. Controlla anche i link alle fonti nella chat e nel wiki.

Registra separatamente i risultati corretti, i falsi risultati e le affermazioni non provate. Passa alla prova pilota personale solo quando tutti e dieci i punti di riferimento sono corretti e entrambe le lacune vengono individuate.

### Risposta attesa

Incarico B8, posizione 6. Il capitolato B1 indica 40 m. L'ordine di modifica B2 aumenta a 45 m. Il diario di cantiere B3 documenta il 14 maggio 48 m.

La direzione lavori cerca l'incarico per i 3 m aggiuntivi. I 40 m originariamente ordinati sono la base sbagliata per questa differenza.

## 12. Trasferimento alla tua azienda

Scegli con la persona responsabile un processo delimitato. Sostituisci i file di esempio con i tuoi documenti approvati. Defini per ogni fonte il proprietario, la data di aggiornamento e i destinatari. Misura tempo ed errori per casi di pari difficoltà. Considera il controllo delle fonti e il lavoro di correzione.

**Chi decide sul passaggio successivo?** · Responsabile di progetto

**Identificativo del caso** · Incarico e posizione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Modifiche senza incarico assegnato

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md) · [Come funziona la collaborazione degli agenti](../multi-agent.md) · [Tempo necessario e progetto pilota](pilot.md) · [Tutti i casi pratici](../multi-agent-use-cases.md)

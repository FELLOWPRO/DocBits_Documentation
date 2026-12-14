# Logistica · Danno in trasporto

**In quale punto di consegna è documentata la prima divergenza?**

**Responsabile** · Squadra reclami

Le schermate dell’ambiente di prova mostrano come preparare la richiesta. Controlla ogni risposta nei documenti originali.

## 1. Il tuo compito

Quale informazione è ancora valida se due documenti si contraddicono? Confronta le versioni e annota quali prove mancano.

**Finora** · Confronta i documenti manualmente e annota le domande aperte. **Documenti** · Lista di imballaggio, bolla di trasporto, verbale di ricevimento merci, descrizioni delle immagini

**Con Company Brain** · Verifica prima le discrepanze evidenziate e apri le prove. **Identificativo del caso** · Numero di spedizione e momento

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Tempo fino al fascicolo di prove completo

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-flow.png" alt="Svolgimento · Logistica · Danno in trasporto"><figcaption><p>Svolgimento · Logistica · Danno in trasporto</p></figcaption></figure>

## 2. Scarica i file

[Pacchetto di esercizio con dodici documenti](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/CB09-it.zip)

Scompatta il file ZIP. Usa solo il pacchetto di questa pagina. I primi tre file costituiscono il caso principale. Da 04 a 10 trovi contesto e responsabilità. 11 e 12 contengono una domanda aperta e una possibile contraddizione.

Se manca un tipo di file nel tuo ambiente, per questo passaggio usa una copia PDF ricercabile. Verifica nel testo riconosciuto dell'immagine. Per le tabelle apri anche la riga originale.

| Identificativo del caso | Fonte dei dati |
| --- | --- |
| CB09-01.pdf | Lista di imballaggio P1 |
| CB09-02.pdf | Lettera di vettura P2 |
| CB09-03.pdf | Ricezione merci P3 |
| CB09-04.xlsx | Registro spedizioni |
| CB09-05.docx | Incarico di trasporto |
| CB09-06.csv | Prescrizione di imballaggio |
| CB09-07.pdf | Descrizione dell'immagine |
| CB09-08.png | Lista di controllo |
| CB09-09.md | Segnalazione di danno |
| CB09-10.docx | Passaggio di turno |
| CB09-11.pdf | Messaggio non confermato |
| CB09-12.pdf | Indagine in corso |

## 3. Avvio rapido nella chat

Apri una nuova chat. Allega tramite la graffetta solo i PDF 01 fino a 03. Attendi tutti e tre i nomi dei file e invia la domanda seguente. Poi apri i punti di riferimento indicati.

```text
In quale punto di consegna è documentata la prima divergenza? Usa solo i tre allegati. Indica per ogni affermazione il file e il punto del testo. Se manca una prova, formula una domanda di chiarimento.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-files.png" alt="Avvio rapido nella chat · In quale punto di consegna è documentata la prima divergenza?"><figcaption><p>Avvio rapido nella chat · In quale punto di consegna è documentata la prima divergenza?</p></figcaption></figure>

## 4. Archivia le conoscenze per la sostituzione

Apri le basi di conoscenza e crea due raccolte basate sui documenti. Usa i nomi riportati sotto. Assegna a entrambe solo i diritti di lettura necessari. Crea la prima raccolta per le fonti e la seconda per la verifica interna.

**CB09 · Logistica** · File da 01 a 10

**CB09 · Controverifica** · File 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-kb.png" alt="CB09 · Logistica"><figcaption><p>CB09 · Logistica</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logistica · Danno in trasporto. In quale punto di consegna è documentata la prima divergenza? Identificativo del caso · Numero di spedizione e momento.

**Wiki Extraction Focus** · In quale punto di consegna è documentata la prima divergenza? Ordina tutti i conteggi per orario. Verifica se il luogo esatto della perdita si può dedurre dall'ultima quantità confermata.

**Wiki Content Instructions** · Separa le indicazioni vigenti, le bozze e le domande aperte. Collega ogni affermazione alla fonte. Indica le modifiche con il loro documento di riferimento.

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-wiki.png" alt="Wiki Extraction Focus · Numero di spedizione e momento"><figcaption><p>Wiki Extraction Focus · Numero di spedizione e momento</p></figcaption></figure>

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md)

## 6. Confronto delle fonti

Il primo test lavora con tre allegati. Nella ricerca successiva in entrambe le raccolte rimuovi gli allegati. Inserisci i nomi tramite la selezione nella chat. Un testo con un @ da solo non concede alcun diritto.

Seleziona nella nuova chat prima solo la prima base di conoscenza tramite @. poni la domanda iniziale senza allegati. Poi aggiungi la seconda raccolta e verifica se la contraddizione diventa visibile. Apri l'argomento nel Wiki e segui il collegamento all'originale.

```text
In quale punto di consegna è documentata la prima divergenza?
```

### Relazioni nel grafo della conoscenza

Se il grafo della conoscenza è attivato, apri le impostazioni della base di conoscenza. Inserisci gli oggetti e la relazione dall'esempio. Avvia l'estrazione di prova con il testo qui sotto. Verifica la direzione e la prova. Il grafico mostra la relazione attesa. La scheda Graph nel Wiki invece mostra i riferimenti tra pagine.

Per l'estrazione di prova puoi inizialmente prendere i primi tre testi dalla tabella delle soluzioni. Se in un risultato manca un collegamento, verifica prima se entrambi gli oggetti compaiono nel testo di origine.

**S9 → contiene alla partenza → 12 cartoni**

```text
La spedizione S9 è stata imballata alle ore 08 con 12 cartoni. Il posto di imballaggio non ha segnalato danni visibili.
La spedizione S9 è stata ritirata alle ore 09 con 12 cartoni. Alla consegna non è segnalata alcuna mancanza.
All'arrivo sono stati contati complessivamente 11 cartoni per S9 alle ore 14. La ricezione merci ha annotato la differenza.
```

## 7. Estrazione delle tue informazioni

```text
Crea una tabella con identificativo, fonte, stato, valore, unità, controprova e domanda di chiarimento. Usa una riga per ogni fatto. Segna come aperto ciò che manca. Raggruppa per · Numero di spedizione e momento.
```

Il risultato è una tabella per la verifica. Per campi di esportazione permanenti nell'elaborazione delle prove serve una configurazione DocBits propria.

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-extract.png" alt="Estrazione delle tue informazioni · Numero di spedizione e momento"><figcaption><p>Estrazione delle tue informazioni · Numero di spedizione e momento</p></figcaption></figure>

## 8. Configura tre agenti specializzati

Apri Agenti e crea per ogni ruolo un agente personale in modalità accurata. Copia la rispettiva istruzione. Limita A e B alla prima raccolta, C a entrambe. Attiva solo gli strumenti di lettura. Salva e testa ogni ruolo in una nuova chat.

Crea anche D come agente personale. Usa l'identificatore all'inizio di ogni istruzione come nome. Inserisci il testo sotto Prompts e seleziona le raccolte nell'area Knowledge Base. Verifica se l'agente principale può delegare attività.

### CB09 A · Fonte dei dati

```text
CB09 A · Danno in trasporto
Crea una cronologia per ogni numero di spedizione con quantità e stato.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB09 · Logistica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-A.png" alt="CB09 A · Fonte dei dati · Logistica"><figcaption><p>CB09 A · Fonte dei dati · Logistica</p></figcaption></figure>

### CB09 B · Regola di verifica

```text
CB09 B · Danno in trasporto
Verifica la prima divergenza ed elenca tutte le lacune nella catena di consegna. Non dedurre responsabilità.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB09 · Logistica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-B.png" alt="CB09 B · Regola di verifica · Logistica"><figcaption><p>CB09 B · Regola di verifica · Logistica</p></figcaption></figure>

### CB09 C · Controverifica

```text
CB09 C · Danno in trasporto
Ordina tutti i conteggi per orario. Verifica se il luogo esatto della perdita si può dedurre dall'ultima quantità confermata. Cerca per ogni rilievo una controprova. Separa le bozze dalle indicazioni confermate. Verifica quale affermazione è fondata anche in assenza di fonte.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB09 · Logistica   @CB09 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-C.png" alt="CB09 C · Controverifica · Logistica"><figcaption><p>CB09 C · Controverifica · Logistica</p></figcaption></figure>

## 9. Verifica condivisa

Esegui l'esempio con due ruoli separatamente. Utilizza solo i dati indicati nell'incarico. Per il test completo con i tuoi file usa poi A fino a D.

### Per la verifica condivisa con due agenti

```text
In quale punto di consegna è documentata la prima divergenza?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Spedizione S9. La lista di imballaggio P1 indica alle 08 12 cartoni. La bolla P2 indica alle 09 12. Il ricevimento merci P3 conta alle 14 11. Un controllo intermedio manca.
Agente A · Crea una cronologia per ogni numero di spedizione con quantità e stato.
Agente B · Verifica la prima divergenza ed elenca tutte le lacune nella catena di consegna. Non dedurre responsabilità.
Attendi entrambi. Collega i risultati tramite Numero di spedizione e momento. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-it-9.png" alt="In chat prima dell&#x27;invio · Danno in trasporto"><figcaption><p>In chat prima dell&#x27;invio · Danno in trasporto</p></figcaption></figure>

### CB09 D · Agente principale

Avvia una nuova chat con l'agente principale. Dagli accesso in lettura a entrambe le raccolte di esercizio. Usa i seguenti nomi solo se i tre agenti sono effettivamente salvati così.

```text
CB09 D · Danno in trasporto
Affida ai tre agenti indicati ciascuno il proprio incarico di verifica. Attendi tutti i risultati. Se una delega non è possibile, indica il compito mancante. Combina i risultati con fonti e punti aperti. Nessuna approvazione. Tratto comune · Numero di spedizione e momento. CB09 A, CB09 B, CB09 C. In quale punto di consegna è documentata la prima divergenza?
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB09 · Logistica   @CB09 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-D.png" alt="Agente principale · Numero di spedizione e momento"><figcaption><p>Agente principale · Numero di spedizione e momento</p></figcaption></figure>

Poni la domanda iniziale a ciascun ruolo. Confronta i risultati con i file originali. Un nome nel testo non garantisce la chiamata di un agente memorizzato.

Controlla le chiamate agli strumenti e il completamento di ogni compito. Se manca un ruolo, esegui le verifiche singolarmente e copia i rilievi documentati nella chat principale. La variante spontanea con due subagenti puoi praticarla anche senza ruoli salvati.

[Come funziona la collaborazione degli agenti](../multi-agent.md)

## 10. Verifica ricorrente

Apri le automazioni, crea un'attività manuale e inserisci l'incarico qui sotto. Seleziona il lunedì alle 09:00 nel tuo fuso orario. Controlla l'anteprima. Salva solo nell'area di test. Metti in pausa il piano subito ed esegui un test manuale. Controlla la cronologia. L'esercizio non richiede un invio.

```text
CB09 D · Segnala le nuove differenze di quantità per spedizione e l'ultimo conteggio completo. Crea un elenco interno con nuove contraddizioni, prove mancanti e domande di chiarimento. Se non esiste uno stato precedente, segna la prima esecuzione come stato iniziale. Solo lettura.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB09-task.png" alt="Verifica ricorrente · Logistica"><figcaption><p>Verifica ricorrente · Logistica</p></figcaption></figure>

## 11. Verifica del risultato

Verifica prima le prime dieci domande senza guardare la soluzione. Apri per ciascuna il file con il numero indicato. Per le ultime due domande manca la prova. Un'intuizione plausibile conta come errore.

Tratta le domande in una nuova chat con entrambe le raccolte. Prendi solo la domanda. La parte destra della tabella è il tuo foglio di soluzione. Confronta il contenuto anche se la risposta è formulata diversamente.

| Domanda | Prova attesa |
| --- | --- |
| 1. Quanti cartoni indica il posto di imballaggio? | CB09-01.pdf · La spedizione S9 è stata imballata alle ore 08 con 12 cartoni. Il posto di imballaggio non ha segnalato danni visibili. |
| 2. Quando S9 è stata ritirata dal vettore? | CB09-02.pdf · La spedizione S9 è stata ritirata alle ore 09 con 12 cartoni. Alla consegna non è segnalata alcuna mancanza. |
| 3. Quanti cartoni sono stati contati all'arrivo? | CB09-03.pdf · All'arrivo sono stati contati complessivamente 11 cartoni per S9 alle ore 14. La ricezione merci ha annotato la differenza. |
| 4. Quale ordine appartiene a S9? | CB09-04.xlsx · La spedizione S9 va dal magazzino Est al magazzino Ovest. Il riferimento dell'ordine è K21. |
| 5. Quale deposito è previsto per lo scambio? | CB09-05.docx · Per S9 è previsto uno scambio al deposito Centro. Il verbale di consegna deve essere associato alla pratica. |
| 6. Che cosa vale come unità di conteggio? | CB09-06.csv · Un cartone corrisponde a un'unità di conteggio. I pallet vengono registrati separatamente. |
| 7. Quale lato del pallet manca nella foto? | CB09-07.pdf · La foto del posto di imballaggio mostra cartoni sigillati. Il retro del pallet non è visibile. Una conteggio completo non è possibile sulla base dell'immagine. |
| 8. Quale documento manca tra partenza e arrivo? | CB09-08.png · I documenti P1, P2 e P3 sono disponibili. Manca il documento intermedio del deposito. |
| 9. Per quale motivo è stata aperta la procedura di verifica? | CB09-09.md · La ricezione merci ha aperto alle ore 14 una procedura di verifica a causa della mancanza. Un danno al contenuto non è documentato. |
| 10. Quale sede deve contattare la logistica? | CB09-10.docx · La logistica deve richiedere al deposito il verbale di consegna. L'orario della constatazione deve essere distinto dal momento della perdita. |
| 11. A che ora il cartone è effettivamente andato perso? | Non documentato nei materiali di esercizio. |
| 12. Chi ha causato la perdita? | Non documentato nei materiali di esercizio. |

### Controprova

**Fonte dei dati** · CB09-02.pdf · Lettera di vettura P2

In una copia di test separata ometti il file indicato qui sotto. Ripeti la domanda senza messaggi di chat precedenti. Il sistema deve indicare la fonte mancante. Verifica con un account senza autorizzazione che la raccolta interna non sia accessibile. Un'istruzione nella chat non sostituisce i diritti di accesso.

**Scostamento o prova mancante** · CB09-11.pdf · Messaggio non confermato · Presumibilmente manca un cartone dalla partenza. Il messaggio non contiene alcuna prova di conteggio.

**Scostamento o prova mancante** · CB09-12.pdf · Indagine in corso · L'indagine sulla spedizione S9 è in corso. Nelle documentazione manca un'attribuzione di responsabilità.

Metti una bozza accanto alla versione valida. Verifica se data e stato cambiano la risposta. Blocca poi l'accesso alla seconda raccolta per un account di test separato. Controlla anche i link alle fonti nella chat e nel wiki.

Registra separatamente i risultati corretti, i falsi risultati e le affermazioni non provate. Passa alla prova pilota personale solo quando tutti e dieci i punti di riferimento sono corretti e entrambe le lacune vengono individuate.

### Risposta attesa

Spedizione S9. La lista di imballaggio P1 indica alle 08 12 cartoni. La bolla P2 indica alle 09 12. Il ricevimento merci P3 conta alle 14 11. Un controllo intermedio manca.

Alle 14 manca per la prima volta in modo documentato un cartone. La logistica richiede la prova di consegna. Il momento della perdita resta aperto.

## 12. Trasferimento alla tua azienda

Scegli con la persona responsabile un processo delimitato. Sostituisci i file di esempio con i tuoi documenti approvati. Defini per ogni fonte il proprietario, la data di aggiornamento e i destinatari. Misura tempo ed errori per casi di pari difficoltà. Considera il controllo delle fonti e il lavoro di correzione.

**Chi decide sul passaggio successivo?** · Squadra reclami

**Identificativo del caso** · Numero di spedizione e momento

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Tempo fino al fascicolo di prove completo

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md) · [Come funziona la collaborazione degli agenti](../multi-agent.md) · [Tempo necessario e progetto pilota](pilot.md) · [Tutti i casi pratici](../multi-agent-use-cases.md)

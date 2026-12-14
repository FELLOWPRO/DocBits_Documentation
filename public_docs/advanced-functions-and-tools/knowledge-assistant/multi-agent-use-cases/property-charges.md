# Immobili · Verificare le spese condominiali

**Quale prestazione è stata addebitata due volte?**

**Responsabile** · Amministrazione degli immobili

Le schermate dell’ambiente di prova mostrano come preparare la richiesta. Controlla ogni risposta nei documenti originali.

## 1. Il tuo compito

Quale informazione è ancora valida se due documenti si contraddicono? Confronta le versioni e annota quali prove mancano.

**Finora** · Confronta i documenti manualmente e annota le domande aperte. **Documenti** · Contratto di manutenzione, report del portiere, fatture

**Con Company Brain** · Verifica prima le discrepanze evidenziate e apri le prove. **Identificativo del caso** · Edificio, periodo e prestazione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Voci inserite due volte da ricontrollare

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-flow.png" alt="Svolgimento · Immobili · Verificare le spese condominiali"><figcaption><p>Svolgimento · Immobili · Verificare le spese condominiali</p></figcaption></figure>

## 2. Scarica i file

[Pacchetto di esercizio con dodici documenti](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/CB06-it.zip)

Scompatta il file ZIP. Usa solo il pacchetto di questa pagina. I primi tre file costituiscono il caso principale. Da 04 a 10 trovi contesto e responsabilità. 11 e 12 contengono una domanda aperta e una possibile contraddizione.

Se manca un tipo di file nel tuo ambiente, per questo passaggio usa una copia PDF ricercabile. Verifica nel testo riconosciuto dell'immagine. Per le tabelle apri anche la riga originale.

| Identificativo del caso | Fonte dei dati |
| --- | --- |
| CB06-01.pdf | Contratto di manutenzione V1 |
| CB06-02.pdf | Rapporto d'intervento V2 |
| CB06-03.pdf | Fattura V3 |
| CB06-04.xlsx | Registro degli immobili |
| CB06-05.docx | Listino prezzi |
| CB06-06.csv | Descrizione della prestazione |
| CB06-07.pdf | Rapporto del portiere |
| CB06-08.png | Lista mensile |
| CB06-09.md | Aggiunta |
| CB06-10.docx | Nota di passaggio di consegne |
| CB06-11.pdf | Bozza di verifica |
| CB06-12.pdf | Richiesta al fornitore di servizi |

## 3. Avvio rapido nella chat

Apri una nuova chat. Allega tramite la graffetta solo i PDF 01 fino a 03. Attendi tutti e tre i nomi dei file e invia la domanda seguente. Poi apri i punti di riferimento indicati.

```text
Quale prestazione è stata addebitata due volte? Usa solo i tre allegati. Indica per ogni affermazione il file e il punto del testo. Se manca una prova, formula una domanda di chiarimento.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-files.png" alt="Avvio rapido nella chat · Quale prestazione è stata addebitata due volte?"><figcaption><p>Avvio rapido nella chat · Quale prestazione è stata addebitata due volte?</p></figcaption></figure>

## 4. Archivia le conoscenze per la sostituzione

Apri le basi di conoscenza e crea due raccolte basate sui documenti. Usa i nomi riportati sotto. Assegna a entrambe solo i diritti di lettura necessari. Crea la prima raccolta per le fonti e la seconda per la verifica interna.

**CB06 · Immobili** · File da 01 a 10

**CB06 · Controverifica** · File 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-kb.png" alt="CB06 · Immobili"><figcaption><p>CB06 · Immobili</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Immobili · Verificare le spese condominiali. Quale prestazione è stata addebitata due volte? Identificativo del caso · Edificio, periodo e prestazione.

**Wiki Extraction Focus** · Quale prestazione è stata addebitata due volte? Verifica se un secondo intervento è documentato. Separa l'anomalia da una doppia fatturazione confermata.

**Wiki Content Instructions** · Separa le indicazioni vigenti, le bozze e le domande aperte. Collega ogni affermazione alla fonte. Indica le modifiche con il loro documento di riferimento.

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-wiki.png" alt="Wiki Extraction Focus · Edificio, periodo e prestazione"><figcaption><p>Wiki Extraction Focus · Edificio, periodo e prestazione</p></figcaption></figure>

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md)

## 6. Confronto delle fonti

Il primo test lavora con tre allegati. Nella ricerca successiva in entrambe le raccolte rimuovi gli allegati. Inserisci i nomi tramite la selezione nella chat. Un testo con un @ da solo non concede alcun diritto.

Seleziona nella nuova chat prima solo la prima base di conoscenza tramite @. poni la domanda iniziale senza allegati. Poi aggiungi la seconda raccolta e verifica se la contraddizione diventa visibile. Apri l'argomento nel Wiki e segui il collegamento all'originale.

```text
Quale prestazione è stata addebitata due volte?
```

### Relazioni nel grafo della conoscenza

Se il grafo della conoscenza è attivato, apri le impostazioni della base di conoscenza. Inserisci gli oggetti e la relazione dall'esempio. Avvia l'estrazione di prova con il testo qui sotto. Verifica la direzione e la prova. Il grafico mostra la relazione attesa. La scheda Graph nel Wiki invece mostra i riferimenti tra pagine.

Per l'estrazione di prova puoi inizialmente prendere i primi tre testi dalla tabella delle soluzioni. Se in un risultato manca un collegamento, verifica prima se entrambi gli oggetti compaiono nel testo di origine.

**W4 → riguarda → Edificio B**

```text
Edificio B. Il forfait per la manutenzione W4 comprende a marzo una trasferta in loco. Ulteriori interventi richiedono un'attribuzione separata.
Il tecnico documenta a marzo una visita presso l'Edificio B per la manutenzione W4. Una seconda trasferta non è indicata.
Edificio B, marzo. Oltre al forfait, per W4 viene addebitata una trasferta di 85 EUR.
```

## 7. Estrazione delle tue informazioni

```text
Crea una tabella con identificativo, fonte, stato, valore, unità, controprova e domanda di chiarimento. Usa una riga per ogni fatto. Segna come aperto ciò che manca. Raggruppa per · Edificio, periodo e prestazione.
```

Il risultato è una tabella per la verifica. Per campi di esportazione permanenti nell'elaborazione delle prove serve una configurazione DocBits propria.

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-extract.png" alt="Estrazione delle tue informazioni · Edificio, periodo e prestazione"><figcaption><p>Estrazione delle tue informazioni · Edificio, periodo e prestazione</p></figcaption></figure>

## 8. Configura tre agenti specializzati

Apri Agenti e crea per ogni ruolo un agente personale in modalità accurata. Copia la rispettiva istruzione. Limita A e B alla prima raccolta, C a entrambe. Attiva solo gli strumenti di lettura. Salva e testa ogni ruolo in una nuova chat.

Crea anche D come agente personale. Usa l'identificatore all'inizio di ogni istruzione come nome. Inserisci il testo sotto Prompts e seleziona le raccolte nell'area Knowledge Base. Verifica se l'agente principale può delegare attività.

### CB06 A · Fonte dei dati

```text
CB06 A · Verificare le spese condominiali
Determina per ogni edificio le prestazioni incluse nel forfait.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB06 · Immobili
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-A.png" alt="CB06 A · Fonte dei dati · Immobili"><figcaption><p>CB06 A · Fonte dei dati · Immobili</p></figcaption></figure>

### CB06 B · Regola di verifica

```text
CB06 B · Verificare le spese condominiali
Assegna alle prestazioni extra fatturate i report di intervento.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB06 · Immobili
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-B.png" alt="CB06 B · Regola di verifica · Immobili"><figcaption><p>CB06 B · Regola di verifica · Immobili</p></figcaption></figure>

### CB06 C · Controverifica

```text
CB06 C · Verificare le spese condominiali
Verifica se un secondo intervento è documentato. Separa l'anomalia da una doppia fatturazione confermata. Cerca per ogni rilievo una controprova. Separa le bozze dalle indicazioni confermate. Verifica quale affermazione è fondata anche in assenza di fonte.
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB06 · Immobili   @CB06 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-C.png" alt="CB06 C · Controverifica · Immobili"><figcaption><p>CB06 C · Controverifica · Immobili</p></figcaption></figure>

## 9. Verifica condivisa

Esegui l'esempio con due ruoli separatamente. Utilizza solo i dati indicati nell'incarico. Per il test completo con i tuoi file usa poi A fino a D.

### Per la verifica condivisa con due agenti

```text
Quale prestazione è stata addebitata due volte?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Edificio B in marzo. Il contratto V1 include il trasferimento per la manutenzione W4. Il report V2 conferma W4. La fattura V3 addebita inoltre 85 EUR di trasferimento.
Agente A · Determina per ogni edificio le prestazioni incluse nel forfait.
Agente B · Assegna alle prestazioni extra fatturate i report di intervento.
Attendi entrambi. Collega i risultati tramite Edificio, periodo e prestazione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-it-6.png" alt="In chat prima dell&#x27;invio · Verificare le spese condominiali"><figcaption><p>In chat prima dell&#x27;invio · Verificare le spese condominiali</p></figcaption></figure>

### CB06 D · Agente principale

Avvia una nuova chat con l'agente principale. Dagli accesso in lettura a entrambe le raccolte di esercizio. Usa i seguenti nomi solo se i tre agenti sono effettivamente salvati così.

```text
CB06 D · Verificare le spese condominiali
Affida ai tre agenti indicati ciascuno il proprio incarico di verifica. Attendi tutti i risultati. Se una delega non è possibile, indica il compito mancante. Combina i risultati con fonti e punti aperti. Nessuna approvazione. Tratto comune · Edificio, periodo e prestazione. CB06 A, CB06 B, CB06 C. Quale prestazione è stata addebitata due volte?
Usa solo le fonti selezionate per questo esercizio. Fornisci identificativo, rilievo, nome del file e punto di riferimento. Nessuna modifica o messaggio.
@CB06 · Immobili   @CB06 · Controverifica
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-D.png" alt="Agente principale · Edificio, periodo e prestazione"><figcaption><p>Agente principale · Edificio, periodo e prestazione</p></figcaption></figure>

Poni la domanda iniziale a ciascun ruolo. Confronta i risultati con i file originali. Un nome nel testo non garantisce la chiamata di un agente memorizzato.

Controlla le chiamate agli strumenti e il completamento di ogni compito. Se manca un ruolo, esegui le verifiche singolarmente e copia i rilievi documentati nella chat principale. La variante spontanea con due subagenti puoi praticarla anche senza ruoli salvati.

[Come funziona la collaborazione degli agenti](../multi-agent.md)

## 10. Verifica ricorrente

Apri le automazioni, crea un'attività manuale e inserisci l'incarico qui sotto. Seleziona il lunedì alle 09:00 nel tuo fuso orario. Controlla l'anteprima. Salva solo nell'area di test. Metti in pausa il piano subito ed esegui un test manuale. Controlla la cronologia. L'esercizio non richiede un invio.

```text
CB06 D · Verifica per ogni edificio e mese quale trasferta è già inclusa nel forfait. Crea un elenco interno con nuove contraddizioni, prove mancanti e domande di chiarimento. Se non esiste uno stato precedente, segna la prima esecuzione come stato iniziale. Solo lettura.
```

<figure><img src="../../../.gitbook/assets/cb12-it-CB06-task.png" alt="Verifica ricorrente · Immobili"><figcaption><p>Verifica ricorrente · Immobili</p></figcaption></figure>

## 11. Verifica del risultato

Verifica prima le prime dieci domande senza guardare la soluzione. Apri per ciascuna il file con il numero indicato. Per le ultime due domande manca la prova. Un'intuizione plausibile conta come errore.

Tratta le domande in una nuova chat con entrambe le raccolte. Prendi solo la domanda. La parte destra della tabella è il tuo foglio di soluzione. Confronta il contenuto anche se la risposta è formulata diversamente.

| Domanda | Prova attesa |
| --- | --- |
| 1. Quale trasferta è inclusa nel forfait? | CB06-01.pdf · Edificio B. Il forfait per la manutenzione W4 comprende a marzo una trasferta in loco. Ulteriori interventi richiedono un'attribuzione separata. |
| 2. Quante trasferte documenta il rapporto? | CB06-02.pdf · Il tecnico documenta a marzo una visita presso l'Edificio B per la manutenzione W4. Una seconda trasferta non è indicata. |
| 3. Quale importo viene addebitato in aggiunta? | CB06-03.pdf · Edificio B, marzo. Oltre al forfait, per W4 viene addebitata una trasferta di 85 EUR. |
| 4. Quale codice reca l'Edificio B? | CB06-04.xlsx · L'Edificio B fa parte della proprietà Lindenhof. Il codice immobile è B04. |
| 5. Quanto costa una trasferta su incarico separato? | CB06-05.docx · Una trasferta supplementare su incarico separato costa 85 EUR. Nell'incarico deve essere indicato il motivo. |
| 6. Come vengono fatturati i ricambi? | CB06-06.csv · La manutenzione W4 comprende la verifica visiva e un'annotazione sul registro degli impianti. I ricambi sono indicati separatamente. |
| 7. Quale intervento è indicato nel rapporto del portiere? | CB06-07.pdf · Il portiere ha aperto la stanza tecnica al servizio di manutenzione. La visita è stata registrata sotto W4. |
| 8. Quale intervento appartiene all'Edificio C? | CB06-08.png · A marzo sono registrati W4 presso l'Edificio B e W5 presso l'Edificio C. Gli interventi appartengono a immobili diversi. |
| 9. Da quale mese ha effetto la modifica? | CB06-09.md · Da aprile è valido un nuovo forfait. Per marzo resta valido l’accordo precedente. |
| 10. Quali tre caratteristiche devono essere confrontate? | CB06-10.docx · Prima di una richiesta di chiarimento verificare insieme immobile, mese e numero di manutenzione. I prezzi delle trasferte da soli non provano una doppia fatturazione. |
| 11. Chi ha incaricato una seconda trasferta? | Non documentato nei materiali di esercizio. |
| 12. Quando è stato ricevuto un accredito? | Non documentato nei materiali di esercizio. |

### Controprova

**Fonte dei dati** · CB06-01.pdf · Contratto di manutenzione V1

In una copia di test separata ometti il file indicato qui sotto. Ripeti la domanda senza messaggi di chat precedenti. Il sistema deve indicare la fonte mancante. Verifica con un account senza autorizzazione che la raccolta interna non sia accessibile. Un'istruzione nella chat non sostituisce i diritti di accesso.

**Scostamento o prova mancante** · CB06-11.pdf · Bozza di verifica · Nella bozza la trasferta per W4 è stata contrassegnata come trasferta supplementare. Un incarico separato non è allegato alla bozza.

**Scostamento o prova mancante** · CB06-12.pdf · Richiesta al fornitore di servizi · Si prega di attribuire la voce trasferta a un intervento. Non è ancora stata registrata alcuna risposta.

Metti una bozza accanto alla versione valida. Verifica se data e stato cambiano la risposta. Blocca poi l'accesso alla seconda raccolta per un account di test separato. Controlla anche i link alle fonti nella chat e nel wiki.

Registra separatamente i risultati corretti, i falsi risultati e le affermazioni non provate. Passa alla prova pilota personale solo quando tutti e dieci i punti di riferimento sono corretti e entrambe le lacune vengono individuate.

### Risposta attesa

Edificio B in marzo. Il contratto V1 include il trasferimento per la manutenzione W4. Il report V2 conferma W4. La fattura V3 addebita inoltre 85 EUR di trasferimento.

L'amministrazione chiarisce gli 85 EUR con il fornitore. L'assegnazione a W4 giustifica una domanda di chiarimento, non ancora una riduzione.

## 12. Trasferimento alla tua azienda

Scegli con la persona responsabile un processo delimitato. Sostituisci i file di esempio con i tuoi documenti approvati. Defini per ogni fonte il proprietario, la data di aggiornamento e i destinatari. Misura tempo ed errori per casi di pari difficoltà. Considera il controllo delle fonti e il lavoro di correzione.

**Chi decide sul passaggio successivo?** · Amministrazione degli immobili

**Identificativo del caso** · Edificio, periodo e prestazione

**Come riconoscete se il nuovo metodo di lavoro è utile?** · Voci inserite due volte da ricontrollare

[Configurare una base di conoscenza con file di esempio](../knowledge-transfer.md) · [Come funziona la collaborazione degli agenti](../multi-agent.md) · [Tempo necessario e progetto pilota](pilot.md) · [Tutti i casi pratici](../multi-agent-use-cases.md)

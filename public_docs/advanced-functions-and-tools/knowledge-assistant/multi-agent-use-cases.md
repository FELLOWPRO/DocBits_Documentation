# 12 casi pratici con più agenti

Quale attività fa perdere tempo alla vostra squadra ogni settimana? Scegliete un caso e provatelo prima con i dati inventati nell'incarico. Non servono vostri file.

## Quale compito vuoi risolvere?

Seleziona qui sotto il tuo ambito. I casi brevi funzionano direttamente nella chat. Nelle pagine di esercizio collegate trovi file, ruoli e domande di controllo per lavorare con basi di conoscenza proprie.

| Laboratorio pratico | Domanda | Grandezza di misura |
| --- | --- | --- |
| [Acquisti](multi-agent-use-cases/supplier-change.md) | Quali componenti dovremmo ricontrollare in caso di conversione? | Articoli senza prova corrispondente |
| [Manutenzione](multi-agent-use-cases/maintenance-handover.md) | Quale delle due pompe identiche è stata modificata? | Domande di chiarimento della sostituzione fino alla scelta corretta del ricambio |
| [Vendite](multi-agent-use-cases/tender-check.md) | Quale posizione non possiamo ancora offrire in modo vincolante? | Requisiti aperti prima della presentazione dell'offerta |
| [Assistenza](multi-agent-use-cases/service-diagnosis.md) | Il nuovo difetto ha la stessa causa dell'ultimo? | Casi con soluzione documentata già alla prima conversazione |
| [Studio legale](multi-agent-use-cases/legal-offers.md) | Quali importi sono stati effettivamente offerti? | Bozze classificate per errore come offerte |
| [Immobili](multi-agent-use-cases/property-charges.md) | Quale prestazione è stata addebitata due volte? | Voci inserite due volte da ricontrollare |
| [Risorse umane](multi-agent-use-cases/onboarding.md) | Come riconosce una nuova collega che il processo standard qui non basta? | Eccezioni riconosciute correttamente in un test alla cieca |
| [Edilizia](multi-agent-use-cases/construction-changes.md) | Quale prestazione è cambiata rispetto allo stato incaricato? | Modifiche senza incarico assegnato |
| [Logistica](multi-agent-use-cases/freight-handover.md) | In quale punto di consegna è documentata la prima divergenza? | Tempo fino al fascicolo di prove completo |
| [IT](multi-agent-use-cases/it-instructions.md) | Quale istruzione di lavoro dobbiamo rivedere dopo l'aggiornamento? | Passaggi obsoleti dopo l'aggiornamento |
| [Qualità](multi-agent-use-cases/quality-check.md) | La misura correttiva è stata verificata sul lotto successivo? | Misure senza ricontrollo documentato |
| [Supporto clienti](multi-agent-use-cases/customer-promises.md) | Quali impegni dell'ultima conversazione sono ancora aperti? | Impegni con stato non chiarito |

[Tutti i dodici pacchetti di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/Company-Brain-it-144.zip) · [Tempo necessario e progetto pilota](multi-agent-use-cases/pilot.md)

## Avvio con due agenti

1. Aprite una nuova chat in Company Brain. Scegliete sotto il campo di input l'agente per ricerche approfondite. Copiate l'intero incarico di un esempio nel campo di input e inviatelo.
2. Aprite le chiamate degli strumenti e verificate che entrambe le sottoattività siano completate. Due paragrafi da soli non provano una delega. Se la funzione manca, fate partire i due controlli in chat separate e confrontate i risultati da soli.

Le immagini mostrano l’incarico completo o una parte. Copiate tutto il testo dal blocco di codice. Il caso del cambio fornitore include anche una risposta reale dell’ambiente di prova. Confrontate i risultati con le risposte attese. Spetta al vostro team decidere cosa approvare.

[Come funziona la collaborazione degli agenti](multi-agent.md) · [Configurare una base di conoscenza con file di esempio](knowledge-transfer.md)

## 1. Acquisti · Cambio fornitore

Quali componenti dovremmo ricontrollare in caso di conversione?

**Documenti per il test pratico** · Distinta base, notifica di modifica, lista di approvazione

**Incarico da copiare**

```text
Quali componenti dovremmo ricontrollare in caso di conversione?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
La distinta base S1 indica D7/A. La modifica S2 sostituisce D7/A con D7/B. L'approvazione S3 indica solo D7/A.
Agente A · Metti in corrispondenza i numeri articolo vecchi e nuovi. Segna le corrispondenze non chiarite.
Agente B · Determina a quale numero articolo e revisione si riferisce ogni approvazione.
Attendi entrambi. Collega i risultati tramite Articolo e revisione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-1.png" alt="Cambio fornitore · In chat prima dell&#x27;invio"><figcaption><p>Cambio fornitore · In chat prima dell&#x27;invio</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-it-13.png" alt="Risposta ottenuta nella prova di cambio fornitore. L’approvazione cita solo D7/A."><figcaption><p>Risposta ottenuta nella prova di cambio fornitore. L’approvazione cita solo D7/A.</p></figcaption></figure>

**Risposta attesa** · Per D7/B manca l'approvazione. Gli acquisti chiedono la nuova revisione prima di ordinare.

* Responsabile · Acquisti e responsabilità qualità
* Grandezza di misura · Articoli senza prova corrispondente

## 2. Manutenzione · Salvaguardare le competenze prima della pensione

Quale delle due pompe identiche è stata modificata?

**Documenti per il test pratico** · Verbale di consegna, registro manutenzione, lista ricambi

**Incarico da copiare**

```text
Quale delle due pompe identiche è stata modificata?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Il passaggio di consegna H1 indica P7-12 e P7-13. Il registro manutenzione H2 annota la modifica di P7-13. Secondo H3 solo la pompa modificata ha bisogno di D8 invece di D7.
Agente A · Cerca soprannomi e numeri di serie corrispondenti. Indica i casi dubbi.
Agente B · Assegna a ogni numero di serie l'ultima modifica documentata e il ricambio adatto.
Attendi entrambi. Collega i risultati tramite Numero di serie. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-2.png" alt="Salvaguardare le competenze prima della pensione · In chat prima dell&#x27;invio"><figcaption><p>Salvaguardare le competenze prima della pensione · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · P7-13 ha bisogno di D8. La sostituzione controlla il numero di serie sul dispositivo prima di ordinare il pezzo.

* Responsabile · Responsabile di turno
* Grandezza di misura · Domande di chiarimento della sostituzione fino alla scelta corretta del ricambio

## 3. Vendite · Bando di gara

Quale posizione non possiamo ancora offrire in modo vincolante?

**Documenti per il test pratico** · Capitolato delle prestazioni, schede prodotto, aggiunte

**Incarico da copiare**

```text
Quale posizione non possiamo ancora offrire in modo vincolante?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
La posizione 14 richiede secondo T1 almeno 60 litri al minuto. Il foglio dati T2 documenta 55 litri al minuto. L'aggiunta T3 cambia solo il colore.
Agente A · Estrai tutti i requisiti obbligatori con numero di posizione e unità.
Agente B · Cerca nelle schede prodotto approvate il valore documentato e l'unità.
Attendi entrambi. Collega i risultati tramite Posizione e unità. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-3.png" alt="Bando di gara · In chat prima dell&#x27;invio"><figcaption><p>Bando di gara · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · Per la posizione 14 mancano 5 litri al minuto. Le vendite chiariscono un'alternativa prima di promettere la prestazione.

* Responsabile · Responsabile vendite
* Grandezza di misura · Requisiti aperti prima della presentazione dell'offerta

## 4. Assistenza · Reclamo

Il nuovo difetto ha la stessa causa dell'ultimo?

**Documenti per il test pratico** · Ticket di guasto, note di versione, report di impiego

**Incarico da copiare**

```text
Il nuovo difetto ha la stessa causa dell'ultimo?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Il ticket F1 segnala E7 sul modello M4 con versione 3.2. Il report F2 descrive E7 su M4 con versione 3.1 dopo una rottura di un cavo. Un test per 3.2 manca.
Agente A · Confronta sintomi, serie di costruzione e livello software. Tratta le somiglianze come indizi.
Agente B · Verifica quali misure sono state documentate per esattamente questo livello e se il difetto si è ripresentato.
Attendi entrambi. Collega i risultati tramite Serie di costruzione e versione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-4.png" alt="Reclamo · In chat prima dell&#x27;invio"><figcaption><p>Reclamo · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · Il codice di errore coincide. Per la versione più recente la causa è aperta. L'assistenza richiede il verbale di collaudo.

* Responsabile · Responsabile assistenza
* Grandezza di misura · Casi con soluzione documentata già alla prima conversazione

## 5. Studio legale · Preparare un accordo transattivo

Quali importi sono stati effettivamente offerti?

**Documenti per il test pratico** · Lettera dell'avvocato, bozza, nota interna della stessa pratica

**Incarico da copiare**

```text
Quali importi sono stati effettivamente offerti?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Pratica L7 del 12 maggio. La lettera L1 offre 8200 EUR subordinatamente al consenso. La bozza L2 indica 9000 EUR. La nota interna L3 indica 9500 EUR.
Agente A · Elenca solo le affermazioni della controparte con importo, riserva, data e punto di riferimento.
Agente B · Assegna ogni importo a una fonte. Separa quadro interno, bozza e lettera ricevuta.
Attendi entrambi. Collega i risultati tramite Numero di ruolo e stato del documento. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-5.png" alt="Preparare un accordo transattivo · In chat prima dell&#x27;invio"><figcaption><p>Preparare un accordo transattivo · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · Solo 8200 EUR provengono dalla lettera della controparte. Lo studio verifica la riserva e tiene fuori dal riscontro il limite interno.

* Responsabile · Avvocato responsabile
* Grandezza di misura · Bozze classificate per errore come offerte

## 6. Immobili · Verificare le spese condominiali

Quale prestazione è stata addebitata due volte?

**Documenti per il test pratico** · Contratto di manutenzione, report del portiere, fatture

**Incarico da copiare**

```text
Quale prestazione è stata addebitata due volte?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Edificio B in marzo. Il contratto V1 include il trasferimento per la manutenzione W4. Il report V2 conferma W4. La fattura V3 addebita inoltre 85 EUR di trasferimento.
Agente A · Determina per ogni edificio le prestazioni incluse nel forfait.
Agente B · Assegna alle prestazioni extra fatturate i report di intervento.
Attendi entrambi. Collega i risultati tramite Edificio, periodo e prestazione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-6.png" alt="Verificare le spese condominiali · In chat prima dell&#x27;invio"><figcaption><p>Verificare le spese condominiali · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · L'amministrazione chiarisce gli 85 EUR con il fornitore. L'assegnazione a W4 giustifica una domanda di chiarimento, non ancora una riduzione.

* Responsabile · Amministrazione degli immobili
* Grandezza di misura · Voci inserite due volte da ricontrollare

## 7. Risorse umane · Inserimento di nuovo personale

Come riconosce una nuova collega che il processo standard qui non basta?

**Documenti per il test pratico** · Passaggio di consegna verificato, istruzione di lavoro, casi eccezionali anonimizzati

**Incarico da copiare**

```text
Come riconosce una nuova collega che il processo standard qui non basta?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
L'istruzione di lavoro A1 consente la rispedizione dopo controllo dell'indirizzo. Il passaggio A2 richiede un confronto in caso di indirizzo di consegna divergente. Il caso A3 indica un nuovo indirizzo di consegna.
Agente A · Crea dalla valida istruzione di lavoro i passaggi normali.
Agente B · Trova nei protocolli dei casi le caratteristiche che hanno provocato una domanda di chiarimento.
Attendi entrambi. Collega i risultati tramite Passaggio del processo. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-7.png" alt="Inserimento di nuovo personale · In chat prima dell&#x27;invio"><figcaption><p>Inserimento di nuovo personale · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · La nuova collega riconosce l'eccezione e chiarisce l'indirizzo prima della spedizione. Il responsabile di squadra integra l'istruzione di lavoro dopo la verifica.

* Responsabile · Responsabile di squadra
* Grandezza di misura · Eccezioni riconosciute correttamente in un test alla cieca

## 8. Edilizia · Verificare una variante in corso d’opera

Quale prestazione è cambiata rispetto allo stato incaricato?

**Documenti per il test pratico** · Capitolato delle prestazioni, ordine di modifica, diario di cantiere

**Incarico da copiare**

```text
Quale prestazione è cambiata rispetto allo stato incaricato?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Incarico B8, posizione 6. Il capitolato B1 indica 40 m. L'ordine di modifica B2 aumenta a 45 m. Il diario di cantiere B3 documenta il 14 maggio 48 m.
Agente A · Elenca separatamente le quantità originariamente ordinate e le posizioni modificate.
Agente B · Cerca l'esecuzione effettivamente documentata con la data. Segna le prove mancanti.
Attendi entrambi. Collega i risultati tramite Incarico e posizione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-8.png" alt="Verificare una variante in corso d’opera · In chat prima dell&#x27;invio"><figcaption><p>Verificare una variante in corso d’opera · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · La direzione lavori cerca l'incarico per i 3 m aggiuntivi. I 40 m originariamente ordinati sono la base sbagliata per questa differenza.

* Responsabile · Responsabile di progetto
* Grandezza di misura · Modifiche senza incarico assegnato

## 9. Logistica · Danno in trasporto

In quale punto di consegna è documentata la prima divergenza?

**Documenti per il test pratico** · Lista di imballaggio, bolla di trasporto, verbale di ricevimento merci, descrizioni delle immagini

**Incarico da copiare**

```text
In quale punto di consegna è documentata la prima divergenza?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Spedizione S9. La lista di imballaggio P1 indica alle 08 12 cartoni. La bolla P2 indica alle 09 12. Il ricevimento merci P3 conta alle 14 11. Un controllo intermedio manca.
Agente A · Crea una cronologia per ogni numero di spedizione con quantità e stato.
Agente B · Verifica la prima divergenza ed elenca tutte le lacune nella catena di consegna. Non dedurre responsabilità.
Attendi entrambi. Collega i risultati tramite Numero di spedizione e momento. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-9.png" alt="Danno in trasporto · In chat prima dell&#x27;invio"><figcaption><p>Danno in trasporto · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · Alle 14 manca per la prima volta in modo documentato un cartone. La logistica richiede la prova di consegna. Il momento della perdita resta aperto.

* Responsabile · Squadra reclami
* Grandezza di misura · Tempo fino al fascicolo di prove completo

## 10. IT · Cambio di versione

Quale istruzione di lavoro dobbiamo rivedere dopo l'aggiornamento?

**Documenti per il test pratico** · Note di rilascio, istruzioni interne, casi di supporto ripuliti

**Incarico da copiare**

```text
Quale istruzione di lavoro dobbiamo rivedere dopo l'aggiornamento?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Nella nota I1 della versione R4, l’opzione Invio immediato diventa Invio diretto. La guida I2 usa ancora Invio immediato al passaggio 3. Il ticket I3 rimanda al passaggio 3.
Agente A · Elenca le impostazioni modificate con la denominazione precedente e quella nuova.
Agente B · Cerca istruzioni e casi con le denominazioni vecchie. Indica ogni passaggio interessato.
Attendi entrambi. Collega i risultati tramite Versione e impostazione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-10.png" alt="Cambio di versione · In chat prima dell&#x27;invio"><figcaption><p>Cambio di versione · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · La redazione aggiorna il passaggio 3 e verifica il riferimento nel ticket. Chiede poi a un nuovo collega di trovare l’opzione seguendo la guida.

* Responsabile · Responsabili di prodotto
* Grandezza di misura · Passaggi obsoleti dopo l'aggiornamento

## 11. Qualità · Deviazione ricorrente

La misura correttiva è stata verificata sul lotto successivo?

**Documenti per il test pratico** · Verbali di controllo, lista misure, report di follow-up

**Incarico da copiare**

```text
La misura correttiva è stata verificata sul lotto successivo?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Lotto Q8, misura M2. Il report Q1 richiede entro il 15 giugno una sostituzione del filtro. Q2 comunica completato il 12 giugno. Per il lotto successivo Q9 in Q3 manca un valore di misura.
Agente A · Determina per ogni deviazione la misura concordata e la data prevista.
Agente B · Cerca nel report di follow-up la prova di efficacia. Una sola annotazione di chiusura non basta.
Attendi entrambi. Collega i risultati tramite Lotto e ID misura. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-11.png" alt="Deviazione ricorrente · In chat prima dell&#x27;invio"><figcaption><p>Deviazione ricorrente · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · La sostituzione del filtro è documentata. Il controllo qualità richiede per Q9 il valore di misura prima di confermare l'efficacia.

* Responsabile · Responsabile qualità
* Grandezza di misura · Misure senza ricontrollo documentato

## 12. Supporto clienti · Rinnovo del contratto

Quali impegni dell'ultima conversazione sono ancora aperti?

**Documenti per il test pratico** · Verbale della conversazione, contratto, aggiunta, report di prestazione

**Incarico da copiare**

```text
Quali impegni dell'ultima conversazione sono ancora aperti?
Avvia due subagenti in parallelo con spawn_agent. Tu e i subagenti dovete usare solo questo testo, senza consultare basi di conoscenza o siti web.
Cliente K4. Il verbale K1 indica il desiderio di supporto giornaliero. L'aggiunta K2 conferma report settimanali. La prova di prestazione K3 contiene solo il report mensile.
Agente A · Distingui desiderio del cliente, affermazione orale e impegno confermato per iscritto.
Agente B · Verifica per quali impegni scritti esiste una prova di prestazione.
Attendi entrambi. Collega i risultati tramite Identificativo cliente e prestazione. Indica prove e domande aperte. Solo lettura. Se la delega non è possibile, dillo.
```

<figure><img src="../../.gitbook/assets/cb-workshop-it-12.png" alt="Rinnovo del contratto · In chat prima dell&#x27;invio"><figcaption><p>Rinnovo del contratto · In chat prima dell&#x27;invio</p></figcaption></figure>

**Risposta attesa** · Il referente clienti chiede i report settimanali. Per il supporto giornaliero qui esiste solo un desiderio.

* Responsabile · Responsabili del cliente
* Grandezza di misura · Impegni con stato non chiarito

## Dall'esempio al proprio tentativo pilota

Create una vostra base di conoscenza per il test. Inserite solo documenti autorizzati. Sostituite nell'incarico i dati inventati con un riferimento a questa raccolta. Fate indicare per ogni risultato il file e il punto di riferimento.

Rimuovete in una copia di test una prova. La lacuna viene rilevata? Confrontate anche un caso con dati contraddittori. Fate verificare a una seconda persona le affermazioni rispetto agli originali.

Misurate i minuti per caso prima e dopo il test, incluse verifica delle fonti e lavoro di correzione. Con 24 casi al mese e 15 invece di 20 minuti per caso la squadra risparmia 120 minuti. È un esempio di calcolo. Annotate anche le eccezioni trascurate e i falsi allarmi.

[Come funziona la collaborazione degli agenti](multi-agent.md) · [Configurare una base di conoscenza con file di esempio](knowledge-transfer.md)

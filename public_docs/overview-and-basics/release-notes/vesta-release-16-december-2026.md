# VESTA · Versione di dicembre V2612 (Prevista)

> **Disponibile nell’ambiente di prova dall’8 dicembre 2026. Il passaggio in produzione è previsto per mercoledì 16 dicembre 2026.**

Questa anteprima riflette l’ambiente di prova all’11 dicembre. La disponibilità dipende dalla versione finale, dai moduli attivi e dalle autorizzazioni.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/it.mp4" %}

## Nuove funzionalità

Con V2612, DocBits introduce due versioni OCR, **Nexus** e **Nexus Classic**.

### Company Brain

Fai domande sui documenti della tua organizzazione e apri i passaggi citati per verificare le risposte. Ad esempio, confronta una scheda prodotto con i certificati del fornitore per individuare quello che scade per primo e quello privo di data di scadenza.

Gli amministratori possono attivare Company Brain in **Impostazioni → Moduli → Integrazione documenti**. I team possono organizzare i documenti in basi di conoscenza, condividere fonti e usare agenti per le domande ricorrenti.

Se abilitato, il grafo della conoscenza collega il fornitore, l’articolo e i relativi certificati. Il team può riunire i documenti in una base di conoscenza e assegnarli a un agente per controlli periodici. L’amministratore sceglie i modelli e le funzioni disponibili. L’app web 11.55.6 include l’interfaccia Company Brain 0.10.23. L’elenco dei servizi non indica la versione del server Company Brain.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Configurare una base di conoscenza](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat con le fonti](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Acquisizione ordini

L’acquisizione ordini (Order Intake) prepara un ordine di vendita da un’email del cliente o da testo incollato. DocBits confronta ogni riga con l’anagrafica articoli. Se il cliente chiede «due filtri» senza codice, è possibile confrontare i suggerimenti e scegliere il filtro corretto prima dell’approvazione. Per gli ordini via email si possono anche chiedere chiarimenti al cliente.

L’organizzazione deve disporre di **AI Workforce**. L’amministratore assegna i permessi e configura un’esportazione attiva per **Sales Order (Order Intake)**. Gli ordini in PDF non sono ancora supportati.

In sandbox è riuscita un’esportazione verso **Infor M3**. L’elaborazione del testo incollato può ancora bloccarsi. Restano da verificare la correzione in sandbox e le altre destinazioni ERP.

[Acquisizione ordini](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Attivazione](../../end-user-and-partner-section/end-user-section/order-intake.md#attivazione) · [Controllare un nuovo ordine](../../end-user-and-partner-section/end-user-section/order-intake.md#controllare-un-nuovo-ordine) · [Configurare l'esportazione ERP (amministratori)](../../end-user-and-partner-section/end-user-section/order-intake.md#configurare-lesportazione-erp-amministratori)

### Delega delle approvazioni

**Anteprima · Disponibilità da confermare per V2612**

Scegli chi può gestire le tue approvazioni personali durante le ferie. In caso di assenza imprevista il responsabile può attivare subito la sostituzione. [Delega delle approvazioni](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Dal rapporto Touchless Intelligence ai documenti

Selezionare un motivo di intervento manuale, il periodo e il tipo di documento, quindi aprire **Documenti**. Il pannello laterale mantiene visibili il motivo, l’area interessata, il conteggio e i filtri. La ricerca per fornitore permette di capire se più documenti presentano lo stesso problema. Quando è disponibile una proposta di modifica, il dettaglio mostra il problema e l’anteprima. L’applicazione delle modifiche selezionate è ancora in verifica.

[Usare il pannello](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence: Proposte di modifica e report](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Flussi di lavoro, richieste di informazioni ed esportazioni

* **Individuare un flusso.** Cercare il registro tramite l’ID documento e aprirlo in un’altra finestra per lasciare visibile la dashboard. Le note sulle schede forniscono indicazioni nel passaggio pertinente. Resta da verificare la persistenza dopo il salvataggio e la riapertura. [Registri dei flussi di lavoro](../../administration-and-setup/workflow/workflow-logs.md)
* **Riavviare i flussi in corso.** Selezionare uno o più documenti, quindi i flussi da riavviare. È stata verificata la finestra di selezione. Restano da verificare l’esecuzione, i permessi e il registro.
* **Richiedere informazioni.** Con *Pending Input* il destinatario risponde mentre il documento rimane in sola lettura. Il documento torna quindi al team. Il percorso è stato provato in sandbox. Email, promemoria e scadenza restano da verificare. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Riprovare l’esportazione verso una destinazione.** Se l’archivio accetta il documento ma l’ERP lo rifiuta, il nuovo invio deve riguardare solo l’ERP. La modifica è inclusa nelle versioni candidate. Manca una prova completa con errore parziale.

### Ordini di acquisto e fatture elettroniche

* **Verificare le righe d’ordine.** Il PDF e i dati dell’ordine scorrono indipendentemente. Su schermi stretti il PDF compare sopra i dati. Un’impostazione per tipo di documento limita l’elenco alle righe abbinabili e permette di mostrarle tutte. È stato verificato il percorso predefinito. Il test completo con filtro attivo è ancora aperto. [Dashboard degli ordini di acquisto](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Riscontrare l’origine di un valore.** La cronologia dei campi di testata può indicare se il valore proviene dall’estrazione, da una regola, da uno script o dai dati anagrafici. Alcune sequenze sono ancora in verifica. Gli script possono leggere il contenuto elettronico originale, compresi i dati assenti dalla rappresentazione visiva. Resta da verificare la selezione del campo negli editor delle regole.

## Partner e consulenza

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v1/it.mp4" %}

**Quanto tempo puoi dedicare ai clienti?** Chiedi a Company Brain di trovare il passaggio nella guida cliente caricata. La chat DocBits aiuta a verificare le impostazioni. Con MCP puoi confrontare i campi di destinazione e preparare i punti aperti. Il cliente controlla la ricezione nell’ERP e approva le modifiche.

> Stima per una configurazione ricorrente con connessione Infor esistente, profilo verificato e modello pronto. Manca uno studio sui tempi.

| Manuale | Con chat | Con MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

Nell’esempio, il tempo stimato per il confronto dei campi scende da 60 a 32 minuti. Il totale include già questo risparmio.

Dieci configurazioni complete con MCP potrebbero liberare 13,5 ore al mese prima di sottrarre preparazione e correzioni.

[**Modulo di test**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Ripeti e valuta un test salvato in DocBits o tramite un agente MCP collegato. Il tempo risparmiato riutilizzando i passaggi è escluso dal calcolo. I consulenti junior possono porre domande senza memorizzare menu e campi.

L’esempio Infor richiede le relative funzioni e autorizzazioni. Per eseguire i test tramite MCP, un amministratore dell’organizzazione abilita l’avvio esterno in **Impostazioni → Testing → Input** e lascia aperta la scheda.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Assistente impostazioni](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Miglioramenti

L’editor di layout consente di annullare, ripristinare e visualizzare in anteprima le modifiche. I dati esportati dalla dashboard usano i formati numerici e di data di Excel per facilitare calcoli e ordinamento.

* **Layout e impostazioni.** Dall’elenco si può aprire un layout esistente senza crearne uno nuovo. L’assistente indica chi ha disattivato un’impostazione e quando, se queste informazioni figurano nella cronologia.
* **eDocs e posta elettronica.** I formati sono raggruppati per paese, con anteprima XML, JSON e PDF. La schermata di modifica di un account OAuth permette di sostituire il client secret. È stata verificata la schermata. Resta da provare un’importazione dopo la rotazione.
* **Live Testing.** Importare un modello di test JSON nel browser autenticato o avviare un’esecuzione tramite MCP. Dopo l’eliminazione, l’annullamento o il riordino di passaggi registrati, la numerazione corrisponde al registro. [Modelli](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Prestazioni

L’app richiede i dati degli abbonamenti una volta per sessione e carica i saldi solo quando servono. Al salvataggio, DocBits elimina solo le voci di cache interessate ed evita di elaborare due volte i valori estratti.

In una prova con un documento sintetico di 10,02 MB, il tempo di preparazione dei dati si è ridotto del **54,8%**. Il risparmio complessivo dipende dalle dimensioni, dalle regole e dal carico del sistema.

* **Avvio.** Due nuove sessioni sandbox hanno effettuato una richiesta di abbonamento ciascuna. Otto richieste misurate hanno impiegato da 50 a 118 ms, in media 77,9 ms. Il saldo viene caricato aprendo la vista dei consumi.
* **Salvataggio.** Nel test descritto sopra la preparazione è passata da 84,6–93,7 ms a 36,9–41,0 ms. Su 762 salvataggi osservati in sandbox non si sono verificati errori di pulizia dei dati. Lo svuotamento selettivo della cache è stato confermato su quattro istanze API.
* **Elaborazione parallela.** L’API raggruppa le richieste per gli alias anagrafici e le regole di convalida. Il dimensionamento automatico considera le attività in attesa con priorità normale. La riparazione degli indici prosegue dopo il primo blocco e salta le organizzazioni con ricerca vettoriale disattivata. L’effetto in produzione sarà misurabile dopo il rilascio.

## Correzioni di errori

* Nelle fatture CII le maggiorazioni di prezzo sono incluse negli addebiti di riga e nel totale degli addebiti in testata.
* La divisione tramite codice a barre o QR rimane impostata dopo il ricaricamento. Scorrendo il filtro degli assegnatari, l’elenco non torna più all’inizio.
* Una nuova importazione di un ordine di grandi dimensioni ne conserva le righe. Quando un flusso raggiunge il limite di annidamento, viene indicato il motivo dell’arresto.

* **Estrazione e abbinamento.** Un timeout temporaneo durante la lettura della struttura di estrazione attiva un nuovo tentativo. Una tolleranza di quantità ricevuta come testo non blocca più l’esportazione. In staging lo stesso ordine da 7.000 righe è stato importato due volte conservando tutte le righe.
* **Dashboard e fornitori.** Un collegamento diretto apre il registro anche se il documento non compare tra i risultati visibili. La creazione di un fornitore si apre anche dopo la rimozione di un vecchio campo personalizzato. Le attività rispettano l’ordine locale di giorno e mese.
* **Rapporti ed esportazioni.** Il tasso diagnostico Touchless utilizza i conteggi completi del server. Un messaggio spiega il blocco dell’esportazione duplicata nel caso verificato. L’esportazione in blocco della dashboard rilascia il blocco prima del timeout. Su una precedente versione sandbox sono state osservate 472 esecuzioni in otto ore senza timeout.

## La versione in cifre

* **1.804 pull request relative al rilascio** dal 17 novembre all’11 dicembre alle 18:05 CET. Di queste, 1.751 riguardano i 16 servizi e 53 il nuovo pacchetto Company Brain. I 17 repository registrano in totale 4.679 merge, inclusi quelli esterni alle versioni confrontate.
* **15.392 definizioni di test aggiunte e 2.528 rimosse**, con un incremento netto di 12.864 nei 16 repository. In 594 rapporti distinti sono stati individuati 1.855 nuovi ID di casi di test documentati e 9.097 passaggi con esito.
* **Almeno 486.712 esecuzioni automatizzate** hanno restituito un risultato nelle sandbox UE e USA. Si contano 480.502 esiti positivi e 6.210 negativi. Altre 7.701 esecuzioni sono state saltate. Le cifre comprendono le ripetizioni su versioni diverse. Per 49.561 esecuzioni con risultato, la revisione o l’albero dei file coincide con una versione candidata.

Le verifiche finali comprendono i permessi al secondo livello di approvazione, il nuovo invio dopo un’esportazione parziale, l’elaborazione OCR e l’attivazione di Company Brain con accesso alle fonti separato per organizzazione.

## Versioni in produzione e in sandbox all’11 dicembre

I due ambienti segnalano 15/15 servizi caricati. Ideas espone anche una versione senza indicatore di stato. Per Auth Bridge differiscono solo i marcatori di versione e distribuzione. Le 53 PR di Company Brain si aggiungono alle righe in tabella.

| Componente | Produzione | Candidata in sandbox | PR del rilascio |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Note di rilascio](README.md) · [VESTA · Versione di novembre V2611](vesta-hotfix-18-november-2026.md)

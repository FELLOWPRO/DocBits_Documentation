# Configurare la riconciliazione delle unità di misura

Con **Unit of measure reconcile** Company Brain può spiegare, per una singola fattura, perché quantità, unità o prezzo non coincidono con l'ordine di acquisto, l'entrata merci o la polizza di carico. Confronta i quattro documenti riga per riga, li converte in un'unità di base e indica il fattore di conversione con la sua fonte. Questa pagina è per gli **amministratori**. I tuoi utenti trovano gli esempi di domande in [Farsi spiegare in chat le differenze nelle unità di misura](uom-reconcile.md).

La funzione è un interruttore **per organizzazione** ed è **disattivata per impostazione predefinita**. Legge soltanto: non modifica documenti, unità o fattori.

{% hint style="info" %}
Come la funzione si comporti con i tuoi documenti e nel tuo ambiente non è oggetto di questa pagina. Gli esempi nella pagina per gli utenti sono documenti demo inventati, i cui valori sono stati ricalcolati nei test automatici della funzione.
{% endhint %}

## Attivarla

1. Apri **Company Brain** → **Settings** e scegli la scheda **Organisation**. Solo gli amministratori vedono questa scheda.
2. Scorri fino a **Functions**.
3. Attiva **Unit of measure reconcile**.

L'impostazione vale per l'intera organizzazione. Nell'interfaccia in tedesco l'interruttore si chiama **Mengeneinheiten-Abgleich**.

## Prerequisiti

L'assistente può confrontare solo ciò che esiste in DocBits.

* **Fattura.** La fattura è in DocBits con la sua tabella delle righe estratta (numero articolo, quantità, unità, prezzo unitario, importo netto).
* **Ordine di acquisto.** L'ordine di acquisto è disponibile in DocBits, per esempio tramite la sincronizzazione ERP o un'importazione. La fattura deve indicare il numero dell'ordine di acquisto, oppure la fattura ERP deve riportarlo.
* **Entrata merci e polizza di carico.** Le entrate merci e i dati della polizza di carico sono disponibili in DocBits, per esempio tramite la sincronizzazione ERP o un'importazione. Senza un'entrata merci l'assistente mostra una lacuna e lavora con l'unità di base dell'anagrafica articoli, se presente.
* **Anagrafica articoli con unità di base e fattore.** La riga dell'ordine di acquisto riporta l'unità di base e il fattore di conversione dell'articolo. È la fonte più affidabile di un fattore. Senza di essa l'assistente ricava un fattore dalla consegna o usa la tabella standard per peso e volume.
* **Tolleranze nel tipo di documento INVOICE.** Se desideri tolleranze proprie per quantità e prezzo unitario, configurale nelle impostazioni del PO match del tipo di documento **INVOICE** e attiva lì la tolleranza. Senza una tolleranza configurata si applica quella standard.

## Cosa verificare prima e dopo l'attivazione

1. **Qualità dei dati anagrafici.** Un fattore mancante porta a **«factor not determinable»**, e un fattore ricavato solo dall'entrata merci porta a **«not verifiable»**. Controlla l'unità di base e il fattore degli articoli su cui i tuoi utenti fanno domande. Un fattore che contraddice la tabella standard (per esempio 1 gal = 4,54609 l) viene segnalato come **conflitto di fattore** e non viene confrontato nulla con esso.
2. **Tolleranze.** Verifica quali tolleranze si applicano nella tua organizzazione. L'assistente le legge come il confronto con l'ordine di acquisto: tolleranza dell'articolo, poi l'impostazione del tipo di documento INVOICE (solo se la tolleranza vi è attivata) e, per il totale, la tolleranza sul totale del tipo di documento o le impostazioni di arrotondamento. Se nessuna di queste è configurata, si applica lo **standard** dello 0,1 percento per quantità e prezzo unitario e di 2,00 per il totale. La risposta lo indica come **«Standard»**.
3. **Prova con una fattura nota.** Fai una domanda in **Chat** con l'agente **Smart Reasoning** su una fattura di cui conosci ordine di acquisto, entrata merci e polizza di carico. Confronta quantità, unità, fattore e la sua fonte con i documenti in DocBits.
4. **Prova con una fattura coerente.** Una fattura senza differenze non deve mostrare alcuno scostamento.
5. **Prova come utente di un'altra sotto-organizzazione.** La fattura non deve essere trovata.

## Chi vede quali fatture

La funzione segue la **vista della sotto-organizzazione dell'utente che fa la domanda**. Le fatture di altre sotto-organizzazioni non vengono trovate: l'assistente risponde di non aver trovato alcuna fattura e non indica se la fattura esista. Ordini di acquisto, entrate merci e polizze di carico vengono letti all'interno dell'organizzazione e della sotto-organizzazione della fattura. Un utente che segnala «no invoice found» per una fattura esistente sta quindi spesso lavorando in una sotto-organizzazione diversa.

## Protezione dei dati

* L'assistente lavora con i dati della **tua organizzazione** e solo per le fatture che l'utente che chiede può vedere.
* La funzione **legge soltanto**. Non scrive nulla in DocBits né nel tuo ERP.
* Il testo dei documenti viene ridotto a **codici**, per esempio numeri articolo, unità e numeri di documento. Testi liberi come descrizioni, note e nomi non vengono trasmessi.
* La risposta indica gli ID dei documenti come fonti. Chi vede la risposta vede questi ID.

## Limiti di questa fase

* **Una fattura per domanda.** Non esiste una valutazione su molte fatture.
* **Solo fatture.** Per altri tipi di documento, per esempio le bolle di consegna, la funzione non trova un punto di partenza.
* **Al massimo 50 righe di fattura e 5 ordini di acquisto per domanda.** La risposta mostra che cosa è stato escluso («lacune»).
* **Consegne parziali, fatture parziali e note di credito** non vengono valutate come scostamento. Le righe con quantità o importo negativi non vengono confrontate.
* **Valuta.** Se la valuta della fattura differisce da quella dell'ordine di acquisto o è sconosciuta, prezzo e totale non sono confrontabili.
* **Numeri ambigui** come «12,500» non vengono interpretati a caso e non vengono confrontati.
* **Nessuna manutenzione dei fattori.** La funzione non modifica fattori, unità o tolleranze. I suggerimenti di correzione non fanno parte di questa funzione.
* **Il motivo della corrispondenza** proviene dal log del PO match. Se DocBits non ha registrato nulla per una riga, la risposta dice «not logged».

Vedi anche: [Farsi spiegare in chat le differenze nelle unità di misura](uom-reconcile.md), [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

# Farsi spiegare in chat le differenze nelle unità di misura

Se la quantità, l'unità o il prezzo di una fattura non coincidono con l'ordine di acquisto, l'entrata merci o la polizza di carico, Company Brain può dirti **perché**. Fai una domanda su una singola fattura. L'assistente confronta riga per riga fattura, ordine di acquisto, entrata merci e polizza di carico, converte tutto in un'unica unità di base e indica il fattore di conversione e la sua provenienza. Senza questa funzione dovresti controllare personalmente due o tre punti.

{% hint style="info" %}
Questa funzione è facoltativa e **disattivata per impostazione predefinita**. Un amministratore la attiva per organizzazione (vedi [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md)). Se l'assistente non confronta i documenti, chiedi al tuo amministratore se **Unit of measure reconcile** è attivato.
{% endhint %}

{% hint style="info" %}
Gli esempi in questa pagina utilizzano **documenti demo inventati**. I valori sono stati ricalcolati nei test automatici della funzione. Come la funzione si comporti con i tuoi documenti e nel tuo ambiente non è oggetto di questa pagina.
{% endhint %}

## Cosa ottieni

Per una fattura l'assistente confronta, per ogni riga di fattura, **quantità, unità, prezzo per unità e totale** nei seguenti documenti:

1. **Fattura**
2. **Ordine di acquisto**
3. **Entrata merci**
4. **Polizza di carico**

Converte ogni documento in un'**unità di base** e indica il **fattore di conversione** con la sua **fonte**. Indica inoltre la **tolleranza** applicata e gli **ID dei documenti** usati come fonti.

L'assistente può segnalare questi tipi di scostamento:

| Scostamento | Significato |
| --- | --- |
| Unità | I documenti usano unità diverse, per esempio casse contro pezzi. |
| Formato della confezione | La stessa unità contiene una quantità diversa, per esempio una cassa da 40 lb nell'ordine e una cassa da 50 lb nella consegna. |
| Quantità | La quantità differisce dopo la conversione, oltre la tolleranza. |
| Prezzo per unità | Il prezzo per unità di base differisce oltre la tolleranza. Un prezzo per cassa diverso con lo stesso prezzo per unità di base **non** è uno scostamento di prezzo. |
| Importo | Il totale differisce anche se quantità e prezzo per unità coincidono. |
| Conflitto di fattore | Il fattore memorizzato per l'articolo contraddice la tabella standard, per esempio un gallone britannico rispetto al gallone statunitense. Nulla viene confrontato con questo fattore e l'assistente lo dichiara. |

Dove DocBits li possiede, la risposta contiene anche:

* il **motivo della corrispondenza** registrato da DocBits per la riga nel confronto con l'ordine di acquisto, oppure «not logged» se non c'è,
* la **cronologia delle consegne** del fornitore per l'articolo, così che un cambio del formato della confezione diventi visibile.

## Come fare la domanda

1. Apri **Company Brain** → **Chat**.
2. Scegli l'agente **Smart Reasoning** sotto il campo di input. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
3. Fai una domanda su una fattura e indica il **numero di fattura**, il **nome del file** o l'**ID del documento**.

Esempi di domande:

* «Perché le quantità della fattura FB-INV-1001B non coincidono?»
* «Perché la fattura FB-INV-1002 non corrisponde all'entrata merci?»
* «La fattura FB-INV-1007B non ha superato il controllo. Il fornitore ha cambiato la dimensione del cartone rispetto alle consegne precedenti?»
* «Perché il prezzo della fattura FB-INV-1008 è stato segnalato?»

L'assistente ha bisogno di **una sola fattura**. Se più fatture corrispondono alle tue indicazioni, le elenca e ti chiede quale intendi. Una domanda su molte fatture insieme non trova risposta con questa funzione. Vedi [Limiti](#limiti).

## Come leggere la risposta

Una risposta ha ogni volta gli stessi elementi. La formulazione varia da caso a caso.

* **Documenti per riga.** Quantità, unità, prezzo per unità e totale di ogni documento, con l'ID del documento.
* **Unità di base e fattore.** Ogni quantità viene mostrata convertita nell'unità di base. L'assistente indica il fattore e la sua fonte (vedi [Da dove proviene il fattore](#da-dove-proviene-il-fattore)).
* **Tipo di scostamento.** Uno o più dei tipi della tabella sopra, oppure nessuno scostamento.
* **Tolleranza.** Il valore, se è una percentuale o un valore assoluto, e da dove proviene.
* **Esito.** Per ogni riga: nessuno scostamento, entro la tolleranza (differiscono solo le unità, oppure il resto è un arrotondamento), scostamento oppure non verificabile.
* **Fonti.** Gli ID dei documenti usati dall'assistente.

### Da dove proviene il fattore

| Fonte | Significato |
| --- | --- |
| Anagrafica articoli | L'unità di base e il fattore memorizzati per l'articolo nella riga dell'ordine di acquisto. |
| Polizza di carico | Ricavato dalla polizza di carico, per esempio la quantità netta per pezzo. L'assistente lo contrassegna come **derived**. |
| Entrata merci | Ricavato dall'entrata merci. L'assistente lo contrassegna come **derived**. |
| Conversione standard | Una tabella fissa per peso (lb, kg, oz, g) e volume (gal, l, ml). |

L'ordine in cui l'assistente si fida delle fonti:

* Per la **riga dell'ordine di acquisto**: anagrafica articoli, poi tabella standard, poi consegna.
* Per **fattura, entrata merci e polizza di carico**: polizza di carico, poi anagrafica articoli, poi tabella standard.

Un fattore ricavato **solo dall'entrata merci** non può confermare la stessa entrata merci. L'assistente dice allora **«not verifiable»** per questo confronto e non lo definisce corretto. Se non è noto alcun fattore, vedi **«factor not determinable»**. L'assistente non ipotizza mai un fattore.

### Tolleranza

L'assistente legge le tolleranze da DocBits, nello stesso modo del confronto con l'ordine di acquisto:

* **Quantità e prezzo unitario:** la tolleranza dell'articolo, altrimenti l'impostazione del tipo di documento **INVOICE**. L'impostazione del tipo di documento conta solo se la tolleranza vi è attivata.
* **Totale:** la tolleranza sul totale del tipo di documento INVOICE, altrimenti le impostazioni di arrotondamento dell'organizzazione.

Se la tua organizzazione non ha configurato nessuna di queste, l'assistente usa uno **standard** dello 0,1 percento per quantità e prezzo unitario e di 2,00 per il totale, e lo contrassegna come **«Standard»** nella risposta. La risposta indica il valore, la sua unità e la sua fonte.

## Esempi

I valori provengono da documenti demo inventati. Tutti gli importi sono in USD.

### Esempio 1: formato della confezione, cassa da 40 lb contro cassa da 50 lb

Fattura FB-INV-1001B: 80 casse (CS) a 97,50. Ordine di acquisto FB-PO-1001B: 100 CS a 78,00. L'anagrafica articoli indica 1 CS = 40 lb. Il fornitore ha spedito casse da 50 lb.

| Documento | Quantità | Prezzo per unità | Totale | Fattore | Quantità di base |
| --- | ---: | ---: | ---: | --- | ---: |
| Fattura FB-INV-1001B | 80 CS | 97,50 | 7.800,00 | 50 lb per CS, polizza di carico (derived) | 4.000 lb |
| Ordine di acquisto FB-PO-1001B | 100 CS | 78,00 | 7.800,00 | 40 lb per CS, anagrafica articoli | 4.000 lb |
| Entrata merci FB-GR-1001B | 4.000 lb | | | unità di base | 4.000 lb |
| Polizza di carico FB-BOL-1001B | 80 casse, netto 4.000 lb | | | | 4.000 lb |

* Tipi di scostamento: **Unità** e **Formato della confezione** («40 lb nell'anagrafica articoli, 50 lb secondo la polizza di carico»).
* Il prezzo per lb è 1,95 sulla fattura e sull'ordine. **Non è uno scostamento di prezzo.**
* L'assistente mostra anche che cosa darebbe il fattore dell'anagrafica articoli: 80 x 40 lb = 3.200 lb.
* Esito: **scostamento** (formato della confezione).

### Esempio 2: casse contro pezzi, fattore solo dall'entrata merci

Fattura FB-INV-1002: 50 CS a 42,00, totale 2.100,00. L'entrata merci FB-GR-1002 registra 300 pezzi (EA). La polizza di carico indica 50 casse. Nell'anagrafica articoli non è memorizzato alcun fattore.

* L'assistente ricava 1 CS = 6 EA dalla consegna e lo contrassegna come **derived**: 50 CS = 300 EA, 42,00 per CS = 7,00 per EA.
* Tipo di scostamento: **Unità**.
* Poiché il fattore proviene solo dall'entrata merci, non può confermare l'entrata merci. L'esito è **not verifiable**.
* Un amministratore può mantenere unità di base e fattore nell'anagrafica articoli, così che il fattore non debba essere ricavato dalla consegna. Vedi [Configurare la riconciliazione delle unità di misura](uom-reconcile-setup.md).

### Esempio 3: chilogrammi contro libbre, arrotondamento

Fattura FB-INV-1003: 1.200 kg a 5,80, totale 6.960,00. Ordine di acquisto FB-PO-1003: 2.646 lb a 2,63, totale 6.958,98. Entrata merci FB-GR-1003: 2.645 lb.

* Fonte del fattore: **conversione standard** (non derived). 1.200 kg = 2.645,55 lb.
* Prezzo per lb: 2,63 sulla fattura (5,80 per kg) e 2,63 sull'ordine.
* Il totale differisce di 1,02. Con la tolleranza standard di 2,00 rientra nella tolleranza.
* Tipo di scostamento: **Unità**. Esito: **entro la tolleranza**. Anche tutti i confronti di quantità rientrano nella tolleranza.

### Esempio 4: il fornitore ha cambiato il formato della confezione

Fattura FB-INV-1007B: 120 cartoni (CTN) a 60,00. Ordine di acquisto: 100 CTN a 72,00, anagrafica articoli 1 CTN = 30 lb. Entrata merci FB-GR-1007B: 3.000 lb. Una consegna precedente dello stesso fornitore, FB-GR-1007A, aveva cartoni da 30 lb.

* Il prezzo per lb è 2,40 sulla fattura e sull'ordine.
* Tipi di scostamento: **Unità** e **Formato della confezione**.
* Dalla cronologia delle consegne l'assistente aggiunge: «consegna precedente FB-GR-1007A: 1 CTN = 30 lb, ora 25 lb».
* Esito: **scostamento** (formato della confezione). Il peso e il prezzo per lb sono gli stessi; è cambiata solo la dimensione del cartone.

## Cosa significano «not logged» e «not verifiable»

* **not logged:** DocBits non ha alcuna voce per il motivo della corrispondenza con l'ordine di acquisto per questa riga. L'assistente non ipotizza un motivo.
* **not verifiable:** un documento non ha potuto essere convertito o confrontato, per esempio perché il fattore proviene solo dalla stessa entrata merci, la valuta differisce o manca un fattore. **Non** significa che la riga sia a posto.

## Perché compare «no invoice found»

Vedi solo le fatture della **tua vista**. Se il tuo utente lavora in una sotto-organizzazione, le fatture di altre sotto-organizzazioni **non vengono trovate**. L'assistente risponde allora di non aver trovato alcuna fattura e non dice se la fattura esista altrove. Se ti aspetti che la fattura esista, controlla il numero di fattura e chiedi al tuo amministratore in quale organizzazione stai lavorando.

## Limiti

* **Lettura, non modifica.** L'assistente spiega. Non modifica fattori di conversione, unità o documenti. Un suggerimento di correzione non fa parte di questa funzione.
* **Una fattura per domanda.** La funzione opera sulle fatture. Per altri tipi di documento non trova un punto di partenza.
* **Al massimo 50 righe di fattura e 5 ordini di acquisto per domanda.** Se una fattura ne ha di più, la risposta lo indica («lacune») e confronta solo le prime.
* **Consegne parziali, fatture parziali e note di credito non vengono valutate come scostamento.** Una quantità inferiore all'ordine o alla consegna non viene segnalata come scostamento. Le righe con quantità o importo negativi (nota di credito, storno) non vengono confrontate.
* **Valuta.** La valuta della fattura viene confrontata con quella dell'ordine di acquisto. Se differisce o è sconosciuta, prezzo e totale **non sono confrontabili**.
* **Nessuna interpretazione a caso dei numeri.** Un numero che può essere letto in due modi, come «12,500», non viene confrontato.
* **I dati devono esistere in DocBits.** Ordine di acquisto, entrata merci e polizza di carico devono essere disponibili in DocBits, per esempio tramite la sincronizzazione ERP. Se manca un documento, la risposta lo mostra come lacuna.

## Messaggi che puoi vedere

| Messaggio | Cosa significa | Cosa fare |
| --- | --- | --- |
| no invoice found | Nella tua vista non esiste alcuna fattura con questo numero, nome di file o ID, oppure appartiene a un'altra sotto-organizzazione. | Controlla il numero o l'ID. Chiedi al tuo amministratore in quale organizzazione stai lavorando. |
| several invoices match | Più di una fattura corrisponde alle tue indicazioni. | Indica quale intendi, per esempio con l'ID del documento. |
| factor not determinable | Non è noto alcun fattore di conversione per un'unità. | Chiedi al tuo amministratore di mantenere unità di base e fattore nell'anagrafica articoli. |
| not verifiable | Il confronto non può essere eseguito in modo affidabile. | Leggi il motivo nella risposta, per esempio «factor derived from the same goods receipt». |
| not logged | DocBits non ha un motivo di corrispondenza registrato per questa riga. | Nulla da fare. |
| Standard (tolleranza) | Non è stata trovata alcuna tolleranza della tua organizzazione; si applicano i valori standard. | Chiedi al tuo amministratore se debba essere configurata una tolleranza. |

Vedi anche: [Attività e dove trovarle](tasks-and-where-to-find-them.md), [Scegliere l'agente giusto](choose-the-right-agent.md), [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).

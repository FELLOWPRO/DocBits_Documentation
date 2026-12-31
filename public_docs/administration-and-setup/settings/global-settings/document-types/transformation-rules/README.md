# Regole di Trasformazione

## Dal valore estratto alla verifica a valle

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Immagine · inglese</em> — Un valore estratto diventa un valore elaborato in modo specifico. Il diagramma è schematico; il comportamento effettivo dipende dalle impostazioni attive della propria organizzazione.</p></figcaption></figure>

Una trasformazione modifica dati esistenti; non esegue di nuovo l'OCR. Legge un input, verifica la sua condizione, esegue i passi configurati e riscrive il risultato. Se la condizione non è soddisfatta, la regola viene saltata.

**Esempio:** Una cella di tabella di dati contiene `STK`. Una mappatura dei valori valida per il fornitore scrive `PCE`. Il successivo PO matching usa quindi il codice unità normalizzato. Verificare anche un valore già normalizzato e un valore a cui la regola non deve applicarsi.

1. **Attivazione:** Le regole vengono eseguite dopo l'estrazione e di nuovo ogni volta che il documento viene salvato con dati di estrazione modificati. L'opzione **Also run after master data lookup** aggiunge un'ulteriore passata dopo il lookup dei dati anagrafici e prima dell'abbinamento PO.
2. **Ordine:** All'interno di una esecuzione, gli ambiti vengono elaborati in questo ordine: regole **Header field** e **Field group** insieme (per priorità) → **Routing** → **Table rows** → **Table column**. All'interno di un ambito, priorità e chiave della regola determinano l'ordine. Vengono eseguite tutte le regole che corrispondono, una dopo l'altra; non esiste «vince la prima corrispondenza» (vedi [Quando più regole scrivono la stessa destinazione](#quando-piu-regole-scrivono-la-stessa-destinazione)).
3. **Effetto:** Una regola di tabella di dati può modificare o rimuovere righe di articolo. Questo può cambiare il numero di righe e i prerequisiti per l'abbinamento degli ordini di acquisto. Sostituire righe già abbinate può rimuovere un'assegnazione esistente.
4. **Controllo:** Confrontare input, anteprima e risultato salvato. Quando la registrazione dell'esecuzione è attiva, la traccia della condizione mostra perché una regola è stata applicata o saltata.

**Verificare le ripetizioni:** Una regola non dovrebbe modificare il proprio valore già preparato a ogni salvataggio. Usare passi idempotenti adeguati, una sorgente invariata o l'esecuzione una tantum prevista. I dettagli e gli esempi seguono qui sotto; [le regole di PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) spiegano la mappatura a valle.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/it.mp4" %}

## Esempio pratico

[Correggere un errore OCR in un numero d'ordine](correct-po-number-ocr-error.md): modificare il prefisso `060` interessato in `06O`, conservare i caratteri rimanenti e verificare i valori non interessati.

## Panoramica

**Ambito:** Una regola si applica a uno dei seguenti elementi:

* un **campo di intestazione** (numero di fattura, valuta, ID fiscale del fornitore …),
* una **colonna** in ogni riga di una tabella di dati (unità, numero articolo, base del prezzo …),
* le **righe** di una tabella di dati (svuotarle, aggiungere una riga),
* un **gruppo di campi**: un campo all'interno di un gruppo ripetibile del layout, elaborato una volta per ogni copia del gruppo,
* un **attributo del documento** — oggi la sotto-organizzazione a cui appartiene (**Routing**).

Ogni regola **legge** un valore, lo invia attraverso una breve **pipeline** di passi e **riscrive** il risultato. Le regole vengono eseguite prima dell'abbinamento degli ordini di acquisto; vedi [Quando vengono eseguite le regole](#quando-vengono-eseguite-le-regole) per le passate esatte. Se una regola deve essere eseguita in un ordine fisso rispetto a validazione o script, controlla prima il log di esecuzione.

Le regole di trasformazione sostituiscono la maggior parte dei piccoli script che le organizzazioni scrivevano per "ritagliare sempre questo campo", "mappare i codici unità di questo fornitore", "aggiungere il prefisso che il nostro ERP si aspetta" o "ridurre le righe di questo fornitore a un'unica riga totale" — con un modulo, un'anteprima live e nessun codice.

### Problemi che risolvono

| Requisito                                                                                  | Regola                                                                                               |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Un fornitore stampa il numero di fattura senza il prefisso `INV-` che il nostro ERP si aspetta               | Header field _Invoice Number_, solo per quel fornitore: Trim → UPPERCASE → Affix: add prefix `INV-` |
| I fornitori inviano codici unità tedeschi (`STK`, `Std`), l'ERP si aspetta codici UN/ECE (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR`                               |
| I numeri articolo arrivano con un prefisso come `Art.-Nr. 4711`                                      | Table column _ITEM\_NUMBER_: Affix: strip prefix `Art.-Nr.`                                        |
| Gli ID fiscali contengono spazi e punti                                                              | Header field _Supplier Tax ID_: Sanitise, keep alphanumeric                                        |
| Un fornitore viene abbinato sul totale, non sulle righe                                             | Table rows: Clear all rows → Add a row with l'importo netto                                         |
| Tutti i documenti di determinati fornitori appartengono a una sotto-organizzazione                              | Routing: imposta la sotto-organizzazione quando _Supplier ID is one of …_                                   |
| Le date devono essere scritte in un formato fisso in un campo di testo libero                               | Header field: Reformat date `%d.%m.%Y`                                                             |
| Il numero d'ordine si trova nel campo sbagliato (per esempio in _Invoice Number_)                      | Header field _Purchase Order_: leggi da _Invoice Number_, solo quando _Purchase Order is empty_     |
| Il numero d'ordine ha zeri iniziali o un prefisso che l'ordine di acquisto non ha        | Header field _Purchase Order_: Trim `0` a sinistra, oppure Affix: strip prefix                        |
| I numeri articolo differiscono dalle righe dell'ordine di acquisto per maiuscole, spazi o prefissi                | Table column _ITEM\_NUMBER_: Affix: strip prefix → Sanitise → UPPERCASE                            |

## Attivare le regole di trasformazione

Le regole di trasformazione vengono attivate **per tipo di documento** da un **amministratore dell'organizzazione**. L'interruttore è **disattivato per impostazione predefinita**: finché è disattivato per un tipo di documento, nessuna delle sue regole viene eseguita, anche se esistono regole.

1. Andare in **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Fare clic sull'icona **settings** (ingranaggio) sulla scheda del tipo di documento.
3. Aprire **Transformation Rules** e attivare l'interruttore (è disattivato finché non lo si attiva). Fare clic su **Manage transformation rules** per aprire l'elenco.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-it.png" alt="Gli interruttori delle regole nelle impostazioni aggiuntive di un tipo di documento, comprese le Regole di trasformazione"><figcaption><p>L'interruttore Regole di trasformazione nelle impostazioni aggiuntive del tipo di documento</p></figcaption></figure>

La scheda del tipo di documento mostra ora un collegamento **Transformation Rules** e un collegamento **Registri** per i log di esecuzione.

## L'elenco delle regole

L'elenco mostra tutte le regole del tipo di documento, ordinate per **priorità** e poi per nome. Questo **non** è l'ordine in cui le regole vengono eseguite: quando un documento viene elaborato, prima viene l'ambito (vedi [Quando vengono eseguite le regole](#quando-vengono-eseguite-le-regole)); la priorità decide solo l'ordine all'interno di un ambito.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-it.png" alt="L'elenco delle regole di trasformazione con numeri di posizione, filtri per ambito, pulsanti Esportazione e Importazione e il menu di riga aperto di una regola"><figcaption><p>L'elenco: filtri per ambito e stato, Esportazione e Importazione nella barra e il menu di riga con Modifica, Duplicato, Esportazione e Cancellare</p></figcaption></figure>

### Cosa mostra la scheda di una regola

* **Numero di rango e maniglia di trascinamento** a sinistra (vedi [Modificare l'ordine](#modificare-lordine)).
* Il **nome** della regola e il riepilogo di una frase di ciò che fa.
* **Chip**: l'ambito (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), il numero di passi, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), l'origine della regola (vedi sotto), **created via assistant/MCP** (la regola è stata creata dall'assistente delle impostazioni o tramite l'interfaccia MCP, non nel builder) e **Log execution** quando la registrazione è attiva.
* Chi ha modificato la regola e quando.
* Un interruttore **Active**. Disattivare una regola la conserva ma ne impedisce l'esecuzione. Attivare o disattivare una regola **System default** crea una tua copia di essa.
* Un menu **⋮** con **Customize** (regole System default), **Duplicate**, **Reset to default** (regole di sistema personalizzate) e **Delete**.

Sopra l'elenco puoi cercare, filtrare per ambito (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) e per **Active / Inactive**, e usare **Export**, **Import** e **New rule**.

Le regole provengono da tre origini, come per le Validation Rules, mostrate in tre colori con una legenda: regole **System default** fornite con DocBits (usa **Customize** per ottenere una copia modificabile), regole di sistema **Customized** (**Reset to default** ripristina l'originale) e regole **Custom** create dall'utente.

### Modificare l'ordine

Trascina la scheda di una regola, tenendola per la maniglia, in una nuova posizione. DocBits salva il nuovo ordine come **priorità** delle regole (0, 1, 2 …); le regole con un numero più basso vengono eseguite prima all'interno del loro ambito. Vengono salvate solo le regole la cui posizione è cambiata. Il trascinamento è disponibile solo finché non è attiva alcuna ricerca o filtro. Se sposti una regola **System default**, DocBits crea prima una tua copia di essa.

Usa l'ordine con criterio quando due regole scrivono la stessa destinazione (vedi sotto).

### Esportare e importare le regole

**Export** apre un selettore in cui scegli le regole da esportare; DocBits le scarica come un unico file JSON (`transformation_rules_<document type>_<date>.json`). **Import** accetta un file di questo tipo tramite trascinamento o selezione del file. Se esiste già una regola con la stessa chiave, scegli come gestire il conflitto:

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-it.png" alt="Il selettore di esportazione dell'elenco delle regole di trasformazione per scegliere le regole da esportare"><figcaption><p>Il selettore di esportazione: scegli le regole da inserire nel file</p></figcaption></figure>

* **Skip**: mantieni la regola esistente e ignora quella importata.
* **Rename**: importa la regola con una nuova chiave accanto a quella esistente.

Al termine dell'importazione, un elenco dei risultati mostra per ogni regola se è stata **created**, **revived**, **renamed**, **skipped** o **failed**. Usa export e import per spostare le regole tra tipi di documento o ambienti. Controlla le regole importate nell'anteprima live prima di affidarti a esse.

## Creare una regola

Fare clic su **New rule**. Il builder presenta tre passi a sinistra e una **Live preview** a destra. In alto riassume la regola in una frase mentre la si costruisce.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-it.png" alt="Le schede degli ambiti del builder: Campo di intestazione, Righe della tabella, Colonna della tabella, Gruppo di campo e Instradamento"><figcaption><p>I cinque ambiti tra cui scegliere nel passo 1</p></figcaption></figure>

### Passo 1 — Cosa e dove

**Cosa modifica questa regola?** — l'ambito:

| Ambito            | Modifiche                                                   | Destinazione                                              | Esecuzione              |
| ---------------- | --------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | un valore per documento                                    | un campo di intestazione, ad es. _Invoice Number_               | una volta per documento |
| **Table rows**   | intere righe di articolo — svuotarle o aggiungere righe             | una tabella di dati, ad es. `INVOICE_TABLE`                       | una volta per documento |
| **Table column** | un valore in ogni riga di articolo                            | una tabella di dati e una colonna, ad es. `INVOICE_TABLE` / `UNIT` | una volta per riga      |
| **Field group**  | un campo all'interno di un gruppo ripetibile del layout (sottogruppo) | un gruppo di campi e il campo al suo interno; la sorgente può essere un altro campo dello stesso gruppo | una volta per copia del gruppo |
| **Routing**      | un attributo del documento — oggi la sotto-organizzazione | _sotto-organizzazione_                                  | una volta per documento |

Con **Field group** scegli anche il gruppo in **Field group**; il selettore è vuoto quando nessun layout del tipo di documento ha un gruppo ripetibile. Poi inserire il **Rule Name** (il **Rule key** viene generato da esso), scegliere il **Target field** / **Table name** / **Target column** e, facoltativamente, una **Description**. **Log execution** scrive una voce di log per ogni applicazione — utile mentre si mette a punto una regola.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-it.png" alt="Passo 1 di una regola di trasformazione con l'ambito Gruppo di campo selezionato e il selettore del gruppo di campi"><figcaption><p>Passo 1 con l'ambito Gruppo di campo: il selettore del gruppo si affianca al campo di destinazione</p></figcaption></figure>

### Passo 2 — Quando viene eseguita

* **Always** — la regola viene eseguita su ogni documento del tipo.
* **Only when…** — la regola viene eseguita solo se una condizione è vera, per esempio _Supplier ID is HP0000278_. Per le regole **Table column** la condizione può usare le colonne della riga corrente ed è verificata riga per riga. Vedere [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) per tutti i campi, gli operatori e gli esempi. Una condizione può anche guardare il testo sul documento stesso (campi **Document text** come _Document Content_ e _First Page Content_, contrassegnati **Slower**) — vedere [Document text](../rule-conditions-applies-when.md#document-text-doc).

Due opzioni controllano con quale frequenza la regola si applica:

| Opzione                                            | Effetto                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normalmente le regole vengono eseguite di nuovo a ogni salvataggio. Con questa opzione attiva, la regola si applica **al massimo una volta** a un documento e poi è conclusa per quel documento. Una passata in cui le condizioni non corrispondono non conta, quindi la regola può applicarsi comunque a un salvataggio successivo. Necessaria per i passi che modificherebbero di nuovo il valore a ogni salvataggio (vedere [Idempotenza](#esecuzione-una-tantum-e-idempotenza)) e per le regole di tabella di dati che non devono ricostruire di nuovo le righe. |
| **Also run after master data lookup**             | Esegue la regola in una passata aggiuntiva dopo che i dati di lookup (per esempio i dati master del fornitore) sono stati compilati, e prima dell'abbinamento degli ordini di acquisto. Usarla quando la regola ha bisogno di un valore fornito da un lookup. La regola viene comunque eseguita anche negli stadi usuali. Una regola run-once con questa opzione viene trattenuta durante la passata successiva all'estrazione; se il lookup viene saltato, una passata successiva può comunque applicarla.      |

### Passo 3 — La pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Passi di elaborazione di una regola di trasformazione nell'editor in inglese.</p></figcaption></figure>

* **Read from** — **il campo (o la colonna) stesso**, oppure **un altro campo**. Leggere da un altro campo permette di riempire un campo a partire da uno diverso, per esempio copiare il numero d'ordine da un campo di testo libero.
* **Steps** — il valore attraversa i passi **dall'alto verso il basso**; l'output di un passo è l'input del successivo. Aggiungere passi con **+ Add a step**, riordinarli con le frecce, rimuoverli con **✕**. Ogni passo mostra il valore intermedio del campione alla sua destra.
* **Write to** — la destinazione del passo 1. DocBits scrive il valore memorizzato e aggiorna automaticamente il valore visualizzato.

### I passi

Negli esempi seguenti `·` indica uno spazio, in modo che gli spazi iniziali, finali e ripetuti restino visibili. In DocBits inserire uno spazio reale, non il simbolo `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-it.png" alt="Il menu dei passaggi del builder con tutti i passi raggruppati per scopo"><figcaption><p>Tutti i passi, raggruppati per scopo</p></figcaption></figure>

| Passo               | Impostazioni                                                                                  | Esempio input → output                                                                     |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | side (both, left, right); caratteri (vuoto = spazi bianchi)                                 | `··4711·` → `4711`; con caratteri `0` e side left: `004711` → `4711`                   |
| **Pad**            | length, fill character, side                                                              | lunghezza 10, `0`, left: `4711` → `0000004711`                                                |
| **Truncate**       | lunghezza massima                                                                            | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ`                                                          |
| **Affix**          | add prefix, add suffix, strip prefix, strip suffix; text                                  | aggiungi prefisso `INV-`: `4711` → `INV-4711`; rimuovi prefisso `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise**       | mantieni solo (alphanumeric, letters, digits, alphanumeric + space) oppure rimuovi i caratteri indicati | mantieni alfanumerico: `DE 123.456.789` → `DE123456789`                                        |
| **Take a slice**   | inizio, lunghezza o fine                                                                      | inizio 0, lunghezza 4: `2026-09-29` → `2026`                                                   |
| **Extract**        | pattern, gruppo di cattura                                                                    | pattern `PO[- ]?(\d+)`, gruppo 1: `Order PO-45001234` → `45001234`                          |
| **Find & replace** | pattern, sostituisci con, numero (0 = tutti)                                                    | pattern `\s+`, sostituisci con uno spazio: `ACME····GmbH` → `ACME·GmbH`                        |
| **Map values**     | mappature (da → a), valore se nessuna corrispondenza (vuoto = mantieni input), ignora maiuscole               | `STK → PCE`: `stk` → `PCE`                                                                 |
| **Reformat date**  | pattern di output (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`)                           | `%d.%m.%Y`: `2026-09-29` → `29.09.2026`                                                    |
| **Format number**  | locale (de\_DE, en\_US, en\_GB, fr\_FR), decimali min. e max.                           | de\_DE, 2 decimali: `1234.5` → `1234,50`                                                   |
| **Fix value**      | il valore                                                                                 | scrive sempre il valore, qualunque cosa contenga il campo                                      |
| **Clear**          | –                                                                                         | svuota il campo                                                                          |

**Capitalise first** trasforma `hELLO wORLD` in `Hello world`; **Title Case** lo trasforma in `Hello World`. Entrambe le modalità convertono in minuscolo le lettere rimanenti.

Le regole **Table rows** usano due passi diversi, che operano sulle righe invece che sui valori:

| Passo               | Effetto                                                                                                                                                                                          |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clear all rows** | elimina ogni riga estratta. Le righe aggiunte da un passo successivo sopravvivono.                                                                                                                                |
| **Add a row**      | aggiunge una riga **dopo l'ultima riga** o **prima della prima riga**. Per ogni colonna scegliere **Value** (un valore fisso) oppure **Field** (il valore di un campo di intestazione). Le colonne omesse restano vuote. |

{% hint style="info" %}
**Reformat date** si aspetta la data come DocBits la memorizza internamente (`YYYY-MM-DD`). Applicarla al campo stesso, non a un testo che contiene già una data formattata.
{% endhint %}

### Live preview

L'anteprima live esegue la regola su un campione mentre la si costruisce:

* **Sample input** — digitare un valore come arriverebbe dal documento. Per le regole di tabella di dati, inserire il numero di righe estratte (**Sample table**) e i valori per i campi che le nuove righe leggono (**Row source values**).
* **Condition values** — per le regole con una condizione, digitare i valori dei campi della condizione. L'anteprima mostra **Conditions match — rule runs** oppure **Conditions do not match — rule is skipped**.
* Sotto si vede il valore dopo **ogni passo** e il risultato finale che verrebbe scritto ("invoice\_id → INV-230620-03A", oppure "unchanged").

**Spazi nei valori di esempio:** `·` qui sotto rappresenta uno spazio ordinario. I marcatori rendono leggibile l'input; inserire spazi reali in **Sample input**.

| Passo                                 | Input di esempio (spazi mostrati come `·`) | Risultato      |
| ------------------------------------ | ---------------------------------- | ----------- |
| Trim, entrambi i lati                     | `··4711·`                          | `4711`      |
| Find & replace: `\s+` con uno spazio | `ACME····GmbH`                     | `ACME·GmbH` |

Trim rimuove gli spazi bianchi alle estremità; non comprime gli spazi tra le parole. Per Find & replace, inserire uno spazio reale in **Replace with**.

Niente viene salvato mentre si usa l'anteprima. Fare clic su **Save** per memorizzare la regola.

## Esempi

### Ripulire il numero di fattura di un fornitore

Campo di intestazione **Invoice Number** · solo quando _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix add prefix `INV-`. Campione `··230620-03a·` → `INV-230620-03A` (`·` = uno spazio). Vedere lo screenshot della pipeline qui sopra.

### Mappare i codici unità

Colonna di tabella di dati **INVOICE\_TABLE / UNIT** · sempre · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** attivo, valore in assenza di corrispondenza vuoto (mantieni input).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Mappatura dei valori per una colonna di tabella di dati nell'editor di trasformazione.</p></figcaption></figure>

### Un'unica riga totale per un fornitore abbinato sul totale

Righe di tabella di dati **INVOICE\_TABLE** · solo quando _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = valore `001`, `QUANTITY` = valore `1`, `NET_AMOUNT` = campo _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Passo di trasformazione non salvato per aggiungere una riga di tabella di dati.</p></figcaption></figure>

L'ordine è importante: **Clear all rows** deve venire **prima** di **Add a row**. Il builder avvisa in caso contrario ("Clear all rows runs after Add a row …") e avvisa anche se un passo **Add a row** non è preceduto da **Clear all rows**, perché la regola aggiungerebbe allora un'altra copia della riga a ogni salvataggio. Abbinare questa regola a una regola di PO matching con abbinamento sul totale attiva per documenti con una sola riga.

### Compilare l'ordine di acquisto dal campo del numero di fattura

Campo di intestazione **Purchase Order** · solo quando _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>La regola e la sua anteprima live: <code>po-4711</code> diventa <code>PO-4711</code> in <code>purchase_order</code>. Regola di esempio con un valore di prova.</p></figcaption></figure>

Alcuni fornitori stampano il numero d'ordine dove l'estrazione si aspetta il numero di fattura. Allora **Invoice Number** contiene il numero d'ordine e **Purchase Order** è vuoto, e il matcher degli ordini di acquisto non trova nulla da abbinare. Questa regola copia il valore prima che inizi l'abbinamento. Un documento con esattamente questo problema può passare da _not matched_ a _fully matched_ una volta salvato con la regola. La regola viene eseguita solo mentre **Purchase Order** è vuoto, quindi non sovrascrive mai un numero estratto correttamente.

### Rendere comparabili i numeri articolo per il PO matching

Colonna di tabella di dati **INVOICE\_TABLE / ITEM\_NUMBER** · sempre · Affix: strip prefix `Art.-Nr.` → Sanitise: keep alphanumeric → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>L'anteprima live mostra ogni passo: <code>Art.-Nr. ab-12/3</code> diventa <code>AB123</code></p></figcaption></figure>

Se la fattura riporta `Art.-Nr. ab-12/3` e l'ordine di acquisto ha `AB123`, le righe non corrispondono. La regola porta il valore della fattura nella forma dell'ordine di acquisto. Verificare la forma usata dai propri ordini di acquisto e adattare i passi.

### Altri esempi

| Obiettivo                                             | Ambito                                            | Condizione                                 | Passi                                                   |
| ------------------------------------------------ | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------- |
| Rimuovere spazi e punti dall'ID fiscale           | Header _Supplier Tax ID_                         | sempre                                    | Sanitise: keep alphanumeric                             |
| Rimuovere il prefisso articolo                         | Column _ITEM\_NUMBER_                            | sempre                                    | Affix: strip prefix `Art.-Nr.`                          |
| Numeri fornitore di 10 cifre                        | Header _Supplier ID_                             | sempre                                    | Trim → Pad length 10 con `0`, left                     |
| Estrarre il numero d'ordine da un testo di riferimento       | Header _Purchase Order_, leggi da un altro campo | solo quando _Purchase Order is empty_       | Extract `PO[- ]?(\d+)`, gruppo 1                         |
| Usare sempre una valuta per un fornitore           | Header _Currency_                                | solo quando _Supplier ID is 10040_          | Fix value `CHF`                                         |
| Rimuovere un valore estratto in modo errato                 | Header _Discount Term_                           | solo quando _Supplier ID is 20723_          | Clear                                                   |
| Base del prezzo per unità                             | Column _UNIT\_PRICE\_PER_                        | solo quando _row.UNIT\_PRICE\_PER is empty_ | Fix value `1`                                           |
| Instradare i fornitori verso una sotto-organizzazione            | Routing                                          | _Supplier ID is one of_ `10040, 10041`    | assegna una sotto-organizzazione fissa                         |
| Rimuovere gli zeri iniziali dal numero d'ordine          | Header _Purchase Order_                          | sempre                                    | Trim characters `0`, side left                          |
| Mantenere solo le cifre del numero d'ordine              | Header _Purchase Order_                          | sempre                                    | Sanitise: keep digits only (`PO-45001234` → `45001234`) |
| Ridurre un riferimento d'ordine troppo lungo                    | Header _Purchase Order_                          | solo quando _Supplier ID is 20723_          | Truncate a 10 caratteri                               |
| Aggiungere al numero d'ordine il prefisso che l'ERP si aspetta | Header _Purchase Order_                          | solo quando _Supplier ID is 10040_          | Affix: add prefix `4500`                                |
| Scrivere gli importi come li legge l'ERP        | Header _Total Amount_                            | sempre                                    | Format number, locale `de_DE`, 2 decimali               |
| Rimuovere spazi nei numeri articolo                | Column _ITEM\_NUMBER_                            | sempre                                    | Sanitise: strip the characters (spazio)                  |
| Usare maiuscole per i numeri articolo                  | Column _ITEM\_NUMBER_                            | sempre                                    | Change case UPPERCASE                                   |
| Inviare gli ordini di acquisto di uno stabilimento a una sotto-organizzazione      | Routing                                          | _Purchase Order starts with_ `4500`       | assegna una sotto-organizzazione fissa                         |

## Regole di routing (sotto-organizzazione)

Una regola **Routing** non modifica un campo. Appone un attributo al documento quando le sue condizioni sono soddisfatte — oggi la **sotto-organizzazione**. Scegliere **Assign a fixed sub-organisation** e selezionarla dall'elenco, oppure **Map from a field** per mappare i valori di un campo estratto su sotto-organizzazioni. Il documento appartiene quindi a quella sotto-organizzazione, con i suoi utenti, permessi e impostazioni. Un valore che non è una sotto-organizzazione valida non viene mai scritto.

## Quando vengono eseguite le regole

* **Durante l'elaborazione**, dopo l'estrazione, con una passata aggiuntiva dopo il lookup dei dati anagrafici per le regole con **Also run after master data lookup** attivo. Una regola run-once con questa opzione viene trattenuta durante la passata successiva all'estrazione; se il lookup viene saltato, una passata successiva può comunque applicarla. L'ordine relativo degli script dipende dal loro trigger.
* A **ogni salvataggio** del documento in cui i dati estratti sono cambiati. Le regole senza **Run only once per document** vengono applicate di nuovo ogni volta.
* All'interno di una passata, le regole vengono eseguite in questo ordine: regole **Header** e **Field group** insieme (per priorità) → **Routing** → **Table rows** → **Table column**. Una regola di colonna si applica quindi anche alle righe appena aggiunte da una regola di tabella di dati. All'interno di un ambito, le regole vengono eseguite per priorità, poi per chiave della regola. L'ordine dell'elenco nella pagina delle impostazioni (priorità tra tutti gli ambiti) non è quindi l'ordine di esecuzione tra gli ambiti.

### Quando più regole scrivono la stessa destinazione

DocBits non si ferma alla prima regola che corrisponde. **Viene eseguita ogni regola la cui condizione corrisponde**, una dopo l'altra, e ciascuna scrive la propria destinazione. Se due regole scrivono lo stesso campo, quella eseguita per seconda sovrascrive il risultato della prima. Preferisci una regola per destinazione, oppure imposta la priorità (trascinamento) in modo che la regola che deve prevalere venga eseguita per ultima.

### Errori

* Se la condizione di una regola non può essere valutata, la regola conta come **non corrispondente** e viene saltata; l'errore viene scritto nei log.
* Se un'espressione regolare in un passo **Extract** o **Find & replace** richiede troppo tempo, DocBits la interrompe e lascia il valore **invariato**.

### Esecuzione una tantum e idempotenza

La maggior parte dei passi dà lo stesso risultato quando viene eseguita sul proprio output — ritagliare un valore già ritagliato, mappare di nuovo `PCE`, aggiungere un prefisso già presente. Queste regole possono essere eseguite in sicurezza a ogni salvataggio.

L'editor attuale tratta **Take a slice**, **Extract** e **Find & replace** come passi dipendenti dalla posizione e richiede **Read from another field**, così il loro input resta separato dalla destinazione. **Run only once per document** non rimuove questa restrizione. Dove l'esigenza è una sostituzione condizionale di prefisso, usare i [due passi Affix nell'esempio del prefisso PO](correct-po-number-ocr-error.md).

## Regole di trasformazione e PO matching

Le regole vengono eseguite **prima** del PO matching, quindi possono preparare esattamente ciò che il matcher legge:

| Il matcher legge                       | Una regola può                                                                            | Esempio                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Il numero d'ordine di acquisto nell'intestazione | copiarlo da un altro campo, estrarlo da un testo, rimuovere prefissi e zeri iniziali | [Compilare l'ordine di acquisto dal campo del numero di fattura](#compilare-lordine-di-acquisto-dal-campo-del-numero-di-fattura) |
| I numeri articolo delle righe           | rimuovere prefissi, rimuovere caratteri speciali, uniformare le maiuscole                             | [Rendere comparabili i numeri articolo](#rendere-comparabili-i-numeri-articolo-per-il-po-matching)                       |
| I codici unità                          | mappare i codici del fornitore sui propri                                                     | [Mappare i codici unità](#mappare-i-codici-unita)                                                                               |
| Il numero di righe                     | ridurre le righe a un'unica riga totale                                                | [Un'unica riga totale](#ununica-riga-totale-per-un-fornitore-abbinato-sul-totale)                                           |

Le regole di tabella di dati e le regole di colonna cambiano ciò che vede il matcher degli ordini di acquisto:

* Una regola di tabella di dati che **ricostruisce** le righe (per esempio Clear all rows e aggiunta di una riga totale) mantiene un abbinamento a un ordine di acquisto esistente finché produce **di nuovo le stesse righe** — i valori sono confrontati per significato, quindi `1.0` e `1.00` sono la stessa riga. Le righe mantengono la loro identità e l'abbinamento sopravvive a ogni salvataggio.
* Se una regola **sostituisce o rimuove righe già abbinate**, l'abbinamento non può essere mantenuto. Il documento registra quindi quale regola l'ha fatto decadere, la schermata Purchase Order Matching lo mostra come motivo ("_The PO match could not be saved: the transformation rule "…" rebuilt the table_") e gli amministratori ricevono un collegamento alla regola. La **cronologia di abbinamento** del documento mostra un passo _Transformation rules_ prima del primo stadio di abbinamento, con le regole eseguite.
* Il numero di righe dopo le regole è quello che contano le [condizioni di attivazione](../more-settings/purchase-order/purchase-order-matching-rules.md#condizioni-di-attivazione) delle regole di abbinamento. Una regola che riduce una fattura a **una** riga ha senso solo insieme a una regola con abbinamento sul totale attiva per documenti con una sola riga (`[[count(table_lines)]] >= 1`).

## Log

Con **Log execution** attivo, ogni applicazione della regola viene scritta in **Document Types → (tipo di documento) → Registri**, con l'esito (applicata, nessuna modifica, saltata), il documento e — per le regole saltate — la traccia della condizione che ne spiega il motivo. Vedere [Log di esecuzione delle regole](../rule-execution-logs.md) e [Leggere la traccia della condizione](../rule-conditions-applies-when.md#leggere-la-traccia-della-condizione-nei-log).

## Buone pratiche

* **Un solo scopo per regola.** "Clean up invoice number" e "Map unit codes" sono due regole, non una.
* **Costruire con l'anteprima live**, usando valori reali copiati dai documenti, compresi quelli anomali (spazi, minuscole, prefissi).
* **Limitare le regole specifiche per fornitore con una condizione** invece di lasciarle agire su tutto.
* **Preferire passi idempotenti.** Usare l'esecuzione una tantum solo dove serve.
* **Controllare il PO matching** dopo aver aggiunto regole di tabella di dati; verificare la cronologia di abbinamento di alcuni documenti.
* **Disattivare Log execution** quando la regola funziona.

## Risoluzione dei problemi

| Sintomo                                                                 | Cosa verificare                                                                                                                                                                                                                        |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| La regola non ha modificato nulla                                        | È attiva e la funzione è abilitata per il tipo di documento? La condizione è vera per questo documento (valore esatto, compresi spazi e maiuscole)? Una regola **run once** è già stata applicata al documento? Verificare la traccia del log. |
| Il valore cambia di nuovo a ogni salvataggio                                   | Verificare i passi e le loro condizioni. I passi dipendenti dalla posizione richiedono un campo sorgente separato nell'editor attuale; Run only once non rimuove questa restrizione.                                                                |
| Una tabella di dati guadagna una riga in più a ogni salvataggio                                 | Un passo **Add a row** senza **Clear all rows** prima. Aggiungere prima il passo di clear, oppure attivare run once.                                                                                                                         |
| L'abbinamento dell'ordine di acquisto si perde dopo il salvataggio                           | Una regola di tabella di dati ha sostituito le righe abbinate. Il motivo sul documento indica la regola; fare in modo che la regola riproduca le stesse righe, oppure impostarla su run once.                                                                                   |
| Una regola di abbinamento non viene mai eseguita dopo la trasformazione                     | La regola ha cambiato il numero di righe; adattare la condizione di attivazione della regola di abbinamento.                                                                                                                                          |
| La regola ha bisogno di un valore dai dati master del fornitore, ma è ancora vuoto | Attivare **Also run after master data lookup**. |
| Un campo ha un valore diverso da quello che la regola dovrebbe scrivere | Un'altra regola potrebbe scrivere la stessa destinazione più tardi. Controlla l'ordine nell'elenco (numero di rango) e l'ordine di esecuzione per ambito; vince la regola successiva. |
| Una data non viene riformattata                                               | Reformat date si aspetta `YYYY-MM-DD` come input.                                                                                                                                                                                         |

## Correlati

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — le condizioni in dettaglio
* [Custom Validation Rules](../custom-validation-rules.md) — verificare i valori trasformati
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — scegliere il layout usato da un documento
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Formazione pratica dettagliata

[Regole di trasformazione: esempi pratici](complete-practical-guide.md) raccoglie input e risultati testati per ogni passo, controesempi, i limiti dell'anteprima e nove brevi tutorial video.

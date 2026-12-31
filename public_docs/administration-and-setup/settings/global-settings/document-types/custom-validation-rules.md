# Regole di convalida personalizzate

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/it.mp4" %}

## Panoramica

Le regole di convalida personalizzate permettono a un amministratore di definire **controlli propri** sui dati che DocBits estrae da un documento — senza scrivere uno script e senza attendere una modifica del prodotto.

Una regola risponde a tre domande:

1. **Dove** viene mostrato il problema? Su un campo di testata o su una cella di una riga di tabella.
2. **Quando** si applica la regola? Sempre, oppure solo per i documenti (o le righe) che soddisfano una condizione — vedi [Condizioni delle regole (Applies when)](rule-conditions-applies-when.md).
3. **Cosa** deve essere vero? Un campo deve essere compilato, rispettare un formato, rientrare in un intervallo, corrispondere a un elenco, confrontarsi correttamente con un altro campo oppure tornare con il totale.

Quando il controllo fallisce, DocBits contrassegna il campo o la cella nella **schermata di convalida** e mostra il tuo messaggio — esattamente come per un controllo integrato. Con la gravità **Error** il documento non può essere convalidato finché il problema non viene risolto. Con **Warning** anche il documento viene trattenuto, ma l'utente può sbloccarlo confermando il messaggio sul campo, senza modificarne il valore — vedi [Confermare un avviso nella schermata di convalida](custom-validation-rules.md#confermare-un-avviso-nella-schermata-di-convalida).

Le regole sono definite per **tipo di documento** e vengono eseguite su ogni documento di quel tipo: durante l'elaborazione e a ogni salvataggio del documento.

Chiunque possa aprire le impostazioni può leggere le regole e testarle. Creare, modificare, attivare, importare ed eliminare le regole richiede un **amministratore dell'organizzazione**; gli altri utenti ricevono l'errore "organization administrator required".

### Problemi che risolvono

| Requisito aziendale | Senza regole personalizzate | Con una regola personalizzata |
| --- | --- | --- |
| Le fatture tedesche superiori a 250 EUR devono riportare la partita IVA del fornitore | uno script, oppure gli utenti devono ricordarselo | **Required** su Supplier Tax ID, _applica quando_ l'origine è DE e l'importo totale è maggiore di 250 |
| I numeri di fattura di un fornitore hanno sempre un aspetto come `INV-123456` | i refusi arrivano all'ERP | **Pattern** `^INV-\d{6}$` su Invoice Number per quel fornitore |
| Ogni riga articolo deve avere una quantità maggiore di zero | le righe con quantità 0 vengono esportate | **Range** (minimo 0.01) sulla colonna Quantity |
| La data di scadenza non deve precedere la data della fattura | pagamenti errati | **Compare fields**: Due Date uguale o successiva a Invoice Date |
| Le righe devono tornare con l'importo netto | solo il controllo integrato fisso | **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount` con una tolleranza a tua scelta |
| Sono ammesse solo le valute note al tuo ERP | errori di esportazione nell'ERP | **List of Values** su Currency |
| Segnalare valori insoliti senza forzare una correzione | uno script, oppure gli utenti devono ricordarselo | qualsiasi regola con la gravità **Warning** — l'utente conferma il valore con **Acknowledge** |

## Attivare le regole di convalida personalizzate

Le regole di convalida personalizzate si attivano **per tipo di documento**. Non esiste un interruttore valido per l'intera organizzazione.

1. Vai su **Settings → Document Processing → Document Types**.
2. Sulla scheda del tipo di documento, clicca sull'icona **settings** (ingranaggio).
3. Apri la sezione **Custom Validation Rules** e attiva l'interruttore.
4. Clicca su **Manage validation rules** per aprire l'elenco delle regole.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-it.png" alt="Impostazioni del tipo di documento con le regole di convalida personalizzate attive"><figcaption><p>Attiva le regole di convalida personalizzate, poi seleziona «Gestisci le regole di convalida» per aprire l’elenco.</p></figcaption></figure>

Da questo momento la scheda del tipo di documento mostra anche un link **Validation Rules** e un link **Logs** per i log di esecuzione.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>I link sulla scheda del tipo di documento</p></figcaption></figure>

{% hint style="warning" %}
**L'interruttore cambia il modo in cui vengono eseguiti i controlli sugli importi.** Finché le regole di convalida personalizzate sono attive per un tipo di documento, i controlli sugli importi vengono eseguiti da regole: il controllo dei totali ("importo totale = importo netto + imposta") torna come **regola predefinita di sistema attiva** (`totals_sum_check_us` / `totals_sum_check_eu`), quindi non devi ricrearlo. I controlli su importo di riga / sconto (`line_total_math*`) sono regole predefinite di sistema **inattive** per impostazione predefinita; attiva quella adatta ai tuoi documenti se ne hai bisogno. Vedi [Regole predefinite di sistema](custom-validation-rules.md#catalogo-delle-regole-predefinite-di-sistema). Tutte le altre convalide dei campi (campi obbligatori, formati, dati anagrafici) continuano a essere eseguite.
{% endhint %}

## L'elenco delle regole

**Document Types → (document type) → Validation Rules** elenca tutte le regole del tipo di documento.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>L'elenco delle regole: filtro per livello e stato, Import ed Export nella barra degli strumenti e il menu di riga con Edit, Duplicate, Export e Delete.</p></figcaption></figure>

Ogni scheda mostra il nome e la descrizione della regola e i badge del suo **livello** (Header / Line / Table / Field group), della **gravità** (Error / Warning), del **campo** a cui è associato l'errore e della sua **origine**. Usa l'interruttore a destra per attivare o disattivare una regola e il menu **⋮** per modificarla, duplicarla, esportarla o eliminarla. Filtra l'elenco per livello (**All / Header / Line / Table / Field group**) e per stato (**All / Active / Inactive**), oppure cercalo. Ogni scheda mostra anche chi ha modificato per ultimo la regola e quando. L'interruttore viene salvato immediatamente.

La barra degli strumenti contiene i pulsanti **Import** e **Export**. Export scrive le regole del tipo di documento in un file; Import legge un file di questo tipo nello stesso o in un altro tipo di documento o organizzazione. Il menu **⋮** di una regola offre anche **Export** per quella singola regola. Controlla le regole importate con **Test rule** prima di farvi affidamento.

### Regole System default, Customized e Custom

| Origine | Di cosa si tratta | Cosa puoi fare |
| --- | --- | --- |
| **System default** | Una regola fornita con DocBits per tutte le organizzazioni. | Non può essere modificata direttamente — il builder mostra "This is a system default rule and cannot be edited." Clicca su **Customize** per creare una tua copia modificabile, oppure disattivala per fermarla nella tua organizzazione. |
| **Customized** | Una regola predefinita di sistema che la tua organizzazione ha modificato o disattivato. | Modificala come una regola tua. **Reset to Default** elimina la tua copia e ripristina l'originale. |
| **Custom** | Una regola creata dalla tua organizzazione. | Modifica, **Duplicate**, **Delete**. |

Le modifiche alle regole predefinite di sistema non influiscono mai sulle altre organizzazioni.

### Catalogo delle regole predefinite di sistema

DocBits fornisce queste regole predefinite di sistema per il tipo di documento Invoice (molte sono disponibili anche per altri tipi di documento, come le note di credito). Attiva quelle che ti servono; Active significa che la regola viene eseguita senza alcuna azione da parte tua.

| Chiave della regola | Controlla | Stato predefinito |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Importo totale = importo netto + imposta (tolleranza 0.05 / 0.10; ignorato per i documenti elettronici) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Totale di riga = quantità × prezzo unitario, con le varianti di sconto | Inactive |
| `lines_sum_matches_net` | Le righe sommano all'importo netto (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Formato della partita IVA tedesca, formato IBAN SEPA, aliquote fiscali tedesche consentite | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilità delle date | Inactive |
| `line_quantity_positive` | Quantità maggiore di zero sulle righe | Inactive |

## Creare una regola

Clicca su **New rule**. Il builder ha tre passaggi. **Test rule** e **Save** si trovano in alto a destra. **Save** memorizza la regola e la attiva subito; disattivala nell'elenco se non deve ancora essere eseguita.

### Passaggio 1 — Nome e ambito

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207.png" alt="Step 1 of the validation rule builder with the four rule levels Header field, Table line, Whole table and Field group"><figcaption><p>Passaggio 1 per una regola su un campo di testata. I quattro pulsanti di livello decidono cosa vede la regola e dove cade l'errore.</p></figcaption></figure>

| Impostazione | Cosa fa |
| --- | --- |
| **Rule level** | Cosa guarda la regola e dove viene mostrato l'errore — vedi [Livelli delle regole](custom-validation-rules.md#livelli-delle-regole). |
| **Severity** | **Error** contrassegna il campo come non valido e blocca la convalida finché il valore non viene corretto. **Warning** trattiene anch'esso il documento, ma l'utente può sbloccarlo con **Acknowledge** nella schermata di convalida senza modificare il valore. |
| **Rule Name** | Mostrato nell'elenco, nei log e agli amministratori. Scegli un nome che descriva la regola ("La partita IVA del fornitore è obbligatoria per le fatture tedesche"). |
| **Rule key** | Una chiave tecnica generata dal nome. Resta invariata se in seguito rinomini la regola. Clicca sulla matita per scegliere una chiave tua prima del primo salvataggio; dopo non è più modificabile. |
| **Description** | Spiegazione facoltativa per gli altri amministratori. |
| **Table name** | _Solo per Table line._ La tabella di cui vengono controllate le righe, ad esempio `INVOICE_TABLE`. |
| **Attach error to field / column** | Il campo (o, per le righe di tabella, la colonna) che mostra l'errore nella schermata di convalida. |
| **Log execution** | Scrive una voce di log per ogni valutazione, compreso il motivo per cui la regola è stata applicata o meno. Vedi [Log di esecuzione delle regole](rule-execution-logs.md). |

#### Livelli delle regole

| Livello | Viene eseguita | L'errore viene mostrato su | Può leggere | Regola tipica |
| --- | --- | --- | --- | --- |
| **Header field** | una volta per documento | un campo di testata | `header.*`, `doc.*` | "La partita IVA del fornitore è obbligatoria per le fatture tedesche" |
| **Table line** | una volta per ogni riga della tabella selezionata | la cella della riga che non supera il controllo | `row.*` (la riga corrente), `header.*`, `doc.*` | "La quantità deve essere maggiore di zero" |
| **Whole table** | una volta per documento, considerando tutte le righe insieme | un campo di testata | totali sulle righe (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "Gli importi netti di riga devono tornare con l'importo netto" |
| **Field group** | una volta per ogni istanza di un gruppo di campi | l'istanza del gruppo di campi | i campi del gruppo (`group.*`), `header.*`, `doc.*` | un controllo che si applica a ogni istanza di un gruppo di campi ripetuto |

Le regole **Whole table** offrono solo il controllo **Formula**; gli altri controlli non sono disponibili a questo livello. Per una regola **Field group**, il passaggio 1 mostra un selettore **Field group** (la regola compare nell'elenco con il badge *Field group · nome*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207.png" alt="Step 1 of a Field group rule with the Field group picker next to the rule name and key"><figcaption><p>Passaggio 1 di una regola su Field group: il selettore Field group sostituisce il campo di destinazione. Il selettore è vuoto se nessun layout ha un gruppo ripetibile.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207.png" alt="Step 1 for a table line rule with the table name and the column that shows the error"><figcaption><p>Una regola su riga di tabella: la tabella e la colonna che mostra l'errore</p></figcaption></figure>

### Passaggio 2 — Applies when

Decidi se la regola viene eseguita per ogni documento o solo per alcuni. Lascia il campo vuoto per controllare ogni documento. Altrimenti aggiungi righe di condizione — ad esempio "Document Origin is Deutsch" e "Total Amount greater than 250" — e combinale con **All** / **ANY** e gruppi annidati.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>Il controllo viene eseguito solo per i documenti tedeschi superiori a 250 con EUR o senza valuta</p></figcaption></figure>

Per le regole su riga di tabella, la condizione può usare anche le colonne della riga corrente e viene valutata **riga per riga**: le righe che non corrispondono semplicemente non vengono controllate.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Vengono controllate solo le righe articolo (righe con un numero articolo)</p></figcaption></figure>

Le condizioni sono spiegate in dettaglio — ogni campo, operatore e regola di confronto, con molti esempi — nella pagina [Condizioni delle regole (Applies when)](rule-conditions-applies-when.md). Una condizione sull'intestazione o sull'intera tabella può anche guardare il testo del documento stesso (campi **Document text** come _Document Content_ e _First Page Content_, contrassegnati come **Slower**) — vedi [Testo del documento](rule-conditions-applies-when.md#document-text-doc).

### Passaggio 3 — Check: cosa deve essere vero

Scegli un controllo. Le impostazioni sotto le schede cambiano con il controllo che scegli.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207.png" alt="Step 3 of the rule builder with the seven checks Required, Formula, Pattern, Range, Compare fields, Allowed values and List of Values"><figcaption><p>I sette controlli. Required non richiede ulteriori impostazioni.</p></figcaption></figure>

#### Required — il campo deve avere un valore

Fallisce quando il campo è vuoto (mancante o con soli spazi). Nessuna ulteriore impostazione.

Usalo insieme a **Applies when** per rendere un campo obbligatorio **in modo condizionale**. Un campo che deve essere sempre compilato è meglio configurarlo come campo obbligatorio nelle impostazioni del campo.

> _La partita IVA del fornitore è obbligatoria_ — si applica quando _Document Origin is Deutsch_ e _Total Amount greater than 250_.

#### Formula — gli importi devono tornare

Un confronto aritmetico. L'espressione contiene esattamente **un** confronto (`==`, `!=`, `>`, `>=`, `<`, `<=`); entrambi i lati possono usare `+ - * /`, numeri, parentesi e riferimenti ai campi.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-it.png" alt="Regola per l’intera tabella con formula, tolleranza e messaggio di errore"><figcaption><p>Confronta la somma degli importi netti delle righe con l’importo netto della fattura. La tolleranza stabilisce lo scarto ammesso. Nel messaggio di errore, {actual} e {expected} mostrano il valore calcolato e quello atteso.</p></figcaption></figure>

* Clicca sui chip sotto l'espressione per inserire funzioni e prefissi dei campi: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Mentre digiti il nome di un campo si apre un elenco dei campi corrispondenti.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` operano su tutte le righe e sono disponibili solo al livello **Whole table**. `count()` conta le righe in cui la colonna è compilata.
* `default(header.discount, 0)` usa `0` quando il campo è vuoto; `coalesce(header.a, header.b, 0)` usa il primo valore compilato.
* **Tolerance**: per `==` e `!=`, le differenze fino a questo importo valgono come uguali. Usa `0.01` o `0.05` per assorbire gli arrotondamenti. Non ha effetto su `<`, `>`, `<=` e `>=`.
* Gli importi vuoti o illeggibili contano come `0`. Una divisione per zero salta la regola invece di generare un errore.
* Nel messaggio di errore, `{actual}` viene sostituito dal risultato del lato sinistro e `{expected}` dal risultato del lato destro.

Esempi:

| Scopo | Livello | Espressione | Tolleranza |
| --- | --- | --- | --- |
| I totali di testata sono coerenti | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| Le righe tornano con l'importo netto | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Importo di riga = quantità × prezzo unitario | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Imposta non superiore al 19 % dell'importo netto | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Almeno una riga | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern — corrispondenza a un formato / regex

Il valore deve corrispondere a una **espressione regolare**. L'espressione cerca all'interno del valore, quindi ancorala con `^` (inizio) e `$` (fine) quando deve corrispondere l'intero valore. Spunta **Case-insensitive match** se maiuscole e minuscole non contano.

| Formato | Espressione regolare |
| --- | --- |
| `INV-` seguito da sei cifre | `^INV-\d{6}$` |
| Partita IVA tedesca | `^DE\d{9}$` |
| Ordine di acquisto che inizia con 45 e lungo 10 cifre | `^45\d{8}$` |
| Solo cifre | `^\d+$` |
| IBAN (controllo approssimativo) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — tra minimo e massimo

Il valore deve essere un numero compreso tra **Minimum** e **Maximum** (entrambi inclusi). Compila uno o entrambi. Un valore che non è un numero non supera il controllo. Gli importi formattati come `1.234,56` vengono compresi.

I limiti stessi si inseriscono come numeri semplici: un segno facoltativo e cifre, con la virgola accettata come separatore decimale (`0,5`). I separatori delle migliaia, gli esponenti e le parole vengono rifiutati al salvataggio, con un avviso che il limite non è un numero. Inserisci almeno un limite, perché un intervallo senza minimo e senza massimo non viene salvato, e mantieni il minimo uguale o inferiore al massimo.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207.png" alt="A table line rule with the Range check and a minimum of 0.01"><figcaption><p>Range con solo un minimo: le quantità devono essere almeno 0.01</p></figcaption></figure>

#### Compare fields — ad es. data di scadenza ≥ data della fattura

Confronta il valore di un campo con un altro campo, con **oggi** o con un valore fisso, usando _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ o _on or before (≤)_. I numeri vengono confrontati come numeri e le date come date.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** oggi — nessuna fattura con data futura
* Discount **less than** 100

#### Allowed values — da un elenco fisso

Il valore deve essere uno di quelli che digiti, **un valore per riga**. Facoltativamente senza distinzione tra maiuscole e minuscole. Adatto a elenchi brevi e stabili (`EUR`, `CHF`, `USD`).

#### List of Values — da una LOV con nome

Come _Allowed values_, ma i valori provengono da una **List of Values** condivisa, gestita in **Settings › List of Values**. Scegli l'elenco invece di digitarlo di nuovo; quando l'elenco cambia, la regola usa i nuovi valori (dopo un breve ritardo dovuto alla cache). Contano solo i valori delle voci dell'elenco, non le loro etichette.

{% hint style="info" %}
Ad eccezione di **Required**, ogni controllo **viene superato quando il valore è vuoto**. Una regola Pattern su Purchase Order non segnala le fatture senza ordine di acquisto. Se anche un valore vuoto è un problema, aggiungi una regola Required oppure limita la regola con _Applies when … is not empty_.
{% endhint %}

#### Messaggio di errore e codice di errore

* **Error message shown to the processing user** — il testo nella schermata di convalida. Indica cosa non va **e** cosa fare: "La partita IVA del fornitore manca. Le fatture tedesche superiori a 250 EUR devono riportarla."
* **Error code** — un breve codice tecnico, ad esempio `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Compare nelle esportazioni e nei log e permette di raggruppare gli errori.

#### Quando un salvataggio salta un campo

Una regola di convalida ha bisogno di una posizione nella pagina del documento. Se un campo contiene un valore ma non ha alcuna posizione nella pagina, non è possibile associargli alcuna regola — e il salvataggio non segnala quindi un semplice successo: DocBits indica ogni campo saltato e comunica che per esso la regola non è stata salvata.

Assegna al campo una posizione nel modello o nella mappatura, quindi salva di nuovo la regola.

## Test rule

Clicca su **Test rule** per eseguire la versione corrente della regola — salvata o meno — su un documento. Inserisci un **Document ID** oppure passa a **By Document JSON** e incolla i dati estratti. **Nothing is saved** e il documento non viene modificato.

Il risultato è uno di tre esiti:

| Esito | Significato |
| --- | --- |
| **Rule failed — error raised** | La condizione era soddisfatta e il controllo è fallito. Il messaggio viene mostrato esattamente come lo vedrebbe l'utente. |
| **Rule passed** | La condizione era soddisfatta e il controllo è stato superato. Le regole su riga di tabella mostrano il risultato per riga ("4 of 4 checked rows passed"). |
| **Rule skipped — scope not matched** | La condizione _Applies when_ era falsa per questo documento, quindi non è stato controllato nulla e non è stato generato alcun errore. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>Il documento di prova non ha un numero d'ordine: la regola fallisce e mostra il messaggio configurato.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>La condizione Applies when non corrisponde al documento di prova: la regola viene saltata e non viene generato alcun errore.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Una regola su riga di tabella riporta ogni riga controllata</p></figcaption></figure>

Testa ogni nuova regola su almeno un documento che dovrebbe fallire, uno che dovrebbe superare il controllo e uno che dovrebbe essere saltato.

## Quando vengono eseguite le regole

* **Durante l'elaborazione**, insieme alle altre convalide, dopo le regole di estrazione e trasformazione.
* **A ogni salvataggio** del documento nella schermata di convalida.
* **Dopo una modifica a una regola**, i documenti esistenti **non** vengono ricontrollati tutti in una volta. Ogni documento viene ricontrollato con le nuove regole al successivo salvataggio o rielaborazione. I documenti già esportati non vengono interessati.
* Le regole con gravità Error vengono eseguite prima di quelle con gravità Warning; all'interno di ciascun gruppo l'ordine è determinato dalla chiave della regola. Non esiste un'impostazione di priorità. Un campo mostra **un solo** errore: se due regole falliscono sullo stesso campo, vince la prima; le regole successive non la sovrascrivono.
* Gli avvisi vengono raccolti separatamente e non nascondono mai un errore: un campo che non supera anche una regola bloccante mostra solo l'errore, e lì non c'è nulla da confermare.
* Se una regola non può essere valutata — ad esempio per una divisione per zero in una formula — viene saltata. Una regola difettosa non contrassegna mai un documento come non valido per errore.

## Confermare un avviso nella schermata di convalida

Una regola che fallisce con gravità **Warning** trattiene il documento allo stesso modo di un errore: finché il campo non viene confermato, il documento non può essere convalidato. La differenza sta in ciò che deve fare l'utente.

Nella schermata di convalida il messaggio della regola compare sotto il campo, insieme al pulsante **Acknowledge**. Un clic conferma tutti gli avvisi di quel campo senza modificarne il valore. Il messaggio viene quindi sostituito dalla nota **Acknowledged. Changing the value asks again.**

La conferma vale per il valore su cui è stata data. Se l'utente modifica il valore, lo riestrae oppure il campo viene ricontrollato con un esito diverso, l'avviso ricompare e va confermato di nuovo. Un campo che mostra invece un errore bloccante non è confermabile — in quel caso correggi il valore.

Su un documento in sola lettura il pulsante non viene mostrato, quindi un avviso va risolto da chi può modificare il campo.

Il pulsante **Acknowledge** è disponibile per i campi di testata.

## Logs

Attiva **Log execution** in una regola per registrarne le valutazioni. L'opzione è disattivata per impostazione predefinita. Ogni valutazione compare quindi in **Document Types → (document type) → Logs**, con l'esito (**passed**, **failed** o **skipped**), il documento e la traccia della condizione che ne spiega il motivo. La stessa pagina mostra anche i log delle regole di trasformazione e di selezione del layout.

Cerca per chiave della regola, ID della regola o documento e restringi l'elenco per tipo di regola, esito, se la regola è stata eseguita e intervallo di date. Vedi [Log di esecuzione delle regole](rule-execution-logs.md) per i filtri, le colonne, il dettaglio delle voci e le note sulla crescita della tabella. Disattiva di nuovo **Log execution** quando hai finito di analizzare la regola.

## Ricette

Copia queste regole come punto di partenza. Le chiavi di campi e colonne sono quelle del tipo di documento **Invoice** standard; adattale ai tuoi tipi di documento.

**1. Partita IVA del fornitore per le fatture tedesche superiori a 250 EUR** Header field · Error · associa a _Supplier Tax ID_ · Applies when **All**: _Document Origin_ is _Deutsch_, _Total Amount_ greater than _250_ · Check **Required** · Messaggio "La partita IVA del fornitore manca. Le fatture tedesche superiori a 250 EUR devono riportarla." · Codice `REQUIRED_CONDITIONAL`.

**2. I totali di testata tornano** (una variante più rigorosa della regola predefinita di sistema attiva `totals_sum_check_*`) Header field · Error · associa a _Total Amount_ · sempre · **Formula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolleranza `0.01` · Messaggio "Il totale {actual} non corrisponde a netto più imposta ({expected})."

**3. Le righe tornano con l'importo netto** (simile alla regola predefinita di sistema inattiva `lines_sum_matches_net`) Whole table · Error · associa a _Total Net Amount_ · sempre · **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolleranza `0.05` · Messaggio "Gli importi netti di riga danno {actual}, ma l'importo netto della fattura è {expected}." · Codice `LINES_HEADER_MISMATCH`.

**4. La quantità deve essere positiva sulle righe articolo** Table line · Error · tabella `INVOICE_TABLE`, colonna `QUANTITY` · Applies when _row.ITEM\_NUMBER_ is not empty · **Range** minimo `0.01` · Codice `OUT_OF_RANGE`.

**5. Importo di riga = quantità × prezzo unitario** Table line · Warning · colonna `NET_AMOUNT` · sempre · **Formula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolleranza `0.01`.

**6. Formato del numero di fattura di un fornitore** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ is _20723_ · **Pattern** `^INV-\d{6}$`.

**7. Data di scadenza non precedente alla data della fattura** Header field · Error · _Due Date_ · sempre · **Compare fields** Due Date _on or after (≥)_ Invoice Date · Codice `DATE_ORDER`.

**8. Nessuna fattura con data futura** Header field · Error · _Invoice Date_ · sempre · **Compare fields** Invoice Date _on or before (≤)_ oggi.

**9. Solo valute approvate (confermare invece di correggere)** Header field · **Warning** · _Currency_ · sempre · **List of Values** _approved\_currencies_ · Codice `VALUE_NOT_ALLOWED`. L'utente deve confermare l'avviso prima che il documento possa essere convalidato.

**10. Ordine di acquisto obbligatorio oltre 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ greater than _5000_ · **Required**.

## Buone pratiche

* **Inizia con un avviso.** Poiché il salvataggio attiva subito una regola, scegli la gravità **Warning** per una nuova regola, osservala per qualche giorno (Test rule, log) e poi portala a **Error**. Gli utenti non sono obbligati a correggere il valore, ma vengono fermati finché non confermano ogni occorrenza.
* **Una regola, un messaggio.** Diverse regole piccole con messaggi chiari sono più facili da capire di un'unica formula grande.
* **Usa Applies when invece delle copie.** Una regola con una condizione è meglio di cinque copie per cinque fornitori.
* **Sii tollerante con gli importi.** Assegna sempre una tolleranza alle formule sugli importi.
* **Dai alle regole il nome della regola aziendale**, non della tecnica ("Data di scadenza non precedente alla data della fattura", non "Regola di confronto 3").
* **Disattiva Log execution** quando una regola funziona; scrive una voce a ogni salvataggio.

## Risoluzione dei problemi

| Sintomo | Cosa controllare |
| --- | --- |
| La regola non genera mai un errore | La funzione è attivata per il tipo di documento e la regola è **Active**? Esegui **Test rule** sul documento: "skipped" significa che _Applies when_ era falsa. |
| Un campo vuoto non viene segnalato | Solo **Required** segnala i valori vuoti. Aggiungi una regola Required. |
| I controlli sugli importi di riga non vengono eseguiti | Le regole predefinite di sistema `line_total_math*` sono inattive per impostazione predefinita. Attiva quella adatta oppure crea una regola Formula (ricetta 5). Il controllo dei totali è una regola predefinita di sistema attiva. |
| Una regola modificata non ha effetto su un documento | I documenti vengono ricontrollati al successivo salvataggio. Salva o rielabora il documento. |
| Un Pattern corrisponde a valori che non dovrebbe | I pattern cercano all'interno del valore. Ancorali con `^` e `$`. |
| Su un campo viene mostrato solo uno dei due errori | Un campo mostra solo la prima regola che fallisce (prima gli errori, poi gli avvisi). Associa una delle regole a un altro campo oppure unisci le due regole in una sola. |
| Le colonne della tabella mancano in _Applies when_ | Sono disponibili solo al livello **Table line**. |
| La regola predefinita di sistema non può essere modificata | Clicca su **Customize** per creare una tua copia. |

## Vedi anche

* [Condizioni delle regole (Applies when)](rule-conditions-applies-when.md) — le condizioni in dettaglio
* [Regole di trasformazione](transformation-rules) — correggi i valori prima che vengano convalidati
* [Regole di selezione del layout](layout-manager/layout-selection-rules.md) — scegli il layout usato da un documento
* [Impostazione di convalida e match score](fields/setting-validation-and-match-score.md) — impostazioni di convalida per campo

**Come rendo obbligatorio il numero di fattura?** · [Campi e regole](../../../../practice/50-cases.md#set-3)

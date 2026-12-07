# Log di esecuzione delle regole

I **Log di esecuzione delle regole** (**Rule Execution Logs**) mostrano che cosa hanno fatto le tue regole con un documento. Per ogni valutazione di una regola che registra la propria esecuzione, il log conserva l'esito, il documento, la regola e il motivo. Usalo per scoprire perché una regola di validazione è scattata o è rimasta silenziosa, perché una regola di trasformazione ha modificato un valore o è stata saltata e perché una regola di selezione del layout ha scelto o meno un layout.

La stessa pagina serve tre tipi di regole:

* [Regole di convalida personalizzate](custom-validation-rules.md)
* [Regole di Trasformazione](transformation-rules/README.md)
* [Regole di selezione del layout](layout-manager/layout-selection-rules.md)

## Quando una regola viene registrata

Una regola scrive voci di log solo se la sua opzione **Log execution** è attivata. L'opzione si imposta per ogni regola ed è **disattivata per impostazione predefinita**: una nuova regola non lascia quindi alcuna traccia finché non la attivi. Una volta attivata, ogni valutazione di quella regola viene registrata, comprese le valutazioni in cui la regola non si è applicata. Per le regole eseguite per ogni riga di tabella può essere scritta una voce per riga.

{% hint style="warning" %}
Attiva **Log execution** mentre analizzi una regola e disattivalo di nuovo dopo. La tabella dei log continua a crescere a ogni valutazione. Non abbiamo trovato alcuna conservazione o pulizia automatica per queste voci e la pagina non offre modo di eliminarle. Una regola registrata in modo permanente su un tipo di documento ad alto volume produce un gran numero di voci.
{% endhint %}

## Aprire i log

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Sulla scheda del tipo di documento, seleziona **Logs**.

Il link **Logs** compare sulla scheda solo quando per il tipo di documento è attiva almeno una delle funzioni di regola: Gestisci layout, Regole di validazione personalizzate o Regole di trasformazione. Attivale nelle **Altre impostazioni** del tipo di documento (icona a ingranaggio). I log appartengono sempre a un solo tipo di documento: ogni ricerca è limitata al tipo di documento della pagina.

Gli amministratori hanno un secondo accesso dal **Cruscotto**. L'azione di riga **Rule Execution Logs** di un documento apre lo stesso elenco in una finestra a schermo intero. Il documento e il suo tipo sono già compilati, la ricerca è impostata su **Document** e il tipo di regola su **Validation**; cambia il tipo di regola per vedere le altre regole dello stesso documento. L'azione viene mostrata solo quando per il tipo di documento è attiva una delle funzioni di regola.

La pagina è di sola lettura. Non consente di esportare, modificare o eliminare voci.

## Cercare e filtrare

<figure><img src="../../../../.gitbook/assets/core6847-rule-execution-logs-it.png" alt="La pagina Rule Execution Logs con i filtri di ricerca Find by, Rule Type, Outcome, Executed, From Date e To Date sopra la tabella delle voci di log"><figcaption><p>La pagina Rule Execution Logs: filtri in alto, una riga per ogni valutazione sotto. Finché non cerchi, la tabella ti dice cosa inserire.</p></figcaption></figure>

L'intestazione mostra il titolo, il tipo di documento e, dopo una ricerca valida, il numero di voci di log. Il pulsante di aggiornamento ricarica l'elenco.

DocBits non elenca tutte le voci di un tipo di documento in una volta. Prima indichi cosa cercare.

| Filtro | Cosa fa |
| --- | --- |
| **Find by** | Sceglie come cerchi: **Rule key**, **Rule ID** o **Document**. |
| Campo di ricerca | Inserisci il valore. La sua etichetta segue **Find by** (chiave della regola, ID della regola o ID del documento). La ricerca parte poco dopo che hai smesso di digitare. Un valore è obbligatorio. |
| **Rule Type** | **All**, **Validation**, **Transformation** o **Layout selection**. Quando cerchi per **Document**, **Rule Type** è obbligatorio. |
| **Outcome** | Limita l'elenco a un risultato, ad esempio **failed**. Vedi la tabella degli esiti qui sotto. |
| **Executed** | **All**, **Executed** o **Not executed**. |
| **From Date** / **To Date** | Limita l'elenco in base al momento della valutazione. Entrambi i giorni sono inclusi per intero, da 00:00:00 a 23:59:59 UTC. Se **From Date** è successiva a **To Date**, la pagina mostra un errore. |

Finché non hai inserito un valore, la tabella mostra che cosa manca, ad esempio *Search for a rule key, rule ID or document* o *Choose a rule type*. Se nulla corrisponde, mostra *No rule execution logs found*.

## Esiti

L'**Outcome** dipende dal tipo di regola. Il filtro offre tutti i valori, qualunque sia il tipo di regola.

| Tipo di regola | Esiti |
| --- | --- |
| Validazione | **passed**, **failed**, **skipped** |
| Trasformazione | **applied**, **no_change**, **skipped** |
| Selezione del layout | **matched**, **not_matched** |

**Executed** indica se la logica della regola è stata eseguita. Una regola la cui condizione **Applies when** esclude il documento viene registrata come non eseguita.

## La tabella

Le voci più recenti vengono per prime. La tabella non è ordinabile e non ha filtri per colonna. Puoi mostrare 10, 25 (predefinito) o 50 voci per pagina.

| Colonna | Significato |
| --- | --- |
| **Executed At** | Quando la regola è stata valutata. |
| **Outcome** | Il risultato, mostrato come etichetta colorata. |
| **Rule** | La chiave della regola e il tipo di regola. |
| **Scope** | Dove opera la regola, ad esempio un campo di intestazione o una colonna di tabella. |
| **Document ID** | Il documento e il suo tipo di documento. Nascosta quando cerchi per documento, perché ogni riga appartiene allo stesso documento. |
| **Row** | La riga di tabella, per le regole eseguite per riga. |
| **Severity** | La gravità della regola, per le regole di validazione. |

## Dettagli della voce

Seleziona una riga per aprire i dettagli a destra della pagina.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="I dettagli di una voce di log di una regola di trasformazione saltata, con la traccia delle condizioni nei Log Details"><figcaption><p>I dettagli di una voce. La traccia mostra che la regola si aspettava <code>abcd</code> e nel documento ha trovato <code>911892112</code>.</p></figcaption></figure>

I dettagli elencano questi campi: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** e **created_by**. Le voci scritte dal motore delle regole stesso riportano **Rule engine** come autore.

**Log Details** mostra il record completo come JSON. Se la regola ha una condizione **Applies when**, il record contiene la **traccia delle condizioni**: un elemento per ogni riga di condizione con l'operatore, il campo, il valore atteso, il valore effettivo del documento e se la riga è stata superata. Come leggerla è descritto in [Leggere la traccia della condizione nei log](rule-conditions-applies-when.md#leggere-la-traccia-della-condizione-nei-log).

## Domande tipiche

| Domanda | Come trovare la risposta |
| --- | --- |
| Perché è stato mostrato un errore di validazione su un documento? | Cerca per **Document**, scegli **Rule Type** **Validation**, filtra l'**Outcome** su **failed** e apri la voce. |
| Perché una regola non si è applicata? | Filtra **Executed** su **Not executed** oppure **Outcome** su **skipped** e leggi la traccia delle condizioni. |
| La mia trasformazione ha cambiato qualcosa? | Cerca per **Rule key** e confronta **applied** e **no_change**. |
| Quale layout è stato scelto? | Scegli **Rule Type** **Layout selection** e controlla quale regola mostra **matched**. |

## Pagine correlate

* [Regole di convalida personalizzate](custom-validation-rules.md)
* [Regole di Trasformazione](transformation-rules/README.md)
* [Condizioni delle regole (Applies when)](rule-conditions-applies-when.md)
* [Regole di selezione del layout](layout-manager/layout-selection-rules.md)

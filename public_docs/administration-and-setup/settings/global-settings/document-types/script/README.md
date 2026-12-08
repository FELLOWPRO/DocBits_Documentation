# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-it.png" alt="Elenco degli script di un tipo di documento con le schede degli script che mostrano ordine di esecuzione, trigger, versione e interruttore Attivo, più i controlli di ricerca, filtro e ordinamento"><figcaption><p>L'elenco degli script di un tipo di documento.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Spiegazione degli script dei documenti: automatizza la logica personalizzata nel flusso di lavoro dei documenti
{% endembed %}

## A cosa servono gli script

Gli script automatizzano regole specifiche della tua organizzazione, così che le persone non debbano applicarle a mano nella schermata di validazione. Usi tipici in DocBits:

* **Ripulire e uniformare i valori**, ad esempio convertire i simboli di valuta in codici ISO o completare con zeri i numeri di riferimento (vedi [Formattare e combinare i campi](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Applicare regole aziendali**, ad esempio richiedere un numero d'ordine solo per le fatture d'acquisto o creare un'attività di approvazione per importi elevati (vedi [Attività per Importo Elevato della Fattura](scripting-in-docbits/sample-scripts/task-high-amount.md) e [Campi Obbligatori Dinamici](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Confrontare i dati con altri dati**, ad esempio un fornitore con i dati anagrafici o i totali di riga con l'importo netto (vedi [Validazione Fornitore tramite Lookup](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) e [Validazione Somma Tabella](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automatizzare passaggi ripetuti**, ad esempio avviare l'abbinamento PO o calcolare una data di scadenza (vedi [Corrispondenza Automatica OA](scripting-in-docbits/sample-scripts/auto-po-matching.md) e [Calcolo della Data di Scadenza](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Gli script si gestiscono in **Impostazioni → Tipi di documento** (gruppo **Elaborazione documenti**): seleziona **Scripts** su un tipo di documento. Inizia con [Attivare e gestire gli script](script-activation-and-management.md).

## Panoramica

Gli script aggiungono la tua logica aziendale all'elaborazione dei documenti: compilare o correggere campi, calcolare date e totali, rendere i campi obbligatori o nascosti, contrassegnare valori come non validi o creare attività. Gli script sono scritti in Python e vengono eseguiti automaticamente nel punto di elaborazione che scegli, per ogni documento del tipo di documento selezionato.

Usa uno script quando una regola non può essere espressa con le impostazioni standard dei campi o con le regole di validazione, ad esempio «converti il simbolo di valuta in un codice ISO» o «imposta la data di scadenza a 30 giorni dopo la data della fattura».

Apri gli script in **Impostazioni → Elaborazione documenti → Tipi di documento** e seleziona **Scripts** sulla scheda del tipo di documento.

## Prerequisiti

* Il modulo **Document Script** deve essere abilitato per la tua organizzazione. Senza di esso, il link **Scripts** non compare sulla scheda del tipo di documento.
* Per aprire l'editor serve un amministratore. Se non hai accesso, l'editor mostra una scheda **No access** invece dello script.
* L'editor accetta solo **Python**; non esiste una selezione del linguaggio.

## Funzionalità chiave e opzioni

1. **Gestione degli script**:
   * **Name**: nome univoco dello script.
   * **Document Type** e **Sub Document Type**: i documenti a cui si applica lo script.
   * **Trigger On**: quando viene eseguito lo script. Opzioni disponibili: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** e **All**.
   * **Execution order**: determina l'ordine degli script eseguiti con lo **stesso trigger** (prima i numeri più bassi). Gli script con trigger diversi vengono eseguiti nell'ordine delle fasi di elaborazione (ad esempio **After Extraction** prima di **Before Validation**), indipendentemente dai loro numeri; gli script con trigger **All** vengono eseguiti per ultimi.
   * **Active/Inactive**: attiva o disattiva uno script senza eliminarlo. Uno script inattivo non viene eseguito.
2. **Editor degli script**: scrivi e modifica il codice Python, con un assistente AI e una cronologia delle versioni. Vedi [Creazione e modifica degli script](creating-and-editing-scripts.md) e [Assistente AI nell'editor di script](script-ai-assistant.md).
3. **Funzioni ed esempi**: [Script in DocBits](scripting-in-docbits/README.md) elenca le funzioni, le [variabili di contesto](scripting-in-docbits/context-variables.md) e [script di esempio](scripting-in-docbits/sample-scripts/README.md) pronti all'uso.

## Come vengono eseguiti gli script

* Gli script vengono eseguiti in un ambiente Python limitato. Puoi usare le funzioni di DocBits e le operazioni Python standard, ma non `import`, `open`, `eval` o funzioni simili; lo script viene controllato quando lo salvi e di nuovo quando viene eseguito.
* Se uno script fallisce, il documento **non** viene fermato: DocBits registra l'errore per quello script (successo o errore, tempo di esecuzione e messaggio di errore) e prosegue l'elaborazione con lo script successivo. Il log degli script nella schermata di validazione del documento lo mostra.
* Vengono eseguiti solo gli script **attivi**. L'Execution order ordina soltanto gli script che condividono un trigger (vedi sopra).

## Prima di usare gli script

Uno script eseguito automaticamente può modificare i valori di ogni documento. L'editor non ha un pulsante **Test**. Provalo prima elaborando documenti rappresentativi, preferibilmente in un'organizzazione di test, e attivalo solo quando il risultato è corretto. Vedi [Test degli script](testing-scripts.md) e [Attivare e gestire gli script](script-activation-and-management.md).

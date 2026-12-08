# Attivazione e gestione degli script

## Video guida: gestire gli script

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/it.mp4" %}
Gestire gli script di un tipo di documento
{% endembed %}

Il video mostra l'elenco degli script con filtro e ordinamento, l'attivazione e la disattivazione degli script, la copia, la cronologia delle versioni e l'eliminazione con conferma.

Gli amministratori usano **Scripts** per gestire le regole di elaborazione di un tipo di documento. Questa guida mostra dove trovare gli script, come attivarli o disattivarli e come modificare in sicurezza uno script già pubblicato.

## Trovare uno script

**Prerequisiti:** il modulo **Document Script** deve essere abilitato per la tua organizzazione (altrimenti il link **Scripts** non viene mostrato) e l'editor richiede un account amministratore. Senza accesso, l'editor mostra una scheda **No access**.

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Sul tipo di documento che vuoi gestire, seleziona **Scripts**. La pagina elenca gli script di quel tipo di documento. Puoi aprire l'elenco anche dall'icona degli script nella schermata di validazione.
3. Cerca per nome, tipo di documento, sottotipo di documento o trigger, oppure usa **All**, **Active** e **Inactive** (con contatori) per restringere l'elenco.
4. Apri il popover del **filtro** per filtrare per **Evento di attivazione** e per un intervallo di date **Modificato da / Modificato in**. **Applicare** applica il filtro, **Cancella I Filtri** lo reimposta.
5. Scegli l'ordinamento con i pulsanti di ordinamento: **Execution order** (predefinito), **A-Z**, **Z-A**, modificati dal più recente o dal meno recente.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-it.png" alt="Il popover del filtro aperto nell'elenco degli script, con Evento di attivazione, Modificato da, Modificato in, Cancella I Filtri e Applicare"><figcaption><p>Il popover del filtro: evento di attivazione e intervallo di date di modifica.</p></figcaption></figure>

Ogni scheda mostra il nome dello script, il suo ordine di esecuzione come badge numerato, il trigger, la versione, chi lo ha creato e modificato per ultimo e lo stato. Un badge **Standard** contrassegna uno script predefinito fornito da DocBits: è di sola lettura e non può essere eliminato. La matita apre l'editor; l'icona di copia duplica lo script (la finestra propone il nome «<nome> (Copy)»); l'icona del cestino elimina lo script dopo una conferma. **Nuovo** apre l'editor per un nuovo script. Quando non esiste ancora alcuno script, la pagina mostra **No scripts yet** con un pulsante per crearne uno.

### Lavorare su più script contemporaneamente

Seleziona più schede per mostrare la barra di selezione. Offre **Activate**, **Deactivate**, **Copy** e **Delete** per tutti gli script selezionati; l'eliminazione chiede conferma («Delete Multiple Scripts?») e salta gli script **Standard**. Nella barra è visibile un pulsante **Export**, ma l'esportazione non è ancora disponibile.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-it.png" alt="Elenco degli script di un tipo di documento, ordinato per ordine di esecuzione; ogni scheda mostra accanto al nome un badge numerato con l'ordine di esecuzione"><figcaption><p>Il badge numerato su ogni scheda è l'ordine di esecuzione dello script.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc656-script-scripts-list-inactive-it-20261011.png" alt="Elenco degli script del tipo di documento Fattura con un esempio inattivo e i filtri Tutti, Attivo e Inattivo"><figcaption><p>Controlla lo stato a destra della scheda dello script prima di modificarlo.</p></figcaption></figure>

## Impostare l'ordine di esecuzione

Usa **Execution order** per controllare la sequenza degli script con lo **stesso trigger**: i numeri più bassi vengono eseguiti per primi. Gli script con trigger diversi vengono eseguiti nell'ordine delle fasi di elaborazione (ad esempio **After Extraction** prima di **Before Validation**), indipendentemente dai loro numeri. Gli script con trigger **All** vengono eseguiti dopo gli script dei trigger specifici.

1. Apri lo script nell'editor.
2. Inserisci un numero intero in **Execution order**, da 0 in su. Lascia il campo vuoto per mantenere 0.
3. Salva lo script. Lettere, decimali e numeri negativi vengono rifiutati con un errore sul campo e non viene salvato nulla.

Se modifichi l'ordine di esecuzione e poi attivi una versione, DocBits salva prima lo script e attiva la versione solo se quel salvataggio riesce.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-editor-it.png" alt="Editor dello script con il campo Execution order a destra del selettore del trigger"><figcaption><p>L'ordine di esecuzione nell'editor dello script.</p></figcaption></figure>

## Attivare o disattivare uno script

Usa l'interruttore **Active/Inactive** sulla scheda dello script. La modifica viene salvata immediatamente; i conteggi dell'elenco si aggiornano per mostrare il risultato. Uno script inattivo resta disponibile per essere esaminato o modificato, ma non viene eseguito durante l'elaborazione dei documenti.

**Controlla lo stato dopo aver creato uno script.** Dopo aver salvato un nuovo script, guarda l'interruttore **Active/Inactive** sulla sua scheda e portalo su **Inactive** se lo script è solo una bozza o un esempio di prova.

## Modificare uno script esistente

1. Seleziona la scheda dello script o la sua icona a matita. Una versione pubblicata è di sola lettura, quindi non puoi scriverci sopra direttamente.
2. In **Version History**, seleziona l'icona a matita della versione che vuoi modificare. Questo crea una **Bozza** basata su quella versione.
3. Modifica la bozza e seleziona l'icona **Save**. Prima di salvare, controlla il nome, il tipo di documento, il trigger e il codice.
4. Testa lo script modificato elaborando documenti rappresentativi in un ambiente di test (l'editor non ha un pulsante **Test**). Quando è pronto, seleziona l'icona di spunta della bozza in **Version History** per rendere attiva quella versione. DocBits avvisa che le modifiche non salvate vanno perse quando attivi un'altra versione.
5. Torna all'elenco degli script e controlla l'interruttore **Active/Inactive** della scheda. La versione contrassegnata come **ACTIVE** nella Version History identifica la versione selezionata; l'interruttore della scheda determina se lo script viene eseguito.

<figure><img src="../../../../../.gitbook/assets/dbdc656-script-script-published-version-it-20261011.png" alt="Versione pubblicata dello script mostrata come di sola lettura con un messaggio per clonarla come bozza"><figcaption><p>Una versione pubblicata non può essere modificata direttamente. Usa la matita nella Version History per creare una bozza.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc656-script-script-editable-draft-it-20261011.png" alt="Bozza modificabile nella Version History accanto alla versione attiva dello script"><figcaption><p>Salva e controlla la bozza prima di renderla la versione attiva.</p></figcaption></figure>

### Version History

**Show Version History** apre un elenco di tutte le versioni dello script. Ogni versione mostra il suo stato (**DRAFT**, **ACTIVE** o **APPROVED**), l'utente e le azioni seguenti; usa **Load more** per vedere le versioni meno recenti.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-it.png" alt="L'editor dello script con nome, tipo di documento, trigger e ordine di esecuzione, il codice e il pannello Cronologia delle versioni aperto"><figcaption><p>L'editor con il pannello Cronologia delle versioni: la versione attiva (v2) e quella approvata (v1) con data e utente.</p></figcaption></figure>

* **Mark as Active** (icona di spunta): rende attiva la versione.
* **Restore Version**: ripristina una versione precedente. Non viene offerta per la versione attiva o approvata.
* **Create Draft** (icona a matita): crea una bozza modificabile dalla versione.
* **Delete Draft**: rimuove una bozza. Viene offerta solo per le bozze e solo se lo script ha più di una versione.

Quando rendi attiva un'altra versione, DocBits avvisa che le modifiche non salvate vanno perse. **Undo Unsaved Changes** nella barra degli strumenti scarta le modifiche non salvate.

Per esempi di script e le funzioni disponibili, vedi [Script in DocBits](scripting-in-docbits/README.md).

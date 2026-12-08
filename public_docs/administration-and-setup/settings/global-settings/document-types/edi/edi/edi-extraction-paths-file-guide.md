# Guida al file Extraction Paths EDI

La configurazione **Extraction Paths** indica a DocBits dove trovare i valori del documento in un documento EDI/XML strutturato. Mappa i campi del documento e le colonne di tabella su espressioni XPath. Modifica questa configurazione solo se gestisci i formati dei documenti elettronici della tua organizzazione.

## Aprire gli Extraction Paths

1. Vai su **Impostazioni → Elaborazione dei documenti → Tipi di Documento**.
2. Apri **E-Doc** per il tipo di documento che vuoi configurare. Le schermate seguenti mostrano un **Purchase Order**; i passaggi sono gli stessi per gli altri tipi di documento.
3. Espandi il formato **EDI** e seleziona la scheda **Extraction paths** (tipo JSON).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-it.png" alt="Il formato EDI espanso nell’amministrazione E-Doc con le schede Trasformazione, Percorsi di estrazione e Anteprima unite da frecce e il Descrittore di struttura sotto, ciascuno con Predefinito e il tipo"><figcaption><p>I tre passaggi del formato EDI e il Descrittore di struttura.</p></figcaption></figure>

Se devi modificare un altro componente EDI, usa la guida corrispondente: [Transformation](edi-transformation-file-guide.md) o [Preview](edi-preview-file-guide.md).

## Leggere la mappatura

L'intestazione della pagina di dettaglio mostra il formato e un menu a tendina delle versioni; il badge **Active** identifica la versione attualmente in uso. La mappatura JSON si trova nell'editor. **Format** dispone il JSON per facilitarne la lettura; non attiva una versione.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-it.png" alt="Passaggio Percorsi di estrazione del formato EDI nella scheda Codice con il menu delle versioni che mostra v3 Attivo, il pulsante Modifica, il campo Documento di esempio e la mappatura JSON"><figcaption><p>La mappatura EDI attiva di un ordine di acquisto.</p></figcaption></figure>

Il JSON ha due parti principali:

* `fields` mappa un campo DocBits come `invoice_id` sull'XPath del valore nell'XML.
* `tables` identifica una riga ripetuta con `row_path` e mappa ogni colonna della tabella con il suo `name` e `path`.

Ad esempio, la mappatura dell'ordine di acquisto mostrata comprende `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. La sua tabella `order_table` usa `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"` e il percorso di ogni colonna (ad esempio `ITEM_NUMBER/text()`) è relativo a una riga. La struttura XML e i nomi dei campi DocBits possono differire; copia i percorsi dal tuo documento di esempio anziché da questo esempio.

## Creare e verificare una modifica

**Edit** (oppure la matita nel menu a tendina delle versioni) crea una **bozza**. Apporta le modifiche al JSON in quella bozza. **Save** è disattivato finché il JSON non è valido. Verifica i nomi dei campi e i percorsi rispetto al tuo XML prima di attivarla. Il segno di spunta della bozza nel menu a tendina attiva quella versione; l'attivazione di una nuova versione sostituisce quella precedentemente attiva. Usa l'icona del cestino solo per eliminare una bozza non desiderata.

Seleziona un **Sample document** e fai clic su **Run all steps**. Confronta i valori restituiti con il documento di origine.

Il tuo documento non è nell'elenco di esempio? Incolla il suo ID o URL in **Sample document**; apri il documento caricato in DocBits per copiarne l'ID. Per informazioni di contesto su questi file, vedi le [impostazioni EDI](README.md) e la [guida video EDI](edi-videos.md).

## Regole effettive e attivazione

Se una nota di credito elettronica compare come fattura, segui la [guida alla risoluzione dei problemi di classificazione](../credit-note-recognized-as-invoice.md). Tratta l'origine personalizzata o predefinita effettiva, i codici di tipo, gli Extraction Paths e l'attivazione sicura.

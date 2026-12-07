# Guida al file Transformation EDI

La configurazione **TRANSFORMATION** converte l'input EDI nell'XML strutturato utilizzato da DocBits. È un foglio di stile **XSLT**. Questa guida è destinata a chi gestisce un formato di documento elettronico; per verificare una modifica serve un documento EDI rappresentativo.

## Aprire la Transformation

1. Vai su **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e apri **E-Doc** per il tipo di documento che vuoi configurare.
2. Espandi il formato **EDI**. I suoi passaggi sono mostrati come schede della pipeline. Seleziona la scheda **Transformation** (tipo XSLT). Le schermate mostrano un tipo di documento **Purchase Order**; i passaggi sono gli stessi per gli altri tipi di documento.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-list-en.png" alt="Vista precedente dell'elenco del formato EDI con TRANSFORMATION XSLT sopra PREVIEW ed EXTRACTION PATHS"><figcaption>Scegli il passaggio Transformation del formato EDI (vista precedente).</figcaption></figure>

## Leggere il foglio di stile e la versione

L'intestazione mostra il formato e un menu a tendina con le sue versioni; **Active** indica la versione attualmente in uso. Il foglio di stile compare nell'editor. L'esempio mostrato usa `xsl:value-of` per copiare valori come il numero d'ordine (`//BEG/BEG03`) e la data dell'ordine dall'input EDI in una struttura XML `PURCHASE_ORDER`, con un `ORDER_LINE` per ogni riga articolo `PO1`. Una transformation di fatture funziona allo stesso modo, ma produce una struttura di fattura. Il tuo documento può usare percorsi EDI diversi. **Format** dispone il sorgente per facilitarne la lettura; non attiva una versione. Se modifichi un passaggio Default, DocBits crea prima una copia propria della tua organizzazione.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-detail-en.png" alt="Editor TRANSFORMATION XSLT con la versione attiva e la mappatura dell'ordine di acquisto"><figcaption>La transformation EDI attiva di un ordine di acquisto.</figcaption></figure>

**Edit** (oppure la matita nel menu a tendina delle versioni) crea una **bozza** per le modifiche. Controlla e testa la bozza prima di attivarla con il suo segno di spunta nel menu a tendina. Una versione attivata sostituisce la versione precedentemente attiva. L'icona del cestino elimina una bozza non desiderata; viene offerta solo per le bozze inattive quando esiste più di una versione.

## Testare prima dell'attivazione

Seleziona un **Sample document** (uno degli ultimi documenti di questo formato oppure un ID o URL di documento incollato) e fai clic su **Run all steps**. Confronta l'output restituito con il documento originale e con i campi XML attesi.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="Vista precedente del pannello di test della transformation con un campo Document ID e il pulsante Test"><figcaption>Testa la transformation selezionata con un documento EDI rappresentativo (vista precedente).</figcaption></figure>

Dopo la transformation, DocBits usa gli [Extraction Paths](edi-extraction-paths-file-guide.md) per mappare i valori XML sui campi. Il [file Preview](edi-preview-file-guide.md) controlla la visualizzazione leggibile. Per una dimostrazione passo passo, vedi la [guida video EDI](edi-videos.md).

## Tipo di documento e attivazione

* Un file specifico dell'organizzazione (Custom) ha la precedenza su quello predefinito (Default) per il formato di documento elettronico rilevato.
* Verifica quale nodo dell'XML trasformato fornisce il tipo di documento (`invoice_type`); il percorso dipende dal formato. Una Preview renderizzata non dimostra il tipo di documento memorizzato.
* **Save** memorizza una bozza; attivala con il segno di spunta dopo il test. Save è disattivato finché l'XSLT non è XML ben formato.

Per le note di credito mostrate come fatture (codici di tipo 381/261), vedi la [guida alla risoluzione dei problemi di classificazione](../credit-note-recognized-as-invoice.md).

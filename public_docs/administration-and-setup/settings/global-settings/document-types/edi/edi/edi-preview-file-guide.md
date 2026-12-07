# Guida al file Preview EDI

Il file **PREVIEW** controlla come un documento EDI strutturato viene visualizzato per essere letto da una persona. In DocBits è una configurazione **XSLT**, separata dalla mappatura JSON **EXTRACTION PATHS**. Usa questa guida se gestisci i formati dei documenti elettronici della tua organizzazione.

## Trovare il file Preview

1. Vai su **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e apri **E-Doc** per il tipo di documento interessato.
2. Espandi il formato elettronico, ad esempio **EDI**.
3. Seleziona la scheda **Preview** (tipo XSLT). Questa scheda è il file del foglio di stile; per testarlo, usa **Sample document** e **Run all steps** nella pagina di dettaglio (vedi sotto).

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-list-en.png" alt="Vista precedente dell'elenco EDI con le righe separate PREVIEW XSLT ed EXTRACTION PATHS JSON"><figcaption>Scegli il passaggio Preview (XSLT) del formato EDI (vista precedente).</figcaption></figure>

## Capire l'editor e le versioni

L'intestazione della pagina di dettaglio mostra il formato e un menu a tendina delle versioni. **Active** indica la versione attualmente in uso. L'editor contiene un foglio di stile XSLT. L'HTML e il CSS controllano layout e aspetto; l'XSLT inserisce i valori del documento strutturato. **Format** dispone il sorgente per facilitarne la lettura e non attiva una versione.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-detail-en.png" alt="Dettaglio di PREVIEW XSLT con versione attiva, foglio di stile e pulsante Format"><figcaption>Il foglio di stile PREVIEW e le sue versioni.</figcaption></figure>

**Edit** (oppure la matita nel menu a tendina delle versioni) crea una **bozza** per le modifiche. Dopo aver verificato le modifiche, attiva la bozza con il segno di spunta nel menu a tendina. Una versione attivata sostituisce quella precedentemente attiva. Elimina con l'icona del cestino solo una bozza non desiderata. **Save** è disattivato finché il foglio di stile non è XML ben formato.

## Testare un'anteprima

Seleziona un **Sample document** e fai clic su **Run all steps**. Controlla il documento visualizzato per verificare se etichette, valori e righe di tabella sono leggibili.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="Vista precedente del pannello di test di Preview XSLT con un campo Document ID e il pulsante Test"><figcaption>Testa la versione Preview selezionata con un documento di esempio reale prima dell'attivazione (vista precedente).</figcaption></figure>

Per la mappatura dei campi sull'XML, usa la [guida agli Extraction Paths](edi-extraction-paths-file-guide.md). Per il passaggio di conversione dell'origine, vedi la [guida alla Transformation](edi-transformation-file-guide.md). La [guida video EDI](edi-videos.md) offre una dimostrazione passo passo.

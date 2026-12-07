# Impostazioni EDI

Electronic Data Interchange (EDI) è lo scambio automatizzato di documenti commerciali come ordini, conferme d'ordine, avvisi di spedizione e fatture tra aziende. In DocBits, le impostazioni EDI controllano come un messaggio EDI in arrivo (ad esempio una fattura X12 810 o un ordine di acquisto 850) viene letto, trasformato in XML e mappato sui campi di DocBits, in modo da essere elaborato come qualsiasi altro documento.

## Dove si trova

**Impostazioni → Elaborazione dei documenti → Tipi di Documento**, quindi apri **E-Doc** sul tipo di documento che vuoi configurare (ad esempio Fattura o Ordine di acquisto) ed espandi il formato **EDI**. Questi file vengono normalmente gestiti dagli amministratori. Modifica questi file solo se gestisci i formati dei documenti elettronici della tua organizzazione.

## I quattro file di configurazione

Un modello EDI è composto da un massimo di quattro file per tipo di documento. DocBits li applica in questo ordine:

| Passaggio | File | Tipo | Cosa fa | Guida |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Raggruppa i segmenti EDI ripetuti (ad esempio da `N1` a `N4`) in modo che i segmenti correlati vengano letti come un'unica unità. | [Guida allo Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Converte il messaggio EDI analizzato nell'XML strutturato utilizzato da DocBits. | [Guida alla Transformation](edi-transformation-file-guide.md) |
| 3 | Extraction Paths | JSON | Mappa le espressioni XPath di quell'XML sui campi e sulle colonne di tabella di DocBits. | [Guida agli Extraction Paths](edi-extraction-paths-file-guide.md) |
| 4 | Preview | XSLT | Controlla la visualizzazione leggibile del documento strutturato. | [Guida alla Preview](edi-preview-file-guide.md) |

Per le tabelle di riferimento a livello di campo per ciascun tipo di messaggio, vedi le [mappature EDI](edi-mappings/README.md). Brevi guide pratiche si trovano nella pagina [Video EDI](edi-videos.md). Tieni presente che una [nota di credito può essere riconosciuta come fattura](../credit-note-recognized-as-invoice.md) se il codice di tipo non è mappato correttamente.

## Come funzionano le versioni

Ogni file ha un menu a tendina delle versioni nell'intestazione della sua pagina di dettaglio, con lo stato di ciascuna versione (**Active**, **Approved** o **Draft**). La versione attiva non può essere modificata direttamente: scegli **Edit** per creare una bozza, modifica e testa la bozza, quindi attivala con il segno di spunta nel menu a tendina. L'attivazione di una versione sostituisce quella precedentemente attiva per i nuovi documenti, quindi testa prima di attivare.

## Raccomandazioni

* Testa ogni bozza con **Run all steps** e un documento EDI rappresentativo scelto in **Sample document** prima di attivarla.
* Se possibile, limita ogni bozza a una sola modifica, in modo da capire quale modifica ha causato una differenza.
* Le versioni precedenti restano nel menu a tendina delle versioni come riferimento. Un file ripristinato ai valori predefiniti, o eliminato, perde tutte le sue versioni personalizzate.
* Annota il motivo di una modifica, ad esempio in un tuo registro delle modifiche.

Se qualcosa non funziona come previsto, vedi [Risoluzione dei problemi](troubleshooting-5.md).

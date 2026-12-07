# FatturaPA: visualizzare un attributo sulle righe fattura

FatturaPA è il formato di fattura elettronica italiano (per i formati supportati vedi la [guida all'Italia](supported-electronic-documents/italy.md)). Questa pagina spiega dove controllare un attributo di riga, ad esempio il numero dell'ordine di acquisto, prima di modificarne la mappatura o l'anteprima della fattura. Usala quando un valore dell'XML manca nella tabella fattura della schermata di convalida, oppure viene estratto ma non compare nell'anteprima della fattura. **Non aggiungere una seconda colonna `PURCHASE_ORDER` senza prima controllare la mappatura attiva:** la mappatura standard ne contiene già una.

## Trovare i tre file FatturaPA

Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc**, quindi espandi **FATTURAPA**. L'elenco attuale contiene tre file diversi:

* **TRANSFORMATION (XSLT)** legge l'XML sorgente FatturaPA e produce i dati fattura normalizzati.
* **PREVIEW (XSLT)** crea l'anteprima visiva della fattura in stile HTML/PDF a partire da questi dati.
* **EXTRACTION PATHS (JSON)** mappa i valori normalizzati nei campi e nelle colonne della tabella di DocBits.

<figure><img src="../../../../../.gitbook/assets/dbdc-628-fatturapa-list-it-20261010.png" alt="Impostazioni E-Doc in italiano con FATTURAPA, Transformation, Preview ed Extraction Paths"><figcaption><p>L'elenco dei file FATTURAPA nelle impostazioni E-Doc.</p></figcaption></figure>

## Controllare il valore di riga estratto

Aprire **EXTRACTION PATHS (JSON)**. Nella versione attiva, trovare l'array `tables` con le sue `columns`. La versione standard include già `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Controllare il valore in una fattura di prova reale prima di modificarlo. Se serve un altro attributo, individuarne il valore nei dati normalizzati, quindi aggiungere un nome di colonna distinto e il percorso corrispondente in una versione bozza.

<figure><img src="../../../../../.gitbook/assets/dbdc-628-fatturapa-json-it-20261010.png" alt="Percorsi di estrazione FATTURAPA in JSON con la versione attiva e una colonna tabella PURCHASE_ORDER esistente"><figcaption><p>La mappatura di estrazione JSON attiva contiene già una colonna per il numero d'ordine.</p></figcaption></figure>

Per la spiegazione dettagliata dei percorsi di estrazione, vedere la [Guida al File dei Percorsi di Estrazione EDI](edi/edi-extraction-paths-file-guide.md).

## Modificare trasformazione o anteprima solo quando necessario

Se il valore normalizzato manca, esaminare **TRANSFORMATION (XSLT)** e il percorso XML sorgente che dovrebbe produrlo. Una modifica qui influisce sui dati usati dai passaggi successivi di mappatura e anteprima. Se il valore viene estratto correttamente ma è assente dalla fattura visiva, esaminare **PREVIEW (XSLT)** e la riga della tabella interessata in quel modello. I due file XSLT hanno scopi diversi.

<figure><img src="../../../../../.gitbook/assets/dbdc-628-fatturapa-transformation-it-20261010.png" alt="Trasformazione FATTURAPA attiva in XSLT che produce i dati fattura INVOICE normalizzati"><figcaption><p>La trasformazione legge l'XML sorgente e crea i campi fattura normalizzati.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-628-fatturapa-preview-it-20261010.png" alt="Anteprima FATTURAPA attiva in XSLT con output HTML e stili della tabella fattura"><figcaption><p>L'anteprima controlla l'output visivo della fattura.</p></figcaption></figure>

Come si lavora con i due file XSLT è spiegato nella [Guida al File di Trasformazione EDI](edi/edi-transformation-file-guide.md) e nella [Guida al File Anteprima EDI](edi/edi-preview-file-guide.md).

Usare la matita su una scheda di versione per preparare una modifica. Controllare la bozza e usare **Anteprima** con una fattura FatturaPA rappresentativa prima di attivarla. L'attivazione di una bozza modifica l'output di tutte le future fatture FatturaPA della tua organizzazione, quindi testa prima.

Non presumere un paese di origine fisso per tutti i documenti elettronici. Verifica paese, valuta e formato numerico della fattura rispetto al documento sorgente e alla configurazione della propria organizzazione.

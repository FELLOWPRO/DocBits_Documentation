# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 è il formato europeo di fatturazione elettronica utilizzato sulla rete Peppol. È una fattura XML UBL che segue la norma europea EN 16931. DocBits legge direttamente una tale fattura dal suo XML, estrae i dati della fattura nei campi di DocBits e genera un'anteprima PDF leggibile, così non è necessario digitare i dati né riconoscerli da una scansione.

Usa questa pagina per vedere quali elementi Peppol DocBits legge e dove puoi adattarli.

{% hint style="info" %}
DocBits elabora il **file** della fattura Peppol. La ricezione di file dalla rete Peppol richiede un access point o un altro modo per consegnare l'XML a DocBits (ad esempio e-mail o caricamento); si tratta di un'integrazione separata. Vedi la [guida Internazionale](../supported-electronic-documents/international.md).
{% endhint %}

## Dove trovarlo

**Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc**, quindi apri il formato **PEPPOL BIS 3.0** (elencato sotto International). Il formato ha i tre passaggi **Transformation**, **Extraction Paths** e **Preview**; per come interagiscono vedi [Documenti elettronici e configurazione EDI](../README.md).

* La Transformation di questo formato e la sua mappatura XML sono documentate in [File di trasformazione e Mappatura](transformation-file-and-mapping.md), incluso il download del file Transformation standard.
* Per modificare un passaggio, crea una bozza con l'icona della matita, testala con un documento rappresentativo e attivala con il segno di spunta.

## Cosa legge DocBits

La configurazione standard copre queste aree della fattura Peppol:

| Area | Elemento UBL | Contenuto |
| --- | --- | --- |
| Fornitore | `cac:AccountingSupplierParty` | Indirizzo elettronico (`cbc:EndpointID`), nome, numero di registrazione legale (`cbc:CompanyID`), via, città e codice postale |
| Acquirente | `cac:AccountingCustomerParty` | Indirizzo elettronico, nome, numero di registrazione legale, via, città e codice postale |
| Dettagli della fattura | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Numero fattura, data di emissione, data di scadenza e tipo di fattura |
| Righe della fattura | `cac:InvoiceLine` | Numero di riga, quantità fatturata, importo di riga, descrizione, nome articolo, numero articolo del fornitore, prezzo unitario e quantità base |
| Istruzioni di pagamento | `cac:PaymentMeans` | Codice del metodo di pagamento (`cbc:PaymentMeansCode`) e identificativo di pagamento (`cbc:PaymentID`) |
| Imposta | `cac:TaxTotal` | Importo totale dell'imposta e dettagli per ogni subtotale d'imposta (`cac:TaxSubtotal`) |

La Transformation mappa ciascuno di questi elementi su un albero XML strutturato, che gli Extraction Paths assegnano poi ai campi e alle colonne di tabella di DocBits. L'elenco completo degli elementi è in [File di trasformazione e Mappatura](transformation-file-and-mapping.md).

## Preview

DocBits genera un PDF dai campi importati con un layout standard, così gli utenti dispongono di un documento leggibile come riferimento. Il layout è definito nel passaggio **Preview** del formato e può essere adattato lì.

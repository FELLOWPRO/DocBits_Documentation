# Mapping di esportazione per Infor LN e CSD

Questa guida descrive il controllo del mapping. Scegliere prima API fatture LN o percorso ION/BOD concordato. Gli esempi sono estratti strutturali incompleti, non file pronti da caricare.

## Mapping dell’API fatture LN

L’API usa ExternalInvoiceRegistration. Ogni campo deve essere nell’elenco della sezione e avere un’assegnazione. SF_ fornisce un valore statico; HF_ legge l’intestazione DocBits. ITF_, IRF_ e ICF_ mappano imposte, ricevimenti e costi. TF_ indica i dati della riga preparata.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency

InvoiceTaxFields=TaxCode,TaxCountry,TaxBaseAmount,TaxAmount
ITF_TaxCode=TF_tax_code
ITF_TaxCountry=TF_tax_country
ITF_TaxBaseAmount=TF_net_amount
ITF_TaxAmount=TF_tax_amount

InvoiceReceipt=invoice_table
InvoiceReceiptFields=Order,OrderPosition,Receipt,ReceiptLine,InvoicedQuantity
IRF_Order=TF_purchase_order
IRF_OrderPosition=TF_line_number
IRF_Receipt=TF_delivery_number
IRF_ReceiptLine=TF_delivery_line
IRF_InvoicedQuantity=TF_quantity

InvoiceCost=cost_lines
InvoiceCostFields=LedgerAccount,Amount,Dimension1
ICF_LedgerAccount=TF_ledger_account
ICF_Amount=TF_amount
ICF_Dimension1=TF_dimension_1
```

Controllare società finanziaria, fornitore, codice/paese/base/importo fiscale, riferimenti completi ordine/ricevimento, conti e dimensioni. Confermare importi netti o lordi e note di credito. Non copiare società e scelte sugli importi da un’altra implementazione.

Gli archivi possono contenere TaxSummaryFields/TSF_. Il percorso descritto usa InvoiceTaxFields/ITF_: trattare il vecchio file come una migrazione e verificare il payload fiscale. Un campo visibile o una voce HF_ assente da HeaderFields non prova l’invio.

## CSD e LN tramite ION/BOD

Il mapping BOD DocBits e la trasformazione ION destinataria sono distinti. DocBits invia Sync.CaptureDocument; la trasformazione concordata genera il messaggio accettato dall’ERP. Confermare il percorso SupplierInvoice CSD con l’amministrazione Infor. Gli alias seguenti illustrano CaptureDocument, non uno schema dei campi CSD.

```properties
Static_Fields=LogicalID
SFP_LogicalID=SyncCaptureDocumentType\\ApplicationArea\\Sender\\LogicalID
SFV_LogicalID=<DOCBITS_LOGICAL_ID>

Index_Fields=supplier_id,invoice_id,invoice_date,currency,total_amount
IF_COMMON_PATH=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField
IF_Elements=name,value
IFP_name=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Name
IFP_value=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Value
IF_supplier_id=SupplierID
IF_invoice_id=InvoiceNumber
IF_invoice_date=InvoiceDate
IF_currency=Currency
IF_total_amount=TotalAmount
```

### Concordare i campi di destinazione

Registrare fonte DocBits, alias/colonna in uscita, XPath o campo API esatto di destinazione, tipo, obbligatorietà e trasformazione. Verificare il pacchetto ION approvato. Ad esempio:

| Fonte DocBits | Alias illustrativo | Significato da confermare nel destinatario |
| --- | --- | --- |
| supplier_id | SupplierID | Fornitore esistente nella società destinataria |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Identità della fattura e formato data |
| currency / total_amount | Currency / TotalAmount | Valuta e significato dell’importo |
| purchase_order | PurchaseOrder | Riferimento completo all’ordine |
| Righe fiscali e contabili | Colonne concordate | Codice/paese/base/importo fiscale, conti e dimensioni |

Per le righe usare Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ e `TN_<table>_TC_<column>`. La trasformazione destinataria determina i nomi; gli alias contabili M3 non sono automaticamente campi CSD. La guida BOD descrive tabelle e righe contabili.

L’estratto non definisce l’intera fattura né tutte le imposte/righe e non è una configurazione cliente CSD pronta. Logical ID, società, credenziali e versioni devono corrispondere all’ambiente previsto.

## Verificare l’output effettivo

Esportare fatture autorizzate fuori produzione con ordine, senza ordine se necessario e con più righe fiscali se supportate. Confrontare DocBits, XML in uscita, trasformazioni e record ERP o rifiuto. Controllare IDM se usato. Cercare record esistenti prima di riprovare. Conservare identificativi reali e mapping clienti in registri protetti; condividere esempi neutri.

Per convenzioni e collaudo consultare: [Esempio di mapping LN](ln/example-export-ln/README.md) · [Guida mapping BOD](creating-a-bod-mapping-file.md) · [Checklist](integration-checklist.md).

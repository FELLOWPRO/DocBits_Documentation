# Exportmappings voor Infor LN en CSD

Gebruik deze handleiding om de mapping zelf te controleren. Kies eerst de LN-factuur-API of de afgesproken ION/BOD-route. De voorbeelden zijn onvolledige structuurfragmenten, geen uploadbare configuraties.

## Mapping voor de LN-factuur-API

De API gebruikt ExternalInvoiceRegistration. Elk veld moet in de sectielijst staan én een mapping hebben. SF_ levert een vaste waarde; HF_ leest een DocBits-kopveld. ITF_, IRF_ en ICF_ mappen belasting-, ontvangst- en kostenregels. TF_ verwijst naar de voorbereide regelgegevens.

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

Controleer financieel bedrijf, leverancier, belastingcode/land/grondslag/bedrag, volledige bestel-/ontvangstverwijzingen, rekeningen en dimensies. Bevestig netto/bruto en creditnota’s. Kopieer bedrijfswaarden en bedragkeuzes niet zonder controle uit een andere implementatie.

Oude archieven kunnen TaxSummaryFields/TSF_ bevatten. De beschreven route gebruikt InvoiceTaxFields/ITF_: behandel het oude bestand als migratiebron en controleer de belastingpayload. Een zichtbaar veld of HF_ buiten HeaderFields bewijst geen verzending.

## CSD en LN via ION/BOD

De DocBits-BOD-mapping en de ontvangende ION-transformatie zijn apart. DocBits verstuurt Sync.CaptureDocument; de afgesproken transformatie maakt het bericht dat het ERP accepteert. Bevestig de SupplierInvoice-route voor CSD met de Infor-beheerder. De aliassen hieronder zijn CaptureDocument-voorbeelden, geen CSD-veldschema.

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

### De ontvangende velden afspreken

Leg DocBits-bron, uitgaande alias/tabelkolom, exacte ontvangende XPath of API-veld, type, verplichting en transformatie vast. Controleer het goedgekeurde ION-pakket. Bijvoorbeeld:

| DocBits-bron | Voorbeeldalias | Te bevestigen betekenis in het doel |
| --- | --- | --- |
| supplier_id | SupplierID | Bestaande leverancier in het doelbedrijf |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Factuuridentiteit en datumformaat |
| currency / total_amount | Currency / TotalAmount | Valuta en betekenis van het bedrag |
| purchase_order | PurchaseOrder | Volledige bestelverwijzing |
| Belasting- en boekingsregels | Afgesproken kolommen | Belastingcode/land/grondslag/bedrag, rekeningen en dimensies |

Gebruik voor regels Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ en `TN_<table>_TC_<column>`. De ontvangende transformatie bepaalt de namen; M3-boekingsaliassen zijn niet automatisch CSD-velden. De BOD-handleiding beschrijft tabellen en boekingsregels.

Het fragment definieert geen volledige factuur of belasting-/regelmapping en is geen gebruiksklare CSD-klantconfiguratie. Logical ID, bedrijf, inloggegevens en versies moeten bij de bedoelde omgeving horen.

## De werkelijke uitvoer controleren

Exporteer geautoriseerde facturen buiten productie met bestelling, zonder bestelling indien nodig en met meerdere belastingregels waar ondersteund. Vergelijk DocBits, uitgaand XML, transformaties en ERP-record of weigering. Controleer IDM indien gebruikt. Zoek vóór herhaling naar bestaande records. Bewaar echte nummers en klantmappings in beschermde dossiers; deel neutrale voorbeelden.

Zie voor veldconventies en acceptatie: [LN-mappingvoorbeeld](ln/example-export-ln/README.md) · [BOD-mappinghandleiding](creating-a-bod-mapping-file.md) · [Integratiechecklist](integration-checklist.md).

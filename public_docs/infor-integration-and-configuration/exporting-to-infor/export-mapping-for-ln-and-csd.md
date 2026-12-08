# Mapowania eksportu dla Infor LN i CSD

Ta instrukcja opisuje kontrolę samego mapowania. Najpierw wybierz API faktur LN albo uzgodniony przepływ ION/BOD. Przykłady to niepełne fragmenty struktury, nie konfiguracje gotowe do wgrania.

## Mapowanie API faktur LN

API korzysta z ExternalInvoiceRegistration. Pole musi być na liście sekcji i mieć przypisanie. SF_ daje stałą wartość; HF_ czyta nagłówek DocBits. ITF_, IRF_ i ICF_ mapują podatki, przyjęcia i koszty. TF_ oznacza dane przygotowanej pozycji.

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

Sprawdź firmę finansową, dostawcę, kod/kraj/podstawę/kwotę podatku, pełne referencje zamówienia/przyjęcia, konta i wymiary. Uzgodnij netto/brutto oraz korekty. Nie kopiuj firm ani źródeł kwot z innej implementacji bez sprawdzenia.

Stare archiwa mogą zawierać TaxSummaryFields/TSF_. Opisana ścieżka używa InvoiceTaxFields/ITF_: potraktuj stary plik jako źródło migracji i sprawdź payload podatkowy. Widoczne pole lub wpis HF_ poza HeaderFields nie potwierdza wysłania.

## CSD i LN przez ION/BOD

Mapowanie BOD DocBits i transformacja odbiorcza ION są osobne. DocBits wysyła Sync.CaptureDocument; uzgodniona transformacja tworzy komunikat akceptowany przez ERP. Potwierdź ścieżkę SupplierInvoice CSD z administratorem Infor. Aliasy poniżej są przykładami CaptureDocument, nie schematem pól CSD.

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

### Uzgodnienie pól docelowych

Zapisz źródło DocBits, alias/kolumnę wyjściową, dokładny docelowy XPath lub pole API, typ, wymagalność i transformację. Sprawdź zatwierdzony pakiet ION. Na przykład:

| Źródło DocBits | Przykładowy alias | Znaczenie do potwierdzenia w celu |
| --- | --- | --- |
| supplier_id | SupplierID | Istniejący dostawca w firmie docelowej |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Identyfikacja faktury i format daty |
| currency / total_amount | Currency / TotalAmount | Waluta i znaczenie kwoty |
| purchase_order | PurchaseOrder | Pełna referencja zamówienia |
| Wiersze podatkowe i księgowe | Uzgodnione kolumny | Kod/kraj/podstawa/kwota podatku, konta i wymiary |

Dla pozycji użyj Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ i `TN_<table>_TC_<column>`. Transformacja odbiorcza wyznacza nazwy; aliasy księgowe M3 nie są automatycznie polami CSD. Instrukcja BOD opisuje tabele i wiersze księgowe.

Fragment nie definiuje pełnej faktury ani wszystkich podatków/pozycji i nie jest gotową konfiguracją klienta CSD. Logical ID, firma, dane uwierzytelniające i wersje muszą pasować do środowiska.

## Sprawdzenie rzeczywistego wyjścia

Eksportuj autoryzowane faktury poza produkcją z zamówieniem, bez zamówienia jeśli potrzeba i z wieloma wierszami podatku, jeśli obsługiwane. Porównaj DocBits, XML, transformacje i rekord lub odrzucenie ERP. Sprawdź używane IDM. Przed ponowieniem szukaj istniejących rekordów. Prawdziwe identyfikatory i mapowania klientów przechowuj w chronionych rejestrach; udostępniaj neutralne przykłady.

Konwencje pól i odbiór opisują: [Przykład mapowania LN](ln/example-export-ln/README.md) · [Instrukcja mapowania BOD](creating-a-bod-mapping-file.md) · [Lista kontrolna](integration-checklist.md).

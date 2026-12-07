# Mapowanie XRechnung w DocBits

Ta strona pokazuje, które elementy XRechnung DocBits odczytuje do których pól DocBits w konfiguracji standardowej. Skorzystaj z niej, aby sprawdzić, dlaczego wartość brakuje lub jest błędna na fakturze XRechnung, oraz aby zdecydować, czy trzeba zmienić mapowanie. Samą administrację E-Doc (Transformation, Preview, Extraction Paths) opisuje [Konfiguracja XRechnung](../configuration.md).

**Gdzie to znaleźć:** **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc**, a następnie otwórz format XRECHNUNG swojej wersji w sekcji **Niemcy**. Mapowanie znajduje się w kroku **Extraction Paths**: po lewej stronie jest identyfikator pola DocBits, po prawej ścieżka w przekształconym XML.

## Jak działa mapowanie

XRechnung występuje w dwóch składniach XML: **CII** (Cross Industry Invoice) i **UBL** (Universal Business Language). DocBits obsługuje obie dla wszystkich wymienionych wersji (zob. [przewodnik: Niemcy](../../supported-electronic-documents/germany.md)). Standardowa Transformation zamienia przychodzący XML na strukturę, którą odczytują Extraction Paths. Po ekstrakcji wartości przechodzą walidację, a następnie trafiają do eksportu do ERP (na przykład Infor ERP / SAP).

* **Typy dokumentów:** Faktura i nota kredytowa korzystają z tego samego mapowania; jak DocBits je rozróżnia, opisano poniżej.
* **Identyfikatory pól:** Nazwy pól w tabelach to identyfikatory pól DocBits z konfiguracji standardowej. Jeśli zmieniono nazwy pól lub dodano pola, sprawdź identyfikatory w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → Pola**.
* **Brak na liście oznacza brak wypełnienia:** Pola DocBits, które nie występują w poniższych tabelach (na przykład `due_date`, `charges`, `payment_method` lub pola niestandardowe), nie są wypełniane z XRechnung w konfiguracji standardowej. Możesz je dodać w wersji roboczej Extraction Paths.

## Jak rozróżniane są faktura i nota kredytowa

DocBits nie odczytuje `invoice_type` zwykłym wyszukaniem ścieżki. Domyślna Transformation zastępuje numeryczny kod UN/CEFACT 1001 w elemencie źródłowym `TypeCode` czytelną etykietą:

| Źródłowy `TypeCode` | Znaczenie UNCL 1001 | DocBits `invoice_type` |
|---|---|---|
| `381` | Nota kredytowa | **Credit Note** |
| `261` | Samowystawiona nota kredytowa | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, dowolna inna wartość | Faktura / nota debetowa / proforma / itp. | **Invoice** |

Podstawienie zachodzi w:

- **Wariant CII**: `<ram:ExchangedDocument><ram:TypeCode>`
- **Wariant UBL**: `<cbc:InvoiceTypeCode>` (profil faktury) lub `<cbc:CreditNoteTypeCode>` (profil noty kredytowej)

`invoice_sub_type` nie jest ustawiany dla XRechnung. Informacje o zachowaniu podtypu znajdziesz w [Przeglądzie ZUGFeRD](../../zugferd/README.md).

## Mapowanie CII: pola nagłówka

| Pole DocBits | Element XRechnung CII | Opis |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Numer identyfikacyjny dostawcy. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Nazwa dostawcy. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Pierwszy wiersz adresu dostawcy. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Numer identyfikacji podatkowej dostawcy. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Numer identyfikacyjny firmy. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Nazwa firmy. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Pierwszy wiersz adresu firmy. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Kod pocztowy firmy. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Numer VAT firmy. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Numer identyfikacyjny faktury. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Data wystawienia faktury. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Data faktycznej dostawy. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | Numer IBAN dostawcy. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Opis warunków płatności. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Odwołanie do zamówienia zakupu. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Waluta użyta na fakturze. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Kwota netto przed podatkiem. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Kwota podatku. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Zastosowana stawka VAT. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Kwota netto przed podatkiem. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Kwota podatku. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Zastosowana stawka VAT. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Łączna kwota netto przed podatkiem. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Łączna kwota podatku. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Łączna kwota faktury. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Numer identyfikacyjny nabywcy. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Nazwa nabywcy. |

## Mapowanie CII: pozycje faktury

Pola pozycji wypełniają kolumny tabeli faktury.

| Pole DocBits | Element XRechnung CII | Opis |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Numer pozycji w fakturze. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Odwołanie do zamówienia zakupu. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Numer towaru nadany przez sprzedawcę. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Globalny numer towaru nadany przez dostawcę. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Opis towaru. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Zafakturowana ilość towarów. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Jednostka miary ilości. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Cena jednostkowa towaru. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Stawka VAT zastosowana do pozycji. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Łączna kwota pozycji. |

## Mapowanie UBL

Warianty UBL XRechnung są obsługiwane dla podglądu, ekstrakcji pól i transformacji (zob. strony wersji w [przewodniku: Niemcy](../../supported-electronic-documents/germany.md)). Ich elementy różnią się od powyższych elementów CII (na przykład `cac:AccountingSupplierParty` zamiast `ram:SellerTradeParty`). Mapowanie pole po polu dla UBL jest częścią Extraction Paths każdego formatu UBL w E-Doc; otwórz je tam, aby zobaczyć dokładne ścieżki dla swojej wersji.

## Faktycznie używane reguły i aktywacja

Jeśli elektroniczna nota kredytowa jest wyświetlana jako Invoice, skorzystaj z [przewodnika rozwiązywania problemów z klasyfikacją](../../credit-note-recognized-as-invoice.md). Opisuje on faktycznie używane źródło niestandardowe lub domyślne, kody typów, Extraction Paths i bezpieczną aktywację. Zmiany są najpierw zapisywane jako wersja robocza; przetestuj ją na reprezentatywnym dokumencie i aktywuj znacznikiem wyboru.

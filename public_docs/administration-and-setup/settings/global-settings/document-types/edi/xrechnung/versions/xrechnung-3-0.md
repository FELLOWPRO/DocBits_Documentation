# Mapowanie pól XRechnung CII

## Przegląd

Ta strona opisuje przepływ mapowania pól dla XRechnung w składni CII (Cross Industry Invoice): od XML CII do pól DocBits oraz od pól DocBits do eksportu faktury dostawcy do Infor (`SyncSupplierInvoice` BOD, standardowy komunikat biznesowy Infor). Mapowanie jest takie samo dla wszystkich poniższych wersji; różni się tylko URN klasyfikacji.

| Wersja XRechnung | URN klasyfikacji |
| :--- | :--- |
| 1.2 | `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_1.2` |
| 2.1 | `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_2.1` |
| 3.0 | `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0` |
| 3.0.1 | `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0.1` |
| 3.0.2 | `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0.2` |

Nazwy w sekcji 2 (na przykład `supplier_vat`) to nazwy pól ekstrakcji; nazwy w sekcji 3 (na przykład `VENDOR_ID`) należą do eksportu. To dwa różne zestawy nazw dla dwóch kroków.

## 1. Struktura XML CII

XRechnung CII wykorzystuje format faktury międzybranżowej UN/CEFACT z następującymi przestrzeniami nazw:

| Prefix | Namespace | Purpose |
| :--- | :--- | :--- |
| `rsm` | `urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100` | Root container |
| `ram` | `urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100` | Business entities |
| `qdt` | `urn:un:unece:uncefact:data:standard:QualifiedDataType:100` | Qualified types |
| `udt` | `urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100` | Unqualified types |

## 2. XML CII → wyodrębnianie pól DocBits

### Pola nagłówka

| CII XML Path | DocBits Field | Data Type |
| :--- | :--- | :--- |
| `ExchangedDocument/ID` | `invoice_id` | String |
| `ExchangedDocument/TypeCode` | `invoice_type` | String |
| `ExchangedDocument/IssueDateTime/DateTimeString` | `invoice_date` | Date (YYYYMMDD) |
| `ApplicableHeaderTradeAgreement/BuyerReference` | `buyer_reference` | String |
| `BuyerOrderReferencedDocument/IssuerAssignedID` | `purchase_order` | String |
| `ActualDeliverySupplyChainEvent/.../DateTimeString` | `ship_date` | Date |
| `SpecifiedTradePaymentTerms/DueDateDateTime/DateTimeString` | `due_date` | Date |
| `ApplicableHeaderTradeSettlement/InvoiceCurrencyCode` | `currency` | String |

### Klasyfikacja typu dokumentu

TRANSFORMATION XSLT zastępuje numeryczną wartość `TypeCode` przyjazną etykietą, zanim trafi ona do `invoice_type`:

| Kod UNCL 1001 | Znaczenie | DocBits `invoice_type` |
| :--- | :--- | :--- |
| `381` / `261` | Nota kredytowa / Samowystawiona nota kredytowa | **Credit Note** |
| Dowolny inny kod (`380`, `383`, `384`, `386`, `389`, `325`, …) | Faktura / debet / proforma / itp. | **Invoice** |

### Pola dostawcy

| CII XML Path | DocBits Field |
| :--- | :--- |
| `SellerTradeParty/ID` | `supplier_id` |
| `SellerTradeParty/Name` | `supplier_name` |
| `SellerTradeParty/PostalTradeAddress/LineOne` | `supplier_address` |
| `SellerTradeParty/PostalTradeAddress/CityName` | `supplier_city` |
| `SellerTradeParty/PostalTradeAddress/PostcodeCode` | `supplier_postal_code` |
| `SellerTradeParty/PostalTradeAddress/CountryID` | `supplier_country` |
| `SellerTradeParty/SpecifiedTaxRegistration/ID` | `supplier_vat` |
| `PayeePartyCreditorFinancialAccount/IBANID` | `iban` |
| `PayeeSpecifiedCreditorFinancialInstitution/BICID` | `bic` |

### Pola klienta

| CII XML Path | DocBits Field |
| :--- | :--- |
| `BuyerTradeParty/ID` | `customer_id` |
| `BuyerTradeParty/Name` | `customer_name` |
| `BuyerTradeParty/PostalTradeAddress/LineOne` | `customer_address` |
| `BuyerTradeParty/SpecifiedTaxRegistration/ID` | `customer_vat` |

### Pola kwot

| CII XML Path | DocBits Field |
| :--- | :--- |
| `SpecifiedTradeSettlementHeaderMonetarySummation/TaxBasisTotalAmount` | `net_amount` |
| `SpecifiedTradeSettlementHeaderMonetarySummation/TaxTotalAmount` | `tax_amount` |
| `SpecifiedTradeSettlementHeaderMonetarySummation/GrandTotalAmount` | `total_amount` |
| `ApplicableTradeTax/RateApplicablePercent` | `tax_rate` |
| `ApplicableTradeTax/BasisAmount` | `taxable_amount` |

### Pola pozycji

| CII XML Path | DocBits Table Column |
| :--- | :--- |
| `AssociatedDocumentLineDocument/LineID` | `POSITION` |
| `SpecifiedTradeProduct/GlobalID` | `ITEM_NUMBER` |
| `SpecifiedTradeProduct/Name` | `DESCRIPTION` |
| `SpecifiedTradeProduct/SellerAssignedID` | `SELLER_ITEM_ID` |
| `SpecifiedTradeProduct/BuyerAssignedID` | `BUYER_ITEM_ID` |
| `SpecifiedLineTradeDelivery/BilledQuantity` | `QUANTITY` |
| `BilledQuantity/@unitCode` | `UNIT` |
| `NetPriceProductTradePrice/ChargeAmount` | `UNIT_PRICE` |
| `SpecifiedTradeSettlementLineMonetarySummation/LineTotalAmount` | `TOTAL_AMOUNT` |
| `ApplicableTradeTax/RateApplicablePercent` | `VAT_RATE` |
| `ApplicableTradeTax/CategoryCode` | `VAT_CATEGORY` |

## 3. DocBits → eksport BOD do Infor (SyncSupplierInvoice)

### Mapowanie nagłówka

| DocBits Field | BOD XML Path |
| :--- | :--- |
| `INVOICE_NUMBER` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/DocumentID/ID` |
| `INVOICE_DATE` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/DocumentDateTime` |
| `VENDOR_ID` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/SupplierParty/PartyIDs/ID` |
| `VENDOR_NAME` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/SupplierParty/Name` |
| `TOTAL_AMOUNT` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/TotalAmount` |
| `NET_AMOUNT` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/ExtendedBaseAmount` |
| `TAX_AMOUNT` | (Calculated from ExtendedAmount - ExtendedBaseAmount) |
| `CURRENCY` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/CurrencyExchangeRate/SourceCurrencyCode` |
| `PAYMENT_TERMS` | `DataArea/SupplierInvoice/SupplierInvoiceHeader/PaymentTerm/Term/Description` |
| `PURCHASE_ORDER` | `UserArea/Property/NameValue[@name='PONumber']` |

### Mapowanie pozycji

| DocBits Column | BOD XML Path |
| :--- | :--- |
| `POSITION` | `SupplierInvoiceDetail/LineNumber` |
| `ITEM_NUMBER` | `SupplierInvoiceDetail/Item/ItemID/ID` |
| `DESCRIPTION` | `SupplierInvoiceDetail/Item/Description` |
| `QUANTITY` | `SupplierInvoiceDetail/InvoicedQuantity` |
| `UNIT` | `SupplierInvoiceDetail/InvoicedQuantity/@unitCode` |
| `UNIT_PRICE` | `SupplierInvoiceDetail/UnitPrice/Amount` |
| `TOTAL_AMOUNT` | `SupplierInvoiceDetail/ExtendedAmount` |

**Powiązane instrukcje** · [Przegląd XRechnung](../README.md)

# Mapping van XRechnung in DocBits

Deze pagina toont welke XRechnung-elementen DocBits in de standaardconfiguratie in welke DocBits-velden inleest. Gebruik haar om na te gaan waarom een waarde op een XRechnung-factuur ontbreekt of onjuist is, en om te beslissen of u de mapping moet wijzigen. Voor het E-Doc-beheer zelf (Transformation, Preview, Extraction Paths) zie [XRechnung-configuratie](../configuration.md).

**Waar vindt u het:** **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc**, open daarna het XRECHNUNG-formaat van uw versie onder **Duitsland**. De stap **Extraction Paths** bevat deze mapping: links staat de DocBits-veld-ID, rechts het pad in de getransformeerde XML.

## Hoe de mapping werkt

XRechnung bestaat in twee XML-syntaxissen: **CII** (Cross Industry Invoice) en **UBL** (Universal Business Language). DocBits ondersteunt beide voor alle vermelde versies (zie de [gids voor Duitsland](../../supported-electronic-documents/germany.md)). De standaard Transformation zet de binnenkomende XML om in een structuur die de Extraction Paths lezen. Na de extractie doorlopen de waarden de validatie en gaan ze vandaar naar uw ERP-export (bijvoorbeeld Infor ERP / SAP).

* **Documenttypen:** factuur en creditnota gebruiken dezelfde mapping; hieronder staat hoe DocBits ze onderscheidt.
* **Veld-ID's:** de veldnamen in de tabellen zijn de DocBits-veld-ID's van de standaardconfiguratie. Als u velden hebt hernoemd of toegevoegd, controleer de ID's dan onder **Instellingen → Documentverwerking → Documenttypen → Invoice → Fields**.
* **Niet vermeld betekent niet gevuld:** DocBits-velden die niet in de onderstaande tabellen voorkomen (bijvoorbeeld `due_date`, `charges`, `payment_method` of de aangepaste velden) worden in de standaardconfiguratie niet uit XRechnung gevuld. U kunt ze toevoegen in een concept van de Extraction Paths.

## Hoe factuur en creditnota worden onderscheiden

DocBits leest `invoice_type` niet met een eenvoudige padopzoeking. De standaard Transformation vervangt de numerieke UN/CEFACT 1001-code in het bronelement `TypeCode` door een leesbaar label:

| Bron-`TypeCode` | Betekenis UNCL 1001 | DocBits `invoice_type` |
|---|---|---|
| `381` | Creditnota | **Credit Note** |
| `261` | Creditnota op eigen facturering (self-billed) | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, elke andere waarde | Factuur / debetnota / proforma / enz. | **Invoice** |

De vervanging gebeurt bij:

- **CII-variant**: `<ram:ExchangedDocument><ram:TypeCode>`
- **UBL-variant**: `<cbc:InvoiceTypeCode>` (factuurprofiel) of `<cbc:CreditNoteTypeCode>` (creditnotaprofiel)

`invoice_sub_type` wordt voor XRechnung niet ingesteld. Voor het gedrag van subtypen zie het [ZUGFeRD-overzicht](../../zugferd/README.md).

## CII-mapping: kopvelden

| DocBits-veld | XRechnung CII-element | Beschrijving |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Identificatienummer van de leverancier. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Naam van de leverancier. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Eerste adresregel van de leverancier. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Belastingnummer van de leverancier. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Identificatienummer van het bedrijf. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Naam van het bedrijf. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Eerste adresregel van het bedrijf. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Postcode van het bedrijf. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Btw-nummer van het bedrijf. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Identificatienummer van de factuur. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Datum waarop de factuur is uitgegeven. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Datum van de daadwerkelijke levering. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN van de leverancier. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Omschrijving van de betalingsvoorwaarden. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Verwijzing naar de inkooporder. |
| `currency` | `<ram:InvoiceCurrencyCode>` | In de factuur gebruikte valuta. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Nettobedrag vóór belasting. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Belastingbedrag. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Toegepast btw-tarief. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Nettobedrag vóór belasting. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Belastingbedrag. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Toegepast btw-tarief. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Totaal nettobedrag vóór belasting. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Totaal belastingbedrag. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Totaalbedrag van de factuur. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Identificatienummer van de koper. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Naam van de koper. |

## CII-mapping: factuurregels

De regelvelden vullen de kolommen van de factuurtabel.

| DocBits-veld | XRechnung CII-element | Beschrijving |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Regelpositienummer in de factuur. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Verwijzing naar de inkooporder. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Door de verkoper toegekend artikelnummer. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Door de leverancier toegekend globaal artikelnummer. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Omschrijving van het artikel. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Gefactureerde hoeveelheid. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Maateenheid van de hoeveelheid. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Eenheidsprijs van het artikel. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Op de regel toegepast btw-tarief. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Totaalbedrag van de factuurregel. |

## UBL-mapping

De UBL-varianten van XRechnung worden ondersteund voor voorvertoning, veldextractie en transformatie (zie de versiepagina's in de [gids voor Duitsland](../../supported-electronic-documents/germany.md)). Hun elementen verschillen van de CII-elementen hierboven (bijvoorbeeld `cac:AccountingSupplierParty` in plaats van `ram:SellerTradeParty`). De veld-voor-veldmapping van UBL maakt deel uit van de Extraction Paths van elk UBL-formaat in E-Doc; open ze daar om de exacte paden voor uw versie te zien.

## Effectieve regels en activering

Als een elektronische creditnota als factuur (Invoice) verschijnt, volg dan de [gids voor het oplossen van classificatieproblemen](../../credit-note-recognized-as-invoice.md). Die behandelt de effectief gebruikte aangepaste/standaardbron, typecodes, Extraction Paths en veilig activeren. Wijzigingen worden eerst als concept opgeslagen; test het concept met een representatief document en activeer het met het vinkje.

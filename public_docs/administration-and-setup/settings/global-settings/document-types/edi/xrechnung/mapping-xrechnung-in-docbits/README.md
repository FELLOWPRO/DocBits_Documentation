# Zuordnung von XRechnung in DocBits

Diese Seite zeigt, welche XRechnung-Elemente DocBits in der Standardkonfiguration in welche DocBits-Felder einliest. Nutzen Sie sie, um zu prüfen, warum ein Wert in einer XRechnung-Rechnung fehlt oder falsch ist, und um zu entscheiden, ob Sie die Zuordnung ändern müssen. Die E-Doc-Administration selbst (Transformation, Preview, Extraction Paths) beschreibt die [XRechnung-Konfiguration](../configuration.md).

**Wo Sie es finden:** **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc**, öffnen Sie dann unter **Germany** das XRECHNUNG-Format Ihrer Version. Der Schritt **Extraction Paths** enthält diese Zuordnung: Links steht die DocBits-Feld-ID, rechts der Pfad im transformierten XML.

## So funktioniert die Zuordnung

XRechnung gibt es in zwei XML-Syntaxen: **CII** (Cross Industry Invoice) und **UBL** (Universal Business Language). DocBits unterstützt beide für alle aufgeführten Versionen (siehe die [Anleitung Deutschland](../../supported-electronic-documents/germany.md)). Die Standard-Transformation wandelt das eingehende XML in eine Struktur um, die die Extraction Paths lesen. Nach der Extraktion durchlaufen die Werte die Validierung und gelangen von dort in Ihren ERP-Export (zum Beispiel Infor ERP / SAP).

* **Dokumenttypen:** Rechnung und Gutschrift verwenden dieselbe Zuordnung; wie DocBits sie unterscheidet, steht weiter unten.
* **Feld-IDs:** Die Feldnamen in den Tabellen sind die DocBits-Feld-IDs der Standardkonfiguration. Wenn Sie Felder umbenannt oder ergänzt haben, prüfen Sie die IDs unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → Felder**.
* **Nicht aufgeführt heißt nicht gefüllt:** DocBits-Felder, die in den folgenden Tabellen nicht vorkommen (zum Beispiel `due_date`, `charges`, `payment_method` oder die benutzerdefinierten Felder), werden in der Standardkonfiguration nicht aus XRechnung gefüllt. Sie können sie in einem Entwurf der Extraction Paths ergänzen.

## So werden Rechnung und Gutschrift unterschieden

DocBits liest `invoice_type` nicht per einfacher Pfadabfrage. Die Standard-Transformation ersetzt den numerischen UN/CEFACT-1001-Code im Quellelement `TypeCode` durch eine sprechende Bezeichnung:

| Quell-`TypeCode` | UNCL-1001-Bedeutung | DocBits `invoice_type` |
|---|---|---|
| `381` | Gutschrift | **Credit Note** |
| `261` | Selbst ausgestellte Gutschrift | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, jeder andere Wert | Rechnung / Lastschrift / Proforma / usw. | **Invoice** |

Die Ersetzung erfolgt in:

- **CII-Variante**: `<ram:ExchangedDocument><ram:TypeCode>`
- **UBL-Variante**: `<cbc:InvoiceTypeCode>` (Rechnungsprofil) oder `<cbc:CreditNoteTypeCode>` (Gutschriftsprofil)

`invoice_sub_type` wird für XRechnung nicht gesetzt. Zum Verhalten des Untertyps siehe die [ZUGFeRD-Übersicht](../../zugferd/README.md).

## CII-Zuordnung: Kopffelder

| DocBits-Feld | XRechnung-CII-Element | Beschreibung |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Identifikationsnummer des Lieferanten. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Name des Lieferanten. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Adresszeile 1 des Lieferanten. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Steueridentifikationsnummer des Lieferanten. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Identifikationsnummer des Unternehmens. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Name des Unternehmens. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Adresszeile 1 des Unternehmens. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Postleitzahl des Unternehmens. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Umsatzsteuernummer des Unternehmens. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Rechnungsidentifikationsnummer. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Datum, an dem die Rechnung ausgestellt wurde. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Datum der tatsächlichen Lieferung. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN des Lieferanten. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Beschreibung der Zahlungsbedingungen. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Referenz auf die Bestellung. |
| `currency` | `<ram:InvoiceCurrencyCode>` | In der Rechnung verwendete Währung. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Nettobetrag vor Steuern. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Steuerbetrag. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Angewendeter Mehrwertsteuersatz. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Nettobetrag vor Steuern. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Steuerbetrag. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Angewendeter Mehrwertsteuersatz. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Gesamtnettobetrag vor Steuern. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Gesamtsteuerbetrag. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Gesamtrechnungsbetrag. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Identifikationsnummer des Käufers. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Name des Käufers. |

## CII-Zuordnung: Rechnungspositionen

Die Positionsfelder füllen die Spalten der Rechnungstabelle.

| DocBits-Feld | XRechnung-CII-Element | Beschreibung |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Positionsnummer der Zeile in der Rechnung. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Bestellreferenz. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Vom Verkäufer zugewiesene Artikelnummer. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Vom Lieferanten zugewiesene globale Artikelnummer. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Beschreibung des Artikels. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Menge der abgerechneten Artikel. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Maßeinheit für die Menge. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Einheitspreis des Artikels. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Auf die Position angewendeter Mehrwertsteuersatz. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Gesamtbetrag für die Position. |

## UBL-Zuordnung

Die UBL-Varianten von XRechnung werden für Vorschau, Feldextraktion und Transformation unterstützt (siehe die Versionsseiten in der [Anleitung Deutschland](../../supported-electronic-documents/germany.md)). Ihre Elemente unterscheiden sich von den CII-Elementen oben (zum Beispiel `cac:AccountingSupplierParty` statt `ram:SellerTradeParty`). Die feldweise UBL-Zuordnung gehört zu den Extraction Paths des jeweiligen UBL-Formats in E-Doc; öffnen Sie sie dort, um die genauen Pfade für Ihre Version zu sehen.

## Verwendete Regeln und Aktivierung

Wenn eine elektronische Gutschrift als Invoice erscheint, folgen Sie der [Anleitung zur Fehlerbehebung bei der Klassifizierung](../../credit-note-recognized-as-invoice.md). Sie behandelt die tatsächlich verwendete Custom- oder Default-Quelle, die Typcodes, die Extraction Paths und die sichere Aktivierung. Änderungen werden zunächst als Entwurf gespeichert; testen Sie den Entwurf mit einem repräsentativen Dokument und aktivieren Sie ihn mit dem Häkchen.

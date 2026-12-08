# Export-Mappings für Infor LN und CSD

Diese Anleitung beschreibt die Prüfung des eigentlichen Mappings. Wählen Sie zuerst LN-Rechnungs-API oder vereinbarten ION/BOD-Weg. Die folgenden Beispiele sind unvollständige Strukturauszüge und keine hochladbaren Konfigurationsdateien.

## Mapping der LN-Rechnungs-API

Die API verwendet ExternalInvoiceRegistration. Jedes Feld benötigt sowohl einen Eintrag in der jeweiligen Feldliste als auch eine Zuordnung. SF_ liefert einen festen Wert; HF_ liest ein DocBits-Kopffeld. ITF_, IRF_ und ICF_ ordnen Steuer-, Wareneingangs- und Kostenzeilen zu. TF_ bezeichnet Daten der jeweils vorbereiteten Zeile.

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

Prüfen Sie finanzielle Firma und Lieferantenkennung, Steuerland/-code/-basis/-betrag, vollständige Bestell-/Wareneingangsreferenzen, Konten und Dimensionen. Klären Sie je Zielfeld, ob Netto- oder Bruttowerte erwartet werden und wie Gutschriften abzubilden sind. Übernehmen Sie Firmenwerte und Betragszuordnungen nicht ungeprüft aus einer anderen Implementierung.

Ältere Mapping-Archive können TaxSummaryFields/TSF_-Blöcke enthalten. Der hier beschriebene API-Weg verwendet InvoiceTaxFields/ITF_. Behandeln Sie alte Dateien als Ausgangspunkt einer Migration und prüfen Sie den erzeugten Steuer-Payload. Ein sichtbarer DocBits-Wert oder ein HF_-Eintrag ohne Aufnahme in HeaderFields belegt noch keine Übertragung.

## CSD und LN über ION/BOD

Das DocBits-BOD-Mapping und die empfangende ION-Transformation sind zwei getrennte Mappings. DocBits sendet Sync.CaptureDocument; die vereinbarte Transformation erzeugt die Nachricht des Ziel-ERP. Bestätigen Sie für den CSD-Rechnungseingang den passenden SupplierInvoice-Weg mit der Infor-Administration. Die Aliase im Auszug sind beispielhafte CaptureDocument-Feldnamen, kein CSD-Feldschema.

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

### Vertrag für die Zielfelder vereinbaren

Halten Sie DocBits-Quelle, ausgehenden Alias/Tabellenspalte, exakten Ziel-XPath oder API-Feldnamen, Datentyp, Pflichtstatus und Transformation fest. Prüfen Sie dies am tatsächlich freigegebenen ION-Paket. Zum Beispiel:

| DocBits-Quelle | Beispielhafter Alias | Zu bestätigende Bedeutung im Ziel |
| --- | --- | --- |
| supplier_id | SupplierID | Bestehender Vendor/Lieferant in der Zielfirma |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Rechnungsidentität und vereinbartes Datumsformat |
| currency / total_amount | Currency / TotalAmount | Währung und vereinbarte Betragsbedeutung |
| purchase_order | PurchaseOrder | Vollständige Bestellreferenz |
| Steuer- und Kontierungszeilen | Definierte Tabellenspalten | Steuercode/-land/-basis/-betrag, Konten und Dimensionen |

Für Positionsdaten verwenden Sie Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ und `TN_<table>_TC_<column>`. Die empfangende Transformation bestimmt die Spaltennamen. M3-Kontierungsaliase sind nicht automatisch CSD-Felder. Die BOD-Mapping-Anleitung beschreibt Tabellen und Kontierungszeilen.

Der Auszug definiert kein vollständiges Rechnungs-, Steuer- oder Positionsmapping und ist keine fertige CSD-Kundenkonfiguration. Logical ID, Firma, Zugangsdaten und freigegebene Transformationsversionen müssen zur vorgesehenen Umgebung gehören.

## Tatsächliche Ausgabe verifizieren

Exportieren Sie autorisierte Nichtproduktionsrechnungen mit Bestellung, bei Bedarf ohne Bestellung und gegebenenfalls mit mehreren Steuerzeilen. Vergleichen Sie DocBits-Werte, ausgehendes XML, jede Transformation und den ERP-Datensatz oder die Ablehnung. Prüfen Sie gegebenenfalls IDM-Referenzen. Suchen Sie vor einer Wiederholung nach einem bestehenden ERP-Datensatz. Reale Kennungen und Kundenmappings bleiben in geschützten Implementierungsunterlagen; teilen Sie ausschließlich neutrale Beispiele.

Feldkonventionen und Abnahmeprüfungen beschreiben: [LN-Mapping-Beispiel](ln/example-export-ln/README.md) · [BOD-Mapping-Anleitung](creating-a-bod-mapping-file.md) · [Integrationscheckliste](integration-checklist.md).

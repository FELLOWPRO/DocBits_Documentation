# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 ist das europäische E-Rechnungsformat, das im Peppol-Netzwerk verwendet wird. Es ist eine UBL-XML-Rechnung nach der europäischen Norm EN 16931. DocBits liest eine solche Rechnung direkt aus ihrem XML, extrahiert die Rechnungsdaten in die DocBits-Felder und erzeugt eine lesbare PDF-Vorschau, sodass keine Daten erfasst oder aus einem Scan erkannt werden müssen.

Auf dieser Seite sehen Sie, welche Peppol-Elemente DocBits liest und wo Sie sie anpassen können.

{% hint style="info" %}
DocBits verarbeitet die Peppol-Rechnungs**datei**. Der Empfang von Dateien aus dem Peppol-Netzwerk erfordert einen Access Point oder eine andere Möglichkeit, das XML an DocBits zu übergeben (zum Beispiel per E-Mail oder Upload); das ist eine separate Integration. Siehe die [International-Anleitung](../supported-electronic-documents/international.md).
{% endhint %}

## Wo Sie es finden

**Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Invoice → E-Doc**, öffnen Sie dann das Format **PEPPOL BIS 3.0** (aufgeführt unter International). Das Format hat die drei Schritte **Transformation**, **Extraction Paths** und **Preview**; wie sie zusammenwirken, steht unter [Elektronische Dokumente und EDI-Konfiguration](../README.md).

* Die Transformation dieses Formats und ihre XML-Zuordnung sind unter [Transformationsdatei und Zuordnung](transformation-file-and-mapping.md) dokumentiert, einschließlich eines Downloads der Standard-Transformationsdatei.
* Um einen Schritt zu ändern, erstellen Sie mit dem Stiftsymbol einen Entwurf, testen Sie ihn mit einem repräsentativen Dokument und aktivieren Sie ihn mit dem Häkchen.

## Was DocBits liest

Die Standardkonfiguration deckt diese Bereiche der Peppol-Rechnung ab:

| Bereich | UBL-Element | Inhalt |
| --- | --- | --- |
| Lieferant | `cac:AccountingSupplierParty` | Elektronische Adresse (`cbc:EndpointID`), Name, gesetzliche Registrierungsnummer (`cbc:CompanyID`), Straße, Ort und Postleitzahl |
| Käufer | `cac:AccountingCustomerParty` | Elektronische Adresse, Name, gesetzliche Registrierungsnummer, Straße, Ort und Postleitzahl |
| Rechnungsdetails | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Rechnungsnummer, Ausstellungsdatum, Fälligkeitsdatum und Rechnungstyp |
| Rechnungspositionen | `cac:InvoiceLine` | Positionsnummer, abgerechnete Menge, Positionsbetrag, Beschreibung, Artikelname, die Artikelnummer des Lieferanten, Preis je Einheit und Basismenge |
| Zahlungsanweisungen | `cac:PaymentMeans` | Code für die Zahlungsart (`cbc:PaymentMeansCode`) und Zahlungskennung (`cbc:PaymentID`) |
| Steuer | `cac:TaxTotal` | Gesamtsteuerbetrag und die Details je Steuerzwischensumme (`cac:TaxSubtotal`) |

Die Transformation ordnet jedes dieser Elemente einem strukturierten XML-Baum zu, den die Extraction Paths anschließend DocBits-Feldern und Tabellenspalten zuweisen. Die vollständige Elementliste finden Sie unter [Transformationsdatei und Zuordnung](transformation-file-and-mapping.md).

## Vorschau

DocBits erzeugt aus den importierten Feldern mit einem Standardlayout ein PDF, sodass Benutzer ein lesbares Dokument als Referenz haben. Das Layout ist im Schritt **Preview** des Formats definiert und kann dort angepasst werden.

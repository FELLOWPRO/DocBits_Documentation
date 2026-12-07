# ZUGFeRD + Swiss QR Code Feldzuordnung

## Überblick

Viele Schweizer Rechnungen sind PDFs, die sowohl ZUGFeRD-XML-Daten als auch einen Swiss QR Code enthalten. DocBits liest beide Quellen und führt sie zusammen, sodass Zahlungsangaben wie IBAN, Betrag und Zahlungsreferenz auch dann vollständig sind, wenn das XML ein Feld leer lässt. Die Werte aus dem XML werden nie überschrieben.

Auf dieser Seite sehen Sie, welche Quelle welches Feld füllt und was Sie prüfen sollten, wenn ein Zahlungsfeld fehlt oder aus der unerwarteten Quelle stammt.

## Voraussetzungen

* Aktivieren Sie **Einstellungen → Dokumentenverarbeitung → Modul → Bar-Code / QR-Code-Extraktion**. Ohne diese Einstellung liest DocBits den QR Code nicht und verwendet nur das ZUGFeRD-XML. Siehe [Bar-Code / QR-Code-Extraktion](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* Die Rechnung muss ein PDF mit eingebettetem ZUGFeRD-XML und einer Swiss QR Bill sein. Zum QR Code selbst siehe [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Wie es funktioniert

1. **ZUGFeRD-XML-Extraktion:** DocBits extrahiert zuerst die Felder aus dem eingebetteten ZUGFeRD-XML.
2. **Swiss-QR-Code-Erkennung:** Der Barcode-Dienst erkennt und parst den Swiss QR Code.
3. **Zusammenführung:** Leere Felder werden mit den Swiss-QR-Daten gefüllt. Felder, die bereits einen Wert haben, bleiben erhalten.
4. **Nachvollziehbarkeit:** Die vollständigen QR-Code-Daten werden mit dem Dokument in `qr_code_data` gespeichert, sodass Sie nachprüfen können, woher ein Wert stammt.

## Feldzuordnungstabelle

### Swiss QR Code → DocBits Feldzuordnung

| Swiss QR Feld | DocBits Feld | Beschreibung |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN des Gläubigers (z.B. CH9300762011...) |
| Betrag | `total_amount` | Zahlungsbetrag (z.B. 1234.56) |
| Währung | `currency` | Währungscode (CHF oder EUR) |
| Referenz | `payment_reference` / `esr_reference` | QR-Referenz oder ESR-Nummer |
| Creditor.Name | `supplier_name` | Firmenname des Lieferanten |
| Creditor.AddressLine1 | `supplier_address` | Straßenadresse |
| Creditor.PostalCode | `supplier_plz` | Postleitzahl |
| Creditor.City | `supplier_city` | Stadt |
| Creditor.Country | `supplier_country` | Ländercode (CH) |
| Debtor.Name | `company_name` | Firmenname des Empfängers |
| Debtor.AddressLine1 | `company_street` | Straßenadresse des Empfängers |
| Debtor.PostalCode | `company_plz` | Postleitzahl des Empfängers |
| Debtor.City | `company_city` | Stadt des Empfängers |

## Beispiel: Musterrechnung

### Eingabedokument

*   **PDF**: Rechnung mit eingebettetem ZUGFeRD 1.0 XML + Swiss QR Code Barcode

### Extrahierte Swiss-QR-Code-Daten

<details>

<summary>Extrahierte QR-Daten anzeigen (technisch)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Ergebnisse der Feldextraktion

Die Spalte **Methode** zeigt, wie der jeweilige Wert gewonnen wurde (siehe die Codes unten).

| Feld | Wert | Quelle | Methode |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Codes der Extraktionsmethoden

Für jedes extrahierte Feld wird festgehalten, wie sein Wert gewonnen wurde:

| Methodencode | Beschreibung |
| :--- | :--- |
| **ED** | Elektronisches Dokument: Der Wert stammt aus dem strukturierten XML (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | Der Wert stammt aus dem Swiss QR Code. |
| **OCR** | Der Wert wurde per Texterkennung von der gedruckten Seite gelesen. |
| **ML** | Der Wert wurde von der Machine-Learning-Extraktion gefunden. |

## Zusammenführungspriorität

1.  **ZUGFeRD XML** hat die höchste Priorität (strukturierte, zuverlässige Daten)
2.  **Swiss QR Code** füllt leere Felder (garantiert korrekt für Zahlungsdaten)
3.  **OCR/ML** wird für Felder verwendet, die nicht in elektronischen Quellen vorhanden sind

## Unterstützte Swiss-QR-Code-Varianten

*   Swiss QR Bill Format (ISO 20022)
*   QR-IBAN Format (beginnt mit 30, 31)
*   Standard IBAN Format
*   Mit/ohne strukturierte Referenz (QRR, SCOR)

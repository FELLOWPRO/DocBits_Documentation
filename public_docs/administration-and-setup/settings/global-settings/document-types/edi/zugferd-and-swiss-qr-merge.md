# ZUGFeRD + Swiss QR Code Veldtoewijzing

## Overzicht

Veel Zwitserse facturen zijn PDF's die zowel ZUGFeRD-XML-gegevens als een Swiss QR Code bevatten. DocBits leest beide bronnen en voegt ze samen, zodat betalingsgegevens zoals de IBAN, het bedrag en de betalingsreferentie compleet zijn, ook als de XML een veld leeg laat. De waarden uit de XML worden nooit overschreven.

Gebruik deze pagina om te begrijpen welke bron welk veld vult en wat u moet controleren als een betalingsveld ontbreekt of uit een onverwachte bron komt.

## Voorwaarden

* Schakel **Instellingen → Documentverwerking → Module → Bar-Code / QR Code Extraction** in. Zonder deze instelling leest DocBits de QR-code niet en wordt alleen de ZUGFeRD-XML gebruikt. Zie [Bar-Code / QR Code Extraction](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* De factuur moet een PDF zijn met ingesloten ZUGFeRD-XML en een Zwitserse QR-rekening (Swiss QR Bill). Voor de QR-code zelf zie [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Hoe het werkt

1. **ZUGFeRD-XML-extractie:** DocBits haalt eerst de velden uit de ingesloten ZUGFeRD-XML.
2. **Swiss QR Code-detectie:** de barcodeservice detecteert en parseert de Swiss QR-code.
3. **Samenvoegen:** lege velden worden gevuld met de Swiss QR-gegevens. Velden die al een waarde hebben, blijven behouden.
4. **Traceerbaarheid:** de volledige QR-codegegevens worden bij het document opgeslagen in `qr_code_data`, zodat u kunt nagaan waar een waarde vandaan komt.

## Veldtoewijzingstabel

### Swiss QR Code → DocBits Veldtoewijzing

| Swiss QR Veld | DocBits Veld | Beschrijving |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN van crediteur (bijv. CH9300762011...) |
| Amount | `total_amount` | Betalingsbedrag (bijv. 1234.56) |
| Currency | `currency` | Valutacode (CHF of EUR) |
| Reference | `payment_reference` / `esr_reference` | QR-referentie of ESR-nummer |
| Creditor.Name | `supplier_name` | Bedrijfsnaam leverancier |
| Creditor.AddressLine1 | `supplier_address` | Straatadres |
| Creditor.PostalCode | `supplier_plz` | Postcode |
| Creditor.City | `supplier_city` | Plaats |
| Creditor.Country | `supplier_country` | Landcode (CH) |
| Debtor.Name | `company_name` | Bedrijfsnaam ontvanger |
| Debtor.AddressLine1 | `company_street` | Straatadres ontvanger |
| Debtor.PostalCode | `company_plz` | Postcode ontvanger |
| Debtor.City | `company_city` | Plaats ontvanger |

## Voorbeeld: voorbeeldfactuur

### Invoerdocument

*   **PDF**: factuur met ingesloten ZUGFeRD 1.0-XML + Swiss QR Code-barcode

### Geëxtraheerde Swiss QR Code-gegevens

<details>

<summary>Toon de geëxtraheerde QR-gegevens (technisch)</summary>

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

### Veldextractieresultaten

De kolom **Methode** toont hoe elke waarde is verkregen (zie de codes hieronder).

| Veld | Waarde | Bron | Methode |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Extractiemethodecodes

Voor elk geëxtraheerd veld wordt vastgelegd hoe de waarde is verkregen:

| Methodecode | Beschrijving |
| :--- | :--- |
| **ED** | Elektronisch document: de waarde komt uit de gestructureerde XML (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | De waarde komt uit de Swiss QR-code. |
| **OCR** | De waarde is met tekenherkenning van de gedrukte pagina gelezen. |
| **ML** | De waarde is gevonden door de extractie met machine learning. |

## Samenvoegingsprioriteit

1.  **ZUGFeRD-XML** heeft de hoogste prioriteit (gestructureerde, betrouwbare gegevens)
2.  **Swiss QR Code** vult lege velden (gegarandeerd nauwkeurig voor betalingsgegevens)
3.  **OCR/ML** wordt gebruikt voor velden die niet in elektronische bronnen staan

## Ondersteunde Swiss QR Code-varianten

*   Swiss QR Bill-formaat (ISO 20022)
*   QR-IBAN-formaat (begint met 30, 31)
*   Standaard IBAN-formaat
*   Met/zonder gestructureerde referentie (QRR, SCOR)

# ZUGFeRD + Swiss QR Code Field Mapping

## Overview

Many Swiss invoices are PDFs that contain both ZUGFeRD XML data and a Swiss QR Code. DocBits reads both sources and merges them, so that payment details such as the IBAN, amount and payment reference are complete even when the XML leaves a field empty. The values from the XML are never overwritten.

Use this page to understand which source fills which field, and what to check if a payment field is missing or comes from the unexpected source.

## Prerequisites

* Turn on **Settings → Document Processing → Module → Bar-Code / QR Code Extraction**. Without it, DocBits does not read the QR code and only the ZUGFeRD XML is used. See [Bar-Code / QR Code Extraction](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* The invoice must be a PDF with embedded ZUGFeRD XML and a Swiss QR Bill. For the QR code itself see [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## How it works

1. **ZUGFeRD XML extraction:** DocBits first extracts the fields from the embedded ZUGFeRD XML.
2. **Swiss QR Code detection:** The barcode service detects and parses the Swiss QR code.
3. **Merge:** Empty fields are filled from the Swiss QR data. Fields that already have a value are preserved.
4. **Traceability:** The complete QR code data is stored with the document in `qr_code_data`, so you can verify where a value came from.

## Field Mapping Table

### Swiss QR Code → DocBits Field Mapping

| Swiss QR Field | DocBits Field | Description |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | Creditor's IBAN (e.g., CH9300762011...) |
| Amount | `total_amount` | Payment amount (e.g., 1234.56) |
| Currency | `currency` | Currency code (CHF or EUR) |
| Reference | `payment_reference` / `esr_reference` | QR reference or ESR number |
| Creditor.Name | `supplier_name` | Supplier company name |
| Creditor.AddressLine1 | `supplier_address` | Street address |
| Creditor.PostalCode | `supplier_plz` | Postal/ZIP code |
| Creditor.City | `supplier_city` | City name |
| Creditor.Country | `supplier_country` | Country code (CH) |
| Debtor.Name | `company_name` | Recipient company name |
| Debtor.AddressLine1 | `company_street` | Recipient street address |
| Debtor.PostalCode | `company_plz` | Recipient postal code |
| Debtor.City | `company_city` | Recipient city |

## Example: sample invoice

### Input document

*   **PDF**: Invoice with embedded ZUGFeRD 1.0 XML + Swiss QR Code barcode

### Swiss QR code data extracted

<details>

<summary>Show the extracted QR data (technical)</summary>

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

### Field extraction results

The **Method** column shows how each value was obtained (see the codes below).

| Field | Value | Source | Method |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Extraction method codes

Every extracted field records how its value was obtained:

| Method Code | Description |
| :--- | :--- |
| **ED** | Electronic document: the value comes from the structured XML (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | The value comes from the Swiss QR code. |
| **OCR** | The value was read from the printed page by text recognition. |
| **ML** | The value was found by the machine-learning extraction. |

## Merge priority

1.  **ZUGFeRD XML** has highest priority (structured, reliable data)
2.  **Swiss QR Code** fills empty fields (guaranteed accurate for payment data)
3.  **OCR/ML** used for fields not in electronic sources

## Supported Swiss QR code variants

*   Swiss QR Bill format (ISO 20022)
*   QR-IBAN format (starts with 30, 31)
*   Standard IBAN format
*   With/without structured reference (QRR, SCOR)

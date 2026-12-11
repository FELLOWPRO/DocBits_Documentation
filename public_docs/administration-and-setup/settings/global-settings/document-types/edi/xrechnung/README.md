# XRechnung overview

See [E-Invoice Validation with KoSIT rules](../../../../document-processing/e-documents/validation-rules/README.md) to find out which checks run and when an error stops processing.

## Introduction

XRechnung is a German electronic invoicing standard for public administration. It is based on the European standard EN 16931 and exists in two technical syntaxes: **UBL** (Universal Business Language) and **CII** (Cross Industry Invoice). DocBits reads XRechnung invoices, extracts their structured data into DocBits fields and can export the result to Infor systems. The exact versions and limits per country are listed in the country guides below.

## XRechnung versions in this documentation

| Version | Syntax | Field mapping | Example export |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [CII field mapping](xrechnung-3-0.md) | [UBL example](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | not documented separately | [Example](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [CII field mapping](xrechnung-3-0.md) | [Examples](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | not documented separately | [Examples](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [CII field mapping](xrechnung-3-0.md) | [Examples](../e-invoice-examples/README.md) |

The field mapping page covers the CII syntax for versions 1.2, 2.1, 3.0, 3.0.1 and 3.0.2. The example files on the [E-invoice examples](../e-invoice-examples/README.md) page are UBL (plus one Cross Industry Invoice example).

## Data flow

1. **Extraction**: DocBits parses the XML according to the XRechnung version and syntax (CII or UBL).
2. **Field mapping**: The extracted values are mapped to standard DocBits fields.
3. **ERP alignment**: DocBits fields are mapped to the fields of the Infor supplier invoice message (the `SyncSupplierInvoice` BOD, an XML business document defined by Infor).
4. **Export**: The mapped data is exported to the Infor system.

## Standards behind the mapping

* **UN/CEFACT CII**: the base of the XRechnung CII XML structure.
* **OAGIS**: the standard on which Infor BODs are based.
* **EN 16931**: the European standard for e-invoicing.

## Related pages

* [Configure XRechnung](configuration.md): the files an administrator maintains.
* [Standard Preview](standard-preview.md): the readable display of an XRechnung.
* [E-invoice examples](../e-invoice-examples/README.md).
* [eDocs formats, versions and country guides](../supported-electronic-documents/README.md).

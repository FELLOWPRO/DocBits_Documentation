---
description: PERU CPE electronic document support in DocBits (UBL 2.0, UBL 2.1 and Factura Electrónica)
---

# 🇵🇪 PERU CPE

Use this page when Peruvian suppliers send electronic payment vouchers (CPE) as UBL XML. DocBits reads the XML and uses it for the preview and the invoice fields. This page covers the entries CPE, CPE UBL 2.0, CPE UBL 2.1 and Factura Electrónica.

{% hint style="info" %}
Check which UBL version and document structure your file declares and compare it with the entries below. Reading a file does not submit anything to SUNAT, and a successfully read file is not proof that SUNAT has accepted it.
{% endhint %}

| Property             | Value                                 |
| -------------------- | ------------------------------------- |
| **Country / Region** | Peru                                  |
| **Document Types**   | Invoice, Credit Note, Debit Note      |
| **Format**           | UBL XML (2.0 and 2.1)                 |
| **Standard**         | CPE (Comprobante de Pago Electrónico) |



## Entries and versions

| Exact format label         | Meaning                                                                                                                                                                         | Document types                   |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| `PERU CPE`                 | Generic entry. CPE is the Peruvian electronic payment voucher standard regulated by SUNAT; DocBits supports the UBL 2.0 and 2.1 versions used for electronic invoicing in Peru. | Invoice, Credit Note, Debit Note |
| `PERU CPE UBL 2.0`         | The earlier UBL-based format. SUNAT has moved to UBL 2.1, but many existing documents still use this version.                                                                   | Invoice, Credit Note, Debit Note |
| `PERU CPE UBL 2.1`         | The current format. Uses OASIS UBL 2.1 with Peruvian extensions for RUC identification, IGV (VAT) calculation and detracción/retención withholding.                             | Invoice, Credit Note, Debit Note |
| `PERU FACTURA ELECTRONICA` | The electronic invoice document type within the SUNAT CPE system (document type code 01, Factura), with series, correlative number and electronic signature.                    | Invoice                          |

## How DocBits handles it

For invoices, each entry has classification, transformation, preview and extraction paths. The [Peru guide](peru.md) lists the exact configuration components. To decide which entry applies, read the namespace, schema or customization identifier and the declared version in the file. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit and debit notes are listed as document types of the CPE entries. The rule list contains invoice entries only, so test representative credit and debit notes before relying on them.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Peru CPE invoice preview in DocBits"><figcaption><p>Default DocBits preview of a Peru CPE invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Peru guide](peru.md)

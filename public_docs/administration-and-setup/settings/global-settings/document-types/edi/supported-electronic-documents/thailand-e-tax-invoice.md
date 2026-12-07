---
description: THAILAND E-TAX INVOICE electronic document support in DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Use this page when Thai suppliers send e-Tax invoices. DocBits reads the structured XML, which can also be embedded in a PDF/A-3 file, and uses it for the preview and the invoice fields.

{% hint style="info" %}
DocBits reads the XML data. Verifying the digital signature and delivery to the Revenue Department are not part of reading the file and need separate checks. Keep the original XML or the PDF with its embedded XML.
{% endhint %}

| Property             | Value                                          |
| -------------------- | ---------------------------------------------- |
| **Country / Region** | Thailand                                       |
| **Document Types**   | Tax Invoice, Receipt                           |
| **Format**           | XML (PDF/A-3 embedded)                         |
| **Standard**         | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice is the electronic tax invoice and receipt standard regulated by the Revenue Department. It uses a hybrid format similar to ZUGFeRD, embedding structured XML data within a PDF/A-3 document. The system requires digital signing with a certificate issued by a Thai CA.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `THAILAND E-TAX INVOICE`). For invoices, classification, transformation, preview and extraction paths are available. The [Thailand guide](thailand.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Thailand e-Tax Invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Thailand e-Tax Invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Thailand guide](thailand.md)

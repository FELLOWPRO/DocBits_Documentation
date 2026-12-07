---
description: UAE VAT INVOICE electronic document support in DocBits
---

# 🇦🇪 UAE VAT INVOICE

Use this page when suppliers from the United Arab Emirates send structured VAT invoices. DocBits reads the XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
A VAT-invoice mapping does not mean that every UAE Peppol or PINT release is supported. Confirm the payload with your supplier; delivery integrations are separate.
{% endhint %}

| Property             | Value                                   |
| -------------------- | --------------------------------------- |
| **Country / Region** | United Arab Emirates                    |
| **Document Types**   | Tax Invoice, Simplified Tax Invoice     |
| **Format**           | XML                                     |
| **Standard**         | FTA VAT Invoice (Federal Tax Authority) |

UAE VAT Invoice is the invoice format aligned with the requirements of the Federal Tax Authority (FTA). DocBits processes structured VAT invoice documents that follow the FTA VAT rules, including TRN (Tax Registration Number) identification and the VAT calculation (for example at the standard rate of 5 %).

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `UAE VAT INVOICE`). For invoices, classification, transformation, preview and extraction paths are available. The [United Arab Emirates guide](united-arab-emirates.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.
* Only the XML path is documented for this entry. JSON payloads are not described as supported.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="UAE VAT Invoice preview in DocBits"><figcaption><p>Default DocBits preview for a UAE VAT Invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [United Arab Emirates guide](united-arab-emirates.md)

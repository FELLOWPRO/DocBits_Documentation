---
description: PHILIPPINES EIS electronic document support in DocBits
---

# 🇵🇭 PHILIPPINES EIS

Use this page when you receive documents from the Philippine Electronic Invoicing System (EIS). DocBits reads the XML payload and uses it for the preview and the invoice fields.

{% hint style="info" %}
The entry has no release number. Check the payload schema and the document type before relying on this generic EIS entry. Reading a file does not submit anything to the BIR, and a successfully read file is not proof that the BIR has accepted it.
{% endhint %}

| Property             | Value                                   |
| -------------------- | --------------------------------------- |
| **Country / Region** | Philippines                             |
| **Document Types**   | Invoice, Official Receipt               |
| **Format**           | XML                                     |
| **Standard**         | EIS (Electronic Invoicing System - BIR) |

Philippines EIS is the Electronic Invoicing System under the Bureau of Internal Revenue (BIR). It aims to digitize invoicing and receipting for Philippine businesses, requiring electronic transmission of sales data to the BIR's system for tax compliance monitoring.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `PHILIPPINES EIS`). For invoices, classification, transformation, preview and extraction paths are available. The [Philippines guide](philippines.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.
* Only the XML path is documented for this entry. JSON payloads are not described as supported.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Philippines EIS invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Philippines EIS invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Philippines guide](philippines.md)

---
description: KOREA NTS electronic document support in DocBits
---

# 🇰🇷 KOREA NTS

Use this page when you receive Korean tax documents in the National Tax Service (NTS) XML structure. DocBits reads the XML as structured data and uses it for the preview and the invoice fields.

{% hint style="info" %}
DocBits reads the file, shows it in the preview and fills the invoice fields. It does not submit anything to the Korean tax platform, and a successfully read file is not proof that the Korean tax platform has accepted it. Korea NTS and [Korea E-Tax Invoice](korea-e-tax-invoice.md) are separate entries without a release number, so compare the XML structure of your file with the entry.
{% endhint %}

| Property             | Value                      |
| -------------------- | -------------------------- |
| **Country / Region** | South Korea                |
| **Document Types**   | Tax Invoice, Cash Receipt  |
| **Format**           | XML                        |
| **Standard**         | NTS (National Tax Service) |

Korea NTS refers to the broader National Tax Service electronic document system that encompasses tax invoices, cash receipts, and other tax-related documents. DocBits processes NTS documents and extracts all standard fields including business registration numbers, supply values, and tax amounts.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `KOREA NTS`). For invoices, classification, transformation, preview and extraction paths are available. The [South Korea guide](korea.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* The entry has no release number. Match the actual XML structure of your file and test representative documents.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Korea NTS invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Korea NTS invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [South Korea guide](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)

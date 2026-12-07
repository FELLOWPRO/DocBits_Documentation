---
description: KSEF electronic document support in DocBits (generic, FA2 and FA3)
---

# 🇵🇱 KSEF

Use this page when Polish suppliers send invoices as KSeF XML. DocBits reads the XML and uses it for the preview and the invoice fields. This page covers the generic KSeF entry and the schema versions FA(2) and FA(3).

{% hint style="info" %}
FA(2) and FA(3) use different structures, so check which schema your file uses and test the matching entry. Reading a file does not submit an invoice to KSeF, and a successfully read file is not proof that KSeF has accepted it.
{% endhint %}

| Property             | Value                                    |
| -------------------- | ---------------------------------------- |
| **Country / Region** | Poland                                   |
| **Document Types**   | Invoice, Credit Note, Corrective Invoice |
| **Format**           | XML                                      |
| **Standard**         | KSeF (Krajowy System e-Faktur)           |

KSeF is the Polish National e-Invoice System operated by the Ministry of Finance, used by Polish VAT-registered businesses.

## Entries and versions

| Exact format label | Schema                                                                                                                                                                       | Document types                           |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| `KSEF`             | Generic entry                                                                                                                                                                | Invoice, Credit Note, Corrective Invoice |
| `KSEF FA2`         | FA(2), the second schema version. Defines the XML structure for structured invoices (faktury): seller and buyer data, line items, VAT rates and payment terms.               | Invoice, Corrective Invoice              |
| `KSEF FA3`         | FA(3), the latest schema version. Adds additional document types, improved handling of corrective invoices and updated validation rules aligned with Polish VAT regulations. | Invoice, Corrective Invoice              |

## How DocBits handles it

Each entry in the table has its own rule with classification, transformation, preview and extraction paths for invoices. The [Poland guide](poland.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Test representative corrective invoices for the schema you receive (FA(2) or FA(3)).

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="KSeF FA(3) invoice preview in DocBits"><figcaption><p>Default DocBits preview of a Polish KSeF FA(3) invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Poland guide](poland.md)

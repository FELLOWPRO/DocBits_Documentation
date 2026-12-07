---
description: TURKEY E-FATURA electronic document support in DocBits
---

# 🇹🇷 TURKEY E-FATURA

Use this page when you receive e-Fatura invoices from registered Turkish taxpayers. DocBits reads the UBL-TR XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
The entry does not identify a specific UBL-TR release, so check the profile and document structure of your file. Reading a file does not submit anything to GİB, and a successfully read file is not proof that GİB has accepted it.
{% endhint %}

| Property             | Value                                   |
| -------------------- | --------------------------------------- |
| **Country / Region** | Turkey                                  |
| **Document Types**   | Invoice, Credit Note                    |
| **Format**           | UBL-TR XML                              |
| **Standard**         | e-Fatura (GİB - Revenue Administration) |
| **Recipient**        | Registered e-Fatura taxpayer            |

Turkey e-Fatura is the primary electronic invoice standard mandated by the GİB (Revenue Administration) for B2B transactions between registered taxpayers. Invoices are exchanged through registered integrators and the GİB platform. The format uses UBL-TR, Turkey's localized version of UBL, with Turkish-specific fields for TCKN/VKN tax identification.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `TURKEY E-FATURA`). For invoices, classification, transformation, preview and extraction paths are available. The [Turkey guide](turkey.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Turkey E-Fatura invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Turkey E-Fatura invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Turkey guide](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)

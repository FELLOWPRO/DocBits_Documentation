---
description: TURKEY E-ARSIV electronic document support in DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Use this page when you receive e-Arşiv invoices from Turkey. DocBits reads the UBL-TR XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
The entry does not identify a specific UBL-TR release, so check the profile and document structure of your file. Reading a file does not submit anything to GİB, and a successfully read file is not proof that GİB has accepted it.
{% endhint %}

| Property             | Value                                         |
| -------------------- | --------------------------------------------- |
| **Country / Region** | Turkey                                        |
| **Document Types**   | Archive Invoice                               |
| **Format**           | UBL-TR XML                                    |
| **Standard**         | e-Arşiv Fatura (GİB - Revenue Administration) |
| **Recipient**        | Not registered in the e-Fatura system         |

Turkey e-Arşiv (e-Archive) is used for invoices issued to recipients who are not registered in the Turkish e-Fatura system. e-Arşiv invoices are stored on the GİB (Gelir İdaresi Başkanlığı) platform and can be delivered to recipients as PDF or paper. DocBits processes the UBL-TR XML format.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `TURKEY E-ARSIV`). For invoices, classification, transformation, preview and extraction paths are available. The [Turkey guide](turkey.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Turkey E-Arsiv invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Turkey E-Arsiv invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Turkey guide](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)

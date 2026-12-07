---
description: MYINVOIS electronic document support in DocBits
---

# 🇲🇾 MYINVOIS

Use this page when Malaysian suppliers send MyInvois documents as UBL 2.1 XML. DocBits reads the XML and fills the invoice fields from it.

{% hint style="info" %}
DocBits reads the XML path of this format. The national platform also accepts JSON, but this does not mean that JSON import is available in this DocBits mapping. Reading a file does not submit anything to LHDN, and a successfully read file is not proof that LHDN has accepted it.
{% endhint %}

| Property             | Value                                                 |
| -------------------- | ----------------------------------------------------- |
| **Country / Region** | Malaysia                                              |
| **Document Types**   | Invoice, Credit Note, Debit Note, Self-Billed Invoice |
| **Format**           | UBL 2.1 XML                                           |
| **Standard**         | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)          |

MyInvois is Malaysia's e-invoicing system operated by the Inland Revenue Board (LHDN). It requires invoices to be submitted to the MyInvois portal for validation, where they receive a unique identifier. The system uses UBL 2.1; check the LHDN announcements for the current rollout dates for your company size.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `MYINVOIS`). Invoices and credit notes each have their own rule entry with classification, transformation, preview and extraction paths. The [Malaysia guide](malaysia.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="MyInvois invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Malaysia MyInvois invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Malaysia guide](malaysia.md)

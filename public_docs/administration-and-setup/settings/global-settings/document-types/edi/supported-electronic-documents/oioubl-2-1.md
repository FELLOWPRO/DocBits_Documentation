---
description: OIOUBL 2.1 electronic document support in DocBits
---

# 🇩🇰 OIOUBL 2.1

Use this page when Danish suppliers send OIOUBL 2.1 files. DocBits reads the UBL XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
OIOUBL and [Peppol BIS](peppol-bis-3-0.md) are separate profiles. UBL syntax alone does not tell you that a file is OIOUBL, so check the profile identifier in the file.
{% endhint %}

| Property             | Value                                     |
| -------------------- | ----------------------------------------- |
| **Country / Region** | Denmark                                   |
| **Document Types**   | Invoice, Credit Note, Reminder, Statement |
| **Format**           | UBL 2.1 XML                               |
| **Standard**         | OIOUBL 2.1                                |

OIOUBL 2.1 is the current version of the Danish e-invoicing standard. Based on OASIS UBL 2.1, it extends the international standard with Danish-specific business rules and code lists required by the Danish public sector.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `OIOUBL 2.1`). For invoices, classification, transformation, preview and extraction paths are available. The [Denmark guide](denmark.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.
* Reminder and Statement are document types of the OIOUBL standard. The rule list only has an entry for invoices, so test these document types before relying on them.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="OIOUBL 2.1 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Denmark OIOUBL 2.1 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Denmark guide](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)

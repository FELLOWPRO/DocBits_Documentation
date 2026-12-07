---
description: UBL 2.1 electronic document support in DocBits
---

# UBL 2.1

Use this page for generic UBL 2.1 files that do not belong to a country-specific standard. DocBits reads the UBL XML and uses it for the preview and the document fields.

{% hint style="info" %}
UBL 2.1 is a syntax, not a national profile. If your file carries a national or Peppol profile identifier, use the matching entry such as [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) or [SI-UBL 2.0](si-ubl-2-0.md). Reading a file does not connect you to the Peppol network; an access point is a separate connection.
{% endhint %}

| Property             | Value                                        |
| -------------------- | -------------------------------------------- |
| **Country / Region** | International                                |
| **Document Types**   | Invoice, Credit Note, Order, Despatch Advice |
| **Format**           | UBL 2.1 XML                                  |
| **Standard**         | OASIS UBL 2.1 (Universal Business Language)  |

UBL 2.1 (Universal Business Language) is the OASIS open standard for business documents. It serves as the foundation for many national e-invoicing standards including Peppol BIS, XRechnung (UBL variant), OIOUBL, and SI-UBL. DocBits processes generic UBL 2.1 invoices that don't match any country-specific standard.

The following entries exist for UBL 2.1:

| Exact format label        | Document type                   |
| ------------------------- | ------------------------------- |
| `UBL 2.1`                 | Invoice                         |
| `UBL 2.1 CREDITNOTE`      | Credit Note                     |
| `UBL 2.1 ORDER`           | Purchase Order                  |
| `UBL 2.1 ORDER RESPONSE`  | Order Response                  |
| `UBL 2.1 DESPATCH ADVICE` | Despatch Advice (delivery note) |

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `UBL 2.1`). There are separate entries for each UBL document type (see the table below). The [International guide](international.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="UBL 2.1 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a UBL 2.1 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [International guide](international.md)

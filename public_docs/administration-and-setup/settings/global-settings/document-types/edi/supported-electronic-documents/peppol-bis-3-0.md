---
description: PEPPOL BIS 3.0 electronic document support in DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Use this page when suppliers send invoices as Peppol BIS Billing 3.0, the common European e-invoice profile. DocBits reads the UBL XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
Reading a Peppol file in DocBits does not connect you to the Peppol network. Receiving files through an access point is a separate connection. For Germany, see also [XRechnung](../xrechnung/). Peppol invoices, orders, order responses and despatch advices have separate entries.
{% endhint %}

| Property             | Value                          |
| -------------------- | ------------------------------ |
| **Country / Region** | European Union / International |
| **Document Types**   | Invoice, Credit Note           |
| **Format**           | UBL 2.1 XML                    |
| **Standard**         | Peppol BIS Billing 3.0         |

Peppol BIS Billing 3.0 is the European e-invoicing profile used across the Peppol network. It is based on OASIS UBL 2.1 and implements the EN 16931 European Norm for electronic invoicing. Peppol enables cross-border B2B and B2G invoice exchange through certified Access Points.

The following Peppol entries exist:

| Exact format label           | Document type                   |
| ---------------------------- | ------------------------------- |
| `PEPPOL BIS 3.0`             | Invoice                         |
| `PEPPOL ORDER 3.0`           | Purchase Order                  |
| `PEPPOL ORDER RESPONSE 3.0`  | Order Response                  |
| `PEPPOL DESPATCH ADVICE 3.0` | Despatch Advice (delivery note) |

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `PEPPOL BIS 3.0`). For invoices, classification, transformation, preview and extraction paths are available. The [International guide](international.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.
* Peppol BIS 3.0 is one of several UBL-based profiles. Compare the customization and profile identifiers in your file with [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) and the generic [UBL 2.1](ubl-2-1.md) entry.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Peppol BIS 3.0 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Peppol BIS 3.0 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [International guide](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)

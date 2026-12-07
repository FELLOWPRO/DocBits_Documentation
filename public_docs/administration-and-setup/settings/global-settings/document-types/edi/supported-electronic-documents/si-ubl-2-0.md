---
description: SI-UBL 2.0 electronic document support in DocBits
---

# 🇳🇱 SI-UBL 2.0

Use this page when Dutch suppliers send SI-UBL 2.0 invoices. DocBits reads the UBL XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
A UBL file is not automatically SI-UBL 2.0. DocBits recognises the Dutch standard by its customization identifier, so check that identifier in the file and the matching national mapping.
{% endhint %}

| Property             | Value                                |
| -------------------- | ------------------------------------ |
| **Country / Region** | Netherlands                          |
| **Document Types**   | Invoice, Credit Note                 |
| **Format**           | UBL 2.1 XML                          |
| **Standard**         | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 is the Dutch e-invoicing standard based on OASIS UBL 2.1. It is maintained by NLCIUS (Netherlands Core Invoice Usage Specification) and aligns with EN 16931. SI-UBL is widely used in Dutch B2G and B2B transactions, particularly through the Peppol network.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `SI-UBL 2.0`). For invoices, classification, transformation, preview and extraction paths are available. The [Netherlands guide](netherlands.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="SI-UBL 2.0 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Netherlands SI-UBL 2.0 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Netherlands guide](netherlands.md)

---
description: SPS COMMERCE RSX 7.7.4 electronic document support in DocBits
---

# SPS COMMERCE RSX 7.7.4

Use this page when trading partners send retail transactions as SPS Commerce RSX (Retail Standard XML) files. DocBits reads the XML and uses it for the preview and the document fields.

{% hint style="info" %}
SPS Commerce RSX is a retail XML format, not a Peppol format. File processing does not itself provide trading-partner connectivity.
{% endhint %}

| Property             | Value                                          |
| -------------------- | ---------------------------------------------- |
| **Country / Region** | International (primarily North America)        |
| **Document Types**   | Invoice (810), Purchase Order (850), ASN (856) |
| **Format**           | XML                                            |
| **Standard**         | SPS Commerce RSX 7.7.4 (Retail Standard XML)   |

SPS Commerce RSX (Retail Standard XML) 7.7.4 is an EDI-to-XML translation standard used in the retail supply chain. It provides XML representations of common EDI transactions including invoices (810), purchase orders (850), and advance ship notices (856).

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `SPS COMMERCE RSX 7.7.4`). Invoice, purchase order, advance ship notice, purchase order acknowledgment and purchase order change each have their own rule entry with classification, transformation, preview and extraction paths. The [International guide](international.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Related

* [Supported Electronic Documents](./)
* [International guide](international.md)

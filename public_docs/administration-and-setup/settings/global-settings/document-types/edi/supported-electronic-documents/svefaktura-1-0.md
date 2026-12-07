---
description: SVEFAKTURA 1.0 electronic document support in DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Use this page when Swedish suppliers still send Svefaktura 1.0 files. DocBits reads the UBL XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
Svefaktura 1.0 is a legacy format. Keep it separate from [Peppol BIS Billing 3.0](peppol-bis-3-0.md) and check which profile the recipient expects.
{% endhint %}

| Property             | Value          |
| -------------------- | -------------- |
| **Country / Region** | Sweden         |
| **Document Types**   | Invoice        |
| **Format**           | UBL XML        |
| **Standard**         | Svefaktura 1.0 |

Svefaktura 1.0 is the Swedish e-invoicing format based on UBL, maintained by the Swedish Association of Local Authorities and Regions (SFTI). While newer Swedish e-invoicing has moved to Peppol BIS, Svefaktura 1.0 remains in use and supported for processing legacy documents.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `SVEFAKTURA 1.0`). For invoices, classification, transformation, preview and extraction paths are available. The [Sweden guide](sweden.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Svefaktura 1.0 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Sweden Svefaktura 1.0 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Sweden guide](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)

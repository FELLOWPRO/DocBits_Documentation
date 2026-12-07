---
description: TAIWAN EGUI electronic document support in DocBits
---

# 🇹🇼 TAIWAN EGUI

Use this page when you receive Taiwanese Government Uniform Invoices (eGUI) as XML. DocBits reads the XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
The entry covers eGUI as one family without a release number. Check the actual XML schema of your file and test representative electronic invoices.
{% endhint %}

| Property             | Value                                        |
| -------------------- | -------------------------------------------- |
| **Country / Region** | Taiwan                                       |
| **Document Types**   | Invoice (Uniform Invoice), Credit Note       |
| **Format**           | XML                                          |
| **Standard**         | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI is the electronic Government Uniform Invoice system operated by the Ministry of Finance. It is a mandatory e-invoicing standard for all business transactions in Taiwan, with invoices stored on the government platform and identified by a unique invoice number format.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `TAIWAN EGUI`). For invoices, classification, transformation, preview and extraction paths are available. The [Taiwan guide](taiwan.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Taiwan eGUI invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Taiwan eGUI invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Taiwan guide](taiwan.md)

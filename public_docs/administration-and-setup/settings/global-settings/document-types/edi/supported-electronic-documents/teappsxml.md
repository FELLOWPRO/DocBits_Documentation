---
description: TEAPPSXML electronic document support in DocBits
---

# 🇫🇮 TEAPPSXML

Use this page when Finnish suppliers send invoices as TEAPPSXML. DocBits reads the XML and uses it for the preview and the invoice fields.

{% hint style="info" %}
The TEAPPSXML entry does not state a release. Check the version of the source file before relying on the mapping.
{% endhint %}

| Property             | Value                |
| -------------------- | -------------------- |
| **Country / Region** | Finland              |
| **Document Types**   | Invoice, Credit Note |
| **Format**           | XML                  |
| **Standard**         | TEAPPSXML            |

TEAPPSXML is a Finnish XML invoice format. It is listed next to the Finvoice versions 1.3, 2.0, 2.01 and 3.0, which have their own entries; see the Finland guide.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `TEAPPSXML`). For invoices, classification, transformation, preview and extraction paths are available. The [Finland guide](finland.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="TEAPPSXML invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Finland TEAPPSXML invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Finland guide](finland.md)

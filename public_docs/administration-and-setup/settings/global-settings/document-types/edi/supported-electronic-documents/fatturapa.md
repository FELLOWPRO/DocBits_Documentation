---
description: FATTURAPA electronic document support in DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Before you rely on this format.** The family label does not certify every FatturaPA release or transmission through SDI. Check the source schema and receiver requirements. Country overview: [Italy](italy.md).
{% endhint %}

| Property             | Value                                    |
| -------------------- | ---------------------------------------- |
| **Country / Region** | Italy                                    |
| **Document Types**   | Invoice, Credit Note, Simplified Invoice |
| **Format**           | XML (FatturaPA 1.2.x)                    |
| **Standard**         | FatturaPA (SDI)                          |

FatturaPA is the Italian electronic invoicing standard mandated by the Agenzia delle Entrate. Since January 2019, all invoices between Italian businesses must be transmitted through the Sistema di Interscambio (SDI). DocBits processes FatturaPA XML documents and extracts all header and line-item fields.

## Where to find it

Open **Settings → Document Processing → Document Types**, select the document type and open **E-Doc**. There you see the three steps DocBits runs for this format (Transformation, Extraction paths, Preview). See [Electronic documents and EDI configuration](../README.md).

## What DocBits provides

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

These are the steps DocBits provides for this format. They do not certify a digital signature or acceptance by a tax authority or network. Test representative files from your own trading partners before go-live.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="FatturaPA invoice preview in DocBits"><figcaption><p>Default DocBits preview for an Italy FatturaPA invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)

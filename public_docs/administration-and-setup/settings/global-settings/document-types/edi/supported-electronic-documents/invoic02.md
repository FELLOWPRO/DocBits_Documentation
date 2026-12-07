---
description: INVOIC02 electronic document support in DocBits
---

# INVOIC02

{% hint style="info" %}
**Before you rely on this format.** This page covers only the INVOIC (invoice) message. Order, response and despatch messages use different mappings. DocBits reads the file; it does not provide a Peppol access point or a connection to trading partners. Country overview: [International](international.md).
{% endhint %}

| Property             | Value                   |
| -------------------- | ----------------------- |
| **Country / Region** | International           |
| **Document Types**   | Invoice                 |
| **Format**           | EDIFACT                 |
| **Standard**         | UN/EDIFACT INVOIC D.02B |

INVOIC02 is a UN/EDIFACT invoice message based on the D.02B directory version. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) is a widely used EDI standard in logistics, retail, and manufacturing. DocBits parses the EDIFACT segment structure and extracts header, line item, and summary fields.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="INVOIC02 invoice preview in DocBits"><figcaption><p>Default DocBits preview for an INVOIC02 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)

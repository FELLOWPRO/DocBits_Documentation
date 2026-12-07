---
description: Finvoice (1.3, 2.0, 2.01 and 3.0) electronic document support in DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Before you rely on this format.** Check the source version before choosing a mapping. The TEAPPSXML label does not state a release. Country overview: [Finland](finland.md).
{% endhint %}

| Property             | Value                                |
| -------------------- | ------------------------------------ |
| **Country / Region** | Finland                              |
| **Document Types**   | Invoice, Credit Note (see versions)  |
| **Format**           | XML (SOAP envelope up to version 2.01) |
| **Standard**         | Finvoice 1.3, 2.0, 2.01, 3.0         |

Finvoice is the Finnish e-invoicing standard maintained by Finance Finland. It defines a structured XML format for invoicing between Finnish banks and their corporate clients. DocBits supports four versions. They share one preview and the same set of components, so they are described on this page.

## Versions

| Version | What it is | Document types | Format |
| --- | --- | --- | --- |
| Finvoice 1.3 | An earlier version. It uses a SOAP message envelope. | Invoice | XML (SOAP envelope) |
| Finvoice 2.0 | Improved support for payment terms, delivery details and EU VAT reporting. It keeps the SOAP-based transport model used by Finnish banking networks. | Invoice, Credit Note | XML (SOAP envelope) |
| Finvoice 2.01 | A maintenance release that corrected schema issues in 2.0 and added attachment references and buyer-initiated invoicing scenarios. | Invoice, Credit Note | XML (SOAP envelope) |
| Finvoice 3.0 | Introduces alignment with the European Norm EN 16931 while keeping backward compatibility with the Finnish banking infrastructure. It supports domestic and cross-border invoicing. | Invoice, Credit Note | XML |

Check the version declared in your file before choosing a mapping.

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

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Finvoice invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Finnish Finvoice invoice</p></figcaption></figure>

## Related

* [Finland](finland.md)
* [Supported Electronic Documents](./)

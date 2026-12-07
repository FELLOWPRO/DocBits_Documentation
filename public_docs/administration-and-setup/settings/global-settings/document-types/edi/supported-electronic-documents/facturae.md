---
description: FACTURAE electronic document support in DocBits
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Before you rely on this format.** Check the namespace and schema version. Extracting a signed XML file does not by itself verify its signature or its acceptance by FACe. Country overview: [Spain](spain.md).
{% endhint %}

| Property             | Value                                    |
| -------------------- | ---------------------------------------- |
| **Country / Region** | Spain                                    |
| **Document Types**   | Invoice, Credit Note, Corrective Invoice |
| **Format**           | XML                                      |
| **Standard**         | Facturae                                 |

Facturae is the Spanish electronic invoicing standard mandated for B2B-to-government transactions through the FACe portal (Punto General de Entrada de Facturas Electrónicas). DocBits supports versions 3.2, 3.2.1 and 3.2.2. All three share one preview and the same set of components, so they are described on this page.

## Versions

| Version | What it is | Document types |
| --- | --- | --- |
| Facturae 3.2 | A widely used version of the standard. It defines the XML structure for invoices, including seller and buyer identification, line items, IVA tax details and digital signature requirements. | Invoice, Credit Note, Corrective Invoice |
| Facturae 3.2.1 | A maintenance update with corrections to the XML schema, improved validation rules and additional tax categories required by Spanish tax regulations. | Invoice, Credit Note, Corrective Invoice |
| Facturae 3.2.2 | Updated tax handling for SII (Suministro Inmediato de Información) compatibility and improved support for corrective invoices. | Invoice, Credit Note, Corrective Invoice |

Check the namespace and schema version of your file to see which version it uses.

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

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Facturae invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Spain Facturae invoice</p></figcaption></figure>

## Related

* [Spain](spain.md)
* [Supported Electronic Documents](./)

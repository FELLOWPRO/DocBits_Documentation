---
description: INVOICENOW electronic document support in DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Before you rely on this format.** Check the Singapore profile identifiers. A national profile and generic Peppol BIS can share UBL syntax without sharing all business rules. Country overview: [Singapore](singapore.md).
{% endhint %}

| Property             | Value                |
| -------------------- | -------------------- |
| **Country / Region** | Singapore            |
| **Document Types**   | Invoice, Credit Note |
| **Format**           | UBL 2.1 XML (Peppol) |
| **Standard**         | InvoiceNow (IMDA)    |

InvoiceNow is Singapore's national e-invoicing initiative built on the Peppol network, led by IMDA (Infocomm Media Development Authority). It enables businesses to exchange structured electronic invoices through Peppol Access Points using the UBL 2.1 format.

## InvoiceNow SG

DocBits also has an **InvoiceNow SG** entry. It is the Singapore-specific localization of the Peppol BIS Billing standard: it extends the base Peppol model with Singapore-specific business rules, GST handling and UEN (Unique Entity Number) identification requirements. Both entries use UBL 2.1 XML, the same preview and the same set of components, so they are described on this page. Check the Singapore profile identifiers in your file to see which one applies.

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

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="InvoiceNow invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Singapore InvoiceNow invoice</p></figcaption></figure>

## Related

* [Singapore](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Supported Electronic Documents](./)

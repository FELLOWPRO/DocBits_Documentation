---
description: EHF INVOICE 3.0 electronic document support in DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Before you rely on this format.** Choose the mapping for the actual business document. An order or despatch advice is not an invoice. Country overview: [Norway](norway.md).
{% endhint %}

| Property             | Value                                             |
| -------------------- | ------------------------------------------------- |
| **Country / Region** | Norway                                            |
| **Document Types**   | Invoice, Credit Note                              |
| **Format**           | UBL 2.1 XML                                       |
| **Standard**         | EHF Invoice 3.0 (based on Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 is the Norwegian e-invoicing standard maintained by the Agency for Public Management and eGovernment (Difi). Version 3.0 is aligned with Peppol BIS Billing 3.0, making Norwegian e-invoices interoperable across the European Peppol network.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="EHF Invoice 3.0 preview in DocBits"><figcaption><p>Default DocBits preview for a Norway EHF Invoice 3.0</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)

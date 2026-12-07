---
description: INDONESIA E-FAKTUR electronic document support in DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Before you rely on this format.** The entry does not state a release number. Confirm the actual XML payload; a printed invoice or QR image does not establish XML support. Country overview: [Indonesia](indonesia.md).
{% endhint %}

| Property             | Value                                      |
| -------------------- | ------------------------------------------ |
| **Country / Region** | Indonesia                                  |
| **Document Types**   | Tax Invoice (Faktur Pajak)                 |
| **Format**           | XML/CSV                                    |
| **Standard**         | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur is the Indonesian electronic tax invoice system operated by the Directorate General of Taxes (DJP). It is mandatory for all PKP (Pengusaha Kena Pajak) taxpayers and includes the NSFP (Nomor Seri Faktur Pajak) serial number, NPWP tax identifiers, and PPN (VAT) calculations.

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Indonesia E-Faktur invoice preview in DocBits"><figcaption><p>Default DocBits preview for an Indonesia E-Faktur invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)

---
description: FACTURX electronic document support in DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Before you rely on this format.** The XML marker 1p0 and Factur-X XMP Version 1.0 do not identify a publication release. Keep the generic label when the release is unknown. Country overview: [France](france.md).
{% endhint %}

| Property             | Value                  |
| -------------------- | ---------------------- |
| **Country / Region** | France / Germany       |
| **Document Types**   | Invoice, Credit Note   |
| **Format**           | CII (PDF/A-3 embedded) |
| **Standard**         | Factur-X               |
| **Based On**         | EN 16931               |

Factur-X is the French hybrid e-invoice format, equivalent to the German ZUGFeRD: a PDF/A-3 file with the invoice data embedded as CII XML. A harmonized CII Guideline ID can identify a family and profile while sharing the same 1p0 marker across several releases. Factur-X XMP Version 1.0 is a schema marker, not a publication such as 1.08 or 1.09. ZUGFeRD XMP can declare its version. When authoritative metadata is absent, keep the generic family result and confirm the original file with the sender.

## Versions

| Version | What it is |
| --- | --- |
| Factur-X (generic) | Use when the release cannot be identified from the file. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Equivalent releases, published in 2020. The first jointly published version, establishing interoperability between the French and German e-invoicing ecosystems. Profiles: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Equivalent releases, published in November 2024. Corrections and updates to business rules, improved Schematron validation and alignment with the CII D22B specification. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Equivalent releases. Has its own page with the profile list and testing notes. |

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

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Factur-X invoice preview in DocBits"><figcaption><p>Default DocBits preview for a France Factur-X invoice</p></figcaption></figure>

## Related

* [France](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [ZUGFeRD Configuration](../zugferd/)
* [Supported Electronic Documents](./)

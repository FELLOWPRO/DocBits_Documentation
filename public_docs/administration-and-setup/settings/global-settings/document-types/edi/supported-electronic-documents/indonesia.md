---
description: Indonesia E-Faktur is the configured family.
---

# Indonesia

Use this guide to see which e-invoice formats DocBits has configured for Indonesia, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Indonesia e-invoice.

[All countries and support scope](./)

## Variants and version limits

Indonesia E-Faktur is the configured family.

**Syntax:** XML

The entry does not state a release number. Confirm the actual XML payload; a printed invoice or QR image does not establish XML support.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `INDONESIA E-FAKTUR` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Indonesia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_indonesia/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇮🇩 INDONESIA E-FAKTUR](indonesia-e-faktur.md)

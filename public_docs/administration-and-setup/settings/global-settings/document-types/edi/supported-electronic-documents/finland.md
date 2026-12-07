---
description: >-
  Finvoice 1.3, 2.0, 2.01 and 3.0 have separate entries. TEAPPSXML is another
  family.
---

# Finland

Use this guide to see which e-invoice formats DocBits has configured for Finland, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Finland e-invoice.

[All countries and support scope](./)

## Variants and version limits

Finvoice 1.3, 2.0, 2.01 and 3.0 have separate entries. TEAPPSXML is another family.

**Syntax:** XML

Check the source version before choosing a mapping. The TEAPPSXML label does not state a release.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `FINVOICE 1.3` | Invoice |
| `FINVOICE 2.0` | Invoice |
| `FINVOICE 2.01` | Invoice |
| `FINVOICE 3.0` | Invoice |
| `TEAPPSXML` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Finland.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_finland/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇫🇮 FINVOICE 1.3](finvoice-1-3.md)
* [🇫🇮 FINVOICE 2.0](finvoice-2-0.md)
* [🇫🇮 FINVOICE 2.01](finvoice-2-01.md)
* [🇫🇮 FINVOICE 3.0](finvoice-3-0.md)
* [🇫🇮 TEAPPSXML](teappsxml.md)

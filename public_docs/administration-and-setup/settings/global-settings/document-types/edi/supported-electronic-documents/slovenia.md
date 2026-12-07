---
description: e-SLOG 1.6 and 2.0 have separate entries.
---

# Slovenia

Use this guide to see which e-invoice formats DocBits has configured for Slovenia, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Slovenia e-invoice.

[All countries and support scope](./)

## Variants and version limits

e-SLOG 1.6 and 2.0 have separate entries.

**Syntax:** XML

The two versions have different XML structures. Match the source schema rather than selecting a rule from the filename.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `E-SLOG 1.6` | Invoice |
| `E-SLOG 2.0` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Slovenia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_slovenia/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [eSLOG 1.6 and 2.0](../eslog-1.6-and-2.0.md)

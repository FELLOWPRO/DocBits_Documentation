---
description: Facturae has generic, 3.2, 3.2.1 and 3.2.2 entries.
---

# Spain

Use this guide to see which e-invoice formats DocBits has configured for Spain, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Spain e-invoice.

[All countries and support scope](./)

## Variants and version limits

Facturae has generic, 3.2, 3.2.1 and 3.2.2 entries.

**Syntax:** XML

Check the namespace and schema version. Extracting a signed XML file does not by itself verify its signature or its acceptance by FACe.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `FACTURAE` | Invoice |
| `FACTURAE 3.2` | Invoice |
| `FACTURAE 3.2.1` | Invoice |
| `FACTURAE 3.2.2` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Spain.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇪🇸 FACTURAE](facturae.md)
* [🇪🇸 FACTURAE 3.2](facturae-3-2.md)
* [🇪🇸 FACTURAE 3.2.1](facturae-3-2-1.md)
* [🇪🇸 FACTURAE 3.2.2](facturae-3-2-2.md)

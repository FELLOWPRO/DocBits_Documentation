---
description: KSeF has generic, FA2 and FA3 entries.
---

# Poland

Use this guide to see which e-invoice formats DocBits has configured for Poland, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Poland e-invoice.

[All countries and support scope](./)

## Variants and version limits

KSeF has generic, FA2 and FA3 entries.

**Syntax:** XML

FA2 and FA3 use different structures. Confirm the source schema and test the appropriate mapping; parsing does not submit an invoice to KSeF.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `KSEF` | Invoice |
| `KSEF FA2` | Invoice |
| `KSEF FA3` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Poland.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_poland/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇵🇱 KSEF](ksef.md)
* [🇵🇱 KSEF FA2](ksef-fa2.md)
* [🇵🇱 KSEF FA3](ksef-fa3.md)

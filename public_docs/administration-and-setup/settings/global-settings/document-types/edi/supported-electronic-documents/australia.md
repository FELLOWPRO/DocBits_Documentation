---
description: PINT A-NZ has invoice and credit-note rule entries shared with New Zealand.
---

# Australia

Use this guide to see which e-invoice formats DocBits has configured for Australia, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Australia e-invoice.

[All countries and support scope](./)

## Variants and version limits

PINT A-NZ has invoice and credit-note rule entries shared with New Zealand.

**Syntax:** UBL XML

The active family label has no fixed PINT release number. Check customization and profile identifiers; network delivery is a separate integration.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `PINT A-NZ` | Credit note |
| `PINT A-NZ` | Invoice |

## Video walkthrough

This short video walks through the format selection and the configuration for Australia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇦🇺 AUNZ PINT](aunz-pint.md)
* [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
* [🇦🇺 PINT A-NZ](pint-a-nz.md)

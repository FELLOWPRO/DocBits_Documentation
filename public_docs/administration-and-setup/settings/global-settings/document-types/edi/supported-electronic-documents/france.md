---
description: >-
  Factur-X has generic and release-specific entries, including 1.0.05, 1.08 and
  1.09. VRBL FR CIUS 1.0 is separate.
---

# France

Use this guide to see which e-invoice formats DocBits has configured for France, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming France e-invoice.

[All countries and support scope](./)

## Variants and version limits

Factur-X has generic and release-specific entries, including 1.0.05, 1.08 and 1.09. VRBL FR CIUS 1.0 is separate.

**Syntax:** CII / PDF + XML

The XML marker 1p0 and Factur-X XMP Version 1.0 do not identify a publication release. Keep the generic label when the release is unknown.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

| Format | Document type |
| --- | --- |
| `FACTURX` | Invoice |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Invoice |
| `FACTURX 1.0.05 BASIC` | Invoice |
| `FACTURX 1.0.05 EN16931` | Invoice |
| `FACTURX 1.0.05 EXTENDED` | Invoice |
| `FACTURX 1.08 - ZUGFERD 2.4` | Invoice |
| `FACTURX 1.09 - ZUGFERD 2.5` | Invoice |
| `VRBL FR CIUS 1.0` | Invoice |

<details>

<summary>Additional configuration labels</summary>

These labels have configuration entries but no standalone recognition rule. A generic family or identity refinement may select a compatible path. Their presence alone does not prove automatic detection of that publication or profile.

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

For the rules on Factur-X and ZUGFeRD version numbers, see [Factur-X / ZUGFeRD: do not invent a publication version](README.md#factur-x--zugferd-do-not-invent-a-publication-version).

## Video walkthrough

This short video walks through the format selection and the configuration for France.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTURX 1.0.05 - ZUGFERD 2.1](facturx-1-0-05-zugferd-2-1.md)
* [🇫🇷 FACTURX 1.0.07.2 - ZUGFERD 2.3.2](facturx-1-0-07-2-zugferd-2-3-2.md)
* [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)

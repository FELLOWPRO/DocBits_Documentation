---
description: >-
  XRechnung has thirteen version labels from 1.0 to 3.0.2, each in CII and UBL.
  ZUGFeRD includes legacy profiles and 2.5 CII and UBL entries.
---

# Germany

Use this guide to see which e-invoice formats DocBits has configured for Germany, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Germany e-invoice.

[All countries and support scope](./)

## Variants and version limits

XRechnung has thirteen version labels from 1.0 to 3.0.2, each in CII and UBL. ZUGFeRD includes legacy profiles and 2.5 CII and UBL entries.

**Syntax:** CII / UBL / PDF + XML

Syntax, publication version and profile are different choices. Do not infer a Factur-X publication from the shared 1p0 marker.

## Formats and components

Every format in the table has all four components (recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

### XRechnung

Invoice formats by version. For versions 3.0, 3.0.1 and 3.0.2 the CII format also has a separate credit-note entry.

| Version | CII | UBL | CII credit note |
| --- | --- | --- | --- |
| 1.0 | Yes | Yes | - |
| 1.1 | Yes | Yes | - |
| 1.2 | Yes | Yes | - |
| 1.2.1 | Yes | Yes | - |
| 1.2.2 | Yes | Yes | - |
| 2.0 | Yes | Yes | - |
| 2.0.1 | Yes | Yes | - |
| 2.1 | Yes | Yes | - |
| 2.2 | Yes | Yes | - |
| 2.3 | Yes | Yes | - |
| 3.0 | Yes | Yes | Yes |
| 3.0.1 | Yes | Yes | Yes |
| 3.0.2 | Yes | Yes | Yes |

### XRechnung order documents

| Format | Document type |
| --- | --- |
| `XRECHNUNG ORDER` | Purchase order |
| `XRECHNUNG ORDER RESPONSE` | Order confirmation |

### ZUGFeRD and others

| Format | Document type |
| --- | --- |
| `EDNA UTILITY CII` | Invoice |
| `ZUGFERD 1.0 BASIC` | Invoice |
| `ZUGFERD 1.0 COMFORT` | Invoice |
| `ZUGFERD 1.0 EXTENDED` | Invoice |
| `ZUGFERD 2.2` | Invoice |
| `ZUGFERD 2.3.2` | Invoice |
| `ZUGFERD 2.4` | Invoice |
| `ZUGFERD 2.5 CII` | Invoice |
| `ZUGFERD 2.5 UBL` | Invoice |

<details>

<summary>Additional configuration labels</summary>

These labels have configuration entries but no standalone recognition rule. A generic family or identity refinement may select a compatible path. Their presence alone does not prove automatic detection of that publication or profile.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

For the rules on Factur-X and ZUGFeRD version numbers, see [Factur-X / ZUGFeRD: do not invent a publication version](README.md#factur-x--zugferd-do-not-invent-a-publication-version).

## Video walkthrough

This short video walks through the format selection and the configuration for Germany.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/en.mp4" %}

## Check a format in your organization

Keep the original XML (or the PDF with its embedded XML) and read the declared version or profile from it. Then open **Settings → Document Processing → Document Types → Invoice → E-Doc** and search for the exact format label from the table above. The general procedure, including testing and safe activation, is described in [Check a format in your organization](README.md#check-a-format-in-your-organization). What the components mean is explained under [Read the support matrix correctly](README.md#read-the-support-matrix-correctly).

## Related format reference

<details>

<summary>Detail pages for each format</summary>

* [🇩🇪 XRECHNUNG 1.0 CII](xrechnung-1-0-cii.md)
* [🇩🇪 XRECHNUNG 1.0 UBL](xrechnung-1-0-ubl.md)
* [🇩🇪 XRECHNUNG 1.1 CII](xrechnung-1-1-cii.md)
* [🇩🇪 XRECHNUNG 1.1 UBL](xrechnung-1-1-ubl.md)
* [🇩🇪 XRECHNUNG 1.2 CII](xrechnung-1-2-cii.md)
* [🇩🇪 XRECHNUNG 1.2 UBL](xrechnung-1-2-ubl.md)
* [🇩🇪 XRECHNUNG 1.2.1 CII](xrechnung-1-2-1-cii.md)
* [🇩🇪 XRECHNUNG 1.2.1 UBL](xrechnung-1-2-1-ubl.md)
* [🇩🇪 XRECHNUNG 1.2.2 CII](xrechnung-1-2-2-cii.md)
* [🇩🇪 XRECHNUNG 1.2.2 UBL](xrechnung-1-2-2-ubl.md)
* [🇩🇪 XRECHNUNG 2.0 CII](xrechnung-2-0-cii.md)
* [🇩🇪 XRECHNUNG 2.0 UBL](xrechnung-2-0-ubl.md)
* [🇩🇪 XRECHNUNG 2.0.1 CII](xrechnung-2-0-1-cii.md)
* [🇩🇪 XRECHNUNG 2.0.1 UBL](xrechnung-2-0-1-ubl.md)
* [🇩🇪 XRECHNUNG 2.1 CII](xrechnung-2-1-cii.md)
* [🇩🇪 XRECHNUNG 2.1 UBL](xrechnung-2-1-ubl.md)
* [🇩🇪 XRECHNUNG 2.2 CII](xrechnung-2-2-cii.md)
* [🇩🇪 XRECHNUNG 2.2 UBL](xrechnung-2-2-ubl.md)
* [🇩🇪 XRECHNUNG 2.3 CII](xrechnung-2-3-cii.md)
* [🇩🇪 XRECHNUNG 2.3 UBL](xrechnung-2-3-ubl.md)
* [🇩🇪 XRECHNUNG 3.0 CII](xrechnung-3-0-cii.md)
* [🇩🇪 XRECHNUNG 3.0 UBL](xrechnung-3-0-ubl.md)
* [🇩🇪 XRECHNUNG 3.0.1 CII](xrechnung-3-0-1-cii.md)
* [🇩🇪 XRECHNUNG 3.0.1 UBL](xrechnung-3-0-1-ubl.md)
* [🇩🇪 XRECHNUNG 3.0.2 CII](xrechnung-3-0-2-cii.md)
* [🇩🇪 XRECHNUNG 3.0.2 UBL](xrechnung-3-0-2-ubl.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 1.0 BASIC](zugferd-1-0-basic.md)
* [🇩🇪 ZUGFERD 1.0 COMFORT](zugferd-1-0-comfort.md)
* [🇩🇪 ZUGFERD 1.0 EXTENDED](zugferd-1-0-extended.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>

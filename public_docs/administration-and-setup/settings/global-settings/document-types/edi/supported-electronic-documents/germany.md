---
description: >-
  XRechnung has thirteen versions from 1.0 to 3.0.2, each in CII and UBL (26 version and syntax labels), plus separate CII credit-note entries for the last three versions.
  ZUGFeRD includes legacy profiles and 2.5 CII and UBL entries.
---

# Germany

Use this guide to see which e-invoice formats DocBits has configured for Germany, which versions and syntaxes the entries cover, and where to find them in the settings. It tells you what to check before you test an incoming Germany e-invoice.

[All countries and support scope](./)

## Variants and version limits

XRechnung has thirteen versions from 1.0 to 3.0.2, each in CII and UBL (26 labels). ZUGFeRD includes legacy profiles and 2.5 CII and UBL entries.

**Syntax:** CII / UBL / PDF + XML

Syntax, publication version and profile are different choices. Do not infer a Factur-X publication from the shared 1p0 marker.

## Formats and components

Every format in the table has all four components (Recognition, Transformation, Preview and Extraction Paths) configured. The document type is the type under which the configuration is looked up. A Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored document type.

### XRechnung

XRechnung is the German standard for electronic invoices to public bodies and their suppliers. It is based on EN 16931 and is available in two syntaxes, **CII** and **UBL**. DocBits has a format label for every version below in both syntaxes (26 labels). For versions 3.0, 3.0.1 and 3.0.2 the CII format also has a separate credit-note entry, so the total is 29 labels.

| Version | What it is | CII | UBL | CII credit note | Practical note |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Early release | Yes | Yes | - | Kept for legacy documents. |
| 1.1 | Early release | Yes | Yes | - | Kept for legacy documents. |
| 1.2 | Early release | Yes | Yes | - | Kept for legacy documents. |
| 1.2.1 | Early release | Yes | Yes | - | Kept for legacy documents. |
| 1.2.2 | Early release | Yes | Yes | - | Kept for legacy documents. |
| 2.0 | Major restructuring with updated validation rules | Yes | Yes | - | Previous generation. |
| 2.0.1 | Bug-fix release for 2.0 | Yes | Yes | - | Previous generation. |
| 2.1 | Enhanced Schematron validation rules | Yes | Yes | - | Previous generation. |
| 2.2 | Additional business rules | Yes | Yes | - | Previous generation. |
| 2.3 | Peppol alignment | Yes | Yes | - | Previous generation. |
| 3.0 | Current generation, aligned with the latest EN 16931 updates | Yes | Yes | Yes | Use for new documents unless your supplier sends an earlier version. |
| 3.0.1 | Maintenance release of 3.0 (corrections, updated business rules and Schematron validation) | Yes | Yes | Yes | Same family as 3.0. |
| 3.0.2 | Maintenance release of 3.0 (corrections, updated business rules and Schematron validation) | Yes | Yes | Yes | Same family as 3.0. |

The version a supplier used is declared inside the XML (customization identifier). Use the version in the file, not the one you expect, when you look for the matching format label. The format label you search for in Settings has the form `XRECHNUNG <version> <CII or UBL>`, for example `XRECHNUNG 3.0.2 UBL`.

Field mapping and configuration are described in the [XRechnung overview](../xrechnung/README.md) and [XRechnung Field Mapping](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Default previews

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Default DocBits preview of an XRechnung invoice in CII syntax"><figcaption><p>Default DocBits preview of an XRechnung CII invoice (the preview layout is the same for all versions).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Default DocBits preview of an XRechnung invoice in UBL syntax"><figcaption><p>Default DocBits preview of an XRechnung UBL invoice (the preview layout is the same for all versions).</p></figcaption></figure>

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

* [🇩🇪 XRECHNUNG, all versions 1.0 to 3.0.2 (CII and UBL)](germany.md#xrechnung)
* [ZUGFeRD overview and configuration](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>

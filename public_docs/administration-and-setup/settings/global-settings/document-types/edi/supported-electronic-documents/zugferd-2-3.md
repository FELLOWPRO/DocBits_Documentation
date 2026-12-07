---
description: ZUGFERD 2.3 electronic document support in DocBits
---

# 🇩🇪 ZUGFERD 2.3

{% hint style="info" %}
Check the country guide for version limits, effective configuration and the country explainer: [Germany](germany.md). Syntax, publication version and profile are different choices; a catalogue entry alone does not prove that every file or profile is processed.
{% endhint %}

| Property             | Value                  |
| -------------------- | ---------------------- |
| **Country / Region** | Germany                |
| **Document Types**   | Invoice, Credit Note   |
| **Format**           | CII (PDF/A-3 embedded) |
| **Standard**         | ZUGFeRD 2.3            |
| **Based On**         | EN 16931               |

ZUGFeRD 2.3, released in September 2024, is equivalent to Factur-X 1.0.07. It updates the CII XML to the D22B specification, adds improved validation rules, and introduces support for the XRechnung reference profile to meet German B2G requirements.

## Configuration

DocBits provides Preview, Field Extraction and Transformation entries for ZUGFeRD 2.3 under **Settings → Document Processing → Document Types → Invoice → E-Doc**. See [ZUGFeRD Configuration](../zugferd/configuration.md) for how to review or change them. These entries confirm available configuration, not successful processing of every file or profile. Test representative invoices and credit notes, required fields and the ERP export before productive use.

## Related

* [ZUGFeRD 2.3 field mapping](../zugferd/zugferd-2-3.md)
* [ZUGFeRD Configuration](../zugferd/configuration.md)
* [Supported Electronic Documents](./)

---
description: ZUGFERD 2.3.2 electronic document support in DocBits
---

# 🇩🇪 ZUGFERD 2.3.2

{% hint style="info" %}
Check the country guide for version limits, effective configuration and the country explainer: [Germany](germany.md). Syntax, publication version and profile are different choices; a catalogue entry alone does not prove that every file or profile is processed.
{% endhint %}

| Property             | Value                  |
| -------------------- | ---------------------- |
| **Country / Region** | Germany                |
| **Document Types**   | Invoice, Credit Note   |
| **Format**           | CII (PDF/A-3 embedded) |
| **Standard**         | ZUGFeRD 2.3.2          |
| **Based On**         | EN 16931               |

ZUGFeRD 2.3.2, released in November 2024, is equivalent to Factur-X 1.0.07.2. This maintenance release includes corrections to Schematron rules, updated code lists, and refined business rule validations.

## Configuration

DocBits provides Preview, Field Extraction and Transformation entries for ZUGFeRD 2.3.2 under **Settings → Document Processing → Document Types → Invoice → E-Doc**. See [ZUGFeRD Configuration](../zugferd/configuration.md) for how to review or change them. These entries confirm available configuration, not successful processing of every file or profile. Test representative invoices and credit notes, required fields and the ERP export before productive use.

## Related

* [Factur-X 1.0.07.2 / ZUGFeRD 2.3.2](facturx-1-0-07-2-zugferd-2-3-2.md)
* [ZUGFeRD 2.3.2 field mapping](../zugferd/zugferd-2-3-2.md)
* [ZUGFeRD Configuration](../zugferd/configuration.md)
* [Supported Electronic Documents](./)

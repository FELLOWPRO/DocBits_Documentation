---
description: ZUGFeRD 1.0 (Basic, Comfort, Extended) electronic document support in DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Check the country guide for version limits, effective configuration and the country explainer: [Germany](germany.md). Syntax, publication version and profile are different choices; a catalogue entry alone does not prove that every file or profile is processed.
{% endhint %}

| Property             | Value                                |
| -------------------- | ------------------------------------ |
| **Country / Region** | Germany                              |
| **Document Types**   | Invoice, Credit Note                 |
| **Format**           | CII (PDF/A-3 embedded)               |
| **Standard**         | ZUGFeRD 1.0                          |
| **Profiles**         | Basic, Comfort, Extended             |
| **Based On**         | ZUGFeRD 1.0 specification            |

ZUGFeRD 1.0 was the original German hybrid invoice standard, released in 2014. It embeds a CII XML file (ZUGFeRD-invoice.xml) within a PDF/A-3 document. This version predates the EN 16931 European norm and uses its own profile system. DocBits uses one ZUGFeRD 1.0 configuration for all three profiles.

## Profiles

| Profile  | What it adds                                                                                                       |
| -------- | ------------------------------------------------------------------------------------------------------------------ |
| Basic    | Essential invoice data: invoice number, date, seller and buyer, line items and tax totals.                         |
| Comfort  | Extends Basic with additional fields such as payment terms, delivery information and detailed tax breakdowns.     |
| Extended | The most comprehensive profile; adds industry-specific extensions on top of Basic and Comfort.                     |

The more complete the profile, the more fields DocBits can fill automatically. Fields that a profile does not contain stay empty and must be completed manually or by rules.

## Configuration

DocBits provides Preview, Field Extraction and Transformation entries for ZUGFeRD 1.0 under **Settings → Document Processing → Document Types → Invoice → E-Doc**. See [ZUGFeRD Configuration](../zugferd/configuration.md) for how to review or change them. These entries confirm available configuration, not successful processing of every file. Test representative invoices and credit notes, required fields and the ERP export before productive use.

## Related

* [ZUGFeRD 1.0 field mapping](../zugferd/zugferd-1-0.md)
* [ZUGFeRD Configuration](../zugferd/configuration.md)
* [Supported Electronic Documents](./)

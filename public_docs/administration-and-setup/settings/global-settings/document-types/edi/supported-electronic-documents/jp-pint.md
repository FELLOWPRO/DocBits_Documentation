---
description: JP PINT electronic document support in DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Before you rely on this format.** Self-billing is a business-process variant, not a language choice. Check the customization identifier and the configured variant. Country overview: [Japan](japan.md).
{% endhint %}

| Property             | Value                                          |
| -------------------- | ---------------------------------------------- |
| **Country / Region** | Japan                                          |
| **Document Types**   | Invoice                                        |
| **Format**           | UBL 2.1 XML                                    |
| **Standard**         | JP PINT (Peppol International Model for Japan) |

JP PINT is the Japanese implementation of the Peppol International (PINT) invoice model. It adapts the global Peppol standard to Japanese business requirements, including support for the Qualified Invoice System (適格請求書) introduced under the revised Consumption Tax Act.

## Self-billing

DocBits also has a **JP PINT Self-Billing** entry for the self-billing variant. In self-billing the buyer issues the invoice on behalf of the supplier, as permitted under specific conditions in Japanese tax law. It follows the same JP PINT structure with reversed party roles and is shown in DocBits as a Self-Billed Invoice. Self-billing is a business-process variant, not a language choice: check the customization identifier in your file to see which variant applies.

## Where to find it

Open **Settings → Document Processing → Document Types**, select the document type and open **E-Doc**. There you see the three steps DocBits runs for this format (Transformation, Extraction paths, Preview). See [Electronic documents and EDI configuration](../README.md).

## What DocBits provides

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

These are the steps DocBits provides for this format. They do not certify a digital signature or acceptance by a tax authority or network. Test representative files from your own trading partners before go-live.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="JP PINT invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Japan JP PINT invoice</p></figcaption></figure>

## Related

* [Japan](japan.md)
* [Supported Electronic Documents](./)

---
description: KOREA E-TAX INVOICE electronic document support in DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Before you rely on this format.** The labels do not name a release. Match the actual XML structure and do not treat extraction as proof of tax-platform acceptance. Country overview: [South Korea](korea.md).
{% endhint %}

| Property             | Value                              |
| -------------------- | ---------------------------------- |
| **Country / Region** | South Korea                        |
| **Document Types**   | Tax Invoice                        |
| **Format**           | XML                                |
| **Standard**         | Korean E-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice is the electronic tax invoice standard operated by the National Tax Service (NTS) through the HomeTax system. Businesses must issue electronic tax invoices for B2B transactions and transmit them to the NTS. The format includes the business registration number, tax amount breakdown, and the NTS approval number.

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

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Korea e-Tax Invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Korea e-Tax Invoice</p></figcaption></figure>

## Related

* [Korea NTS](korea-nts.md) (broader NTS document family, including cash receipts)
* [Supported Electronic Documents](./)

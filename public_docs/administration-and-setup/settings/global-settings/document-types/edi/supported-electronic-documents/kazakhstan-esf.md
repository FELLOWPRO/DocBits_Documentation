---
description: KAZAKHSTAN ESF electronic document support in DocBits
---

# 🇰🇿 KAZAKHSTAN ESF

{% hint style="info" %}
**Before you rely on this format.** The label does not state a release. Confirm the actual XML schema and do not infer tax-platform transmission from extraction support. Country overview: [Kazakhstan](kazakhstan.md).
{% endhint %}

| Property             | Value                                                |
| -------------------- | ---------------------------------------------------- |
| **Country / Region** | Kazakhstan                                           |
| **Document Types**   | Invoice                                              |
| **Format**           | XML                                                  |
| **Standard**         | ESF (Электронные счета-фактуры / Electronic Invoice) |

Kazakhstan ESF (Электронные счета-фактуры) is the electronic invoice system operated by the Committee of State Revenues. All VAT-registered businesses must issue electronic invoices through the ESF information system. Documents include the BIN/IIN tax identification, VAT calculations, and are digitally signed.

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

<figure><img src="../../../../../../.gitbook/assets/kazakhstan-esf-preview.png" alt="Kazakhstan ESF invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Kazakhstan ESF invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)

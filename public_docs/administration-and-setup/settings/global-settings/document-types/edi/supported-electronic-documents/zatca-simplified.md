---
description: ZATCA SIMPLIFIED electronic document support in DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
ZATCA is Saudi Arabia's tax authority (Zakat, Tax and Customs Authority). DocBits reads, previews and maps ZATCA UBL 2.1 XML files. It does not sign invoices, clear them with ZATCA or report them to ZATCA; those steps stay with the issuer's system. For the four ZATCA labels and the configuration check see the country guide: [Saudi Arabia](saudi-arabia.md).
{% endhint %}

| Property             | Value                        |
| -------------------- | ---------------------------- |
| **Country / Region** | Saudi Arabia                 |
| **Document Types**   | Simplified Tax Invoice       |
| **Format**           | UBL 2.1 XML                  |
| **Standard**         | ZATCA Simplified Tax Invoice |

ZATCA Simplified Tax Invoice is used for B2C transactions in Saudi Arabia where the total amount (including VAT) does not exceed SAR 1,000. Unlike standard tax invoices, simplified invoices do not require buyer identification but must include a QR code with the TLV-encoded seller information, VAT amount, and timestamp. Simplified invoices are reported to ZATCA after issuance, within 24 hours; standard invoices are cleared before they are shared (see [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Support Status

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="ZATCA Simplified invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Saudi Arabia ZATCA Simplified invoice</p></figcaption></figure>

## Related

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Saudi Arabia country guide](saudi-arabia.md)
* [Supported Electronic Documents](./)

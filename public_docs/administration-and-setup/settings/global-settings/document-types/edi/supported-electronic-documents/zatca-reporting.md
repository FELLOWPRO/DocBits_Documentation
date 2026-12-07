---
description: ZATCA REPORTING electronic document support in DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
ZATCA is Saudi Arabia's tax authority (Zakat, Tax and Customs Authority). DocBits reads, previews and maps ZATCA UBL 2.1 XML files. It does not sign invoices, clear them with ZATCA or report them to ZATCA; those steps stay with the issuer's system. For the four ZATCA labels and the configuration check see the country guide: [Saudi Arabia](saudi-arabia.md).
{% endhint %}

| Property             | Value |
| -------------------- | ----- |
| **Country / Region** | Saudi Arabia |
| **Document Types**   | Reported Invoice |
| **Format**           | UBL 2.1 XML |
| **Standard**         | ZATCA Reporting (Phase 2 Integration) |

ZATCA Reporting is the label for invoices handled in the Phase 2 (integration) process, in which invoices are submitted to the ZATCA platform. "Reported invoice" describes the processing status of an invoice, not a separate invoice type.

## What differs from the other variants

* Simplified invoices (business-to-consumer, see [ZATCA SIMPLIFIED](zatca-simplified.md)) are reported to ZATCA after issuance, within 24 hours.
* Standard invoices (business-to-business, see [ZATCA TAX INVOICE](zatca-tax-invoice.md)) are cleared through the ZATCA platform before they are shared with the buyer.

DocBits reads the XML of a reported invoice and extracts its fields. Whether an invoice was actually cleared or reported is not checked by DocBits.

## Support Status

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="ZATCA Reporting invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Saudi Arabia ZATCA Reporting invoice</p></figcaption></figure>

## Related

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Saudi Arabia country guide](saudi-arabia.md)
* [Supported Electronic Documents](./)

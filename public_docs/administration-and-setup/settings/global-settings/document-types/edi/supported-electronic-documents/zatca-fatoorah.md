---
description: ZATCA FATOORAH electronic document support in DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
ZATCA is Saudi Arabia's tax authority (Zakat, Tax and Customs Authority). DocBits reads, previews and maps ZATCA UBL 2.1 XML files. It does not sign invoices, clear them with ZATCA or report them to ZATCA; those steps stay with the issuer's system. For the four ZATCA labels and the configuration check see the country guide: [Saudi Arabia](saudi-arabia.md).
{% endhint %}

| Property             | Value |
| -------------------- | ----- |
| **Country / Region** | Saudi Arabia |
| **Document Types**   | Invoice (Fatoorah) |
| **Format**           | UBL 2.1 XML |
| **Standard**         | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

"Fatoorah" is the name of ZATCA's e-invoicing platform and programme in Saudi Arabia, not a separate invoice type. Phase 1 (generation of e-invoices) became mandatory in December 2022; Phase 2 (integration) requires real-time reporting to the ZATCA platform.

## When to use this entry

Use `ZATCA FATOORAH` for UBL 2.1 invoices from Saudi suppliers that DocBits recognizes under this label. Which kind of invoice a file is depends on the variant: use [ZATCA TAX INVOICE](zatca-tax-invoice.md) for standard (business-to-business) invoices, [ZATCA SIMPLIFIED](zatca-simplified.md) for simplified (business-to-consumer) invoices and [ZATCA REPORTING](zatca-reporting.md) for the reported-invoice variant. If you are unsure which label applies to your files, test a representative file and check the result under Settings → Document Types → E-Doc.

## Support Status

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

## Related

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Saudi Arabia country guide](saudi-arabia.md)
* [Supported Electronic Documents](./)

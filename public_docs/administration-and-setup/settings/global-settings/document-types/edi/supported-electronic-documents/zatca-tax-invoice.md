---
description: ZATCA TAX INVOICE electronic document support in DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
ZATCA is Saudi Arabia's tax authority (Zakat, Tax and Customs Authority). DocBits reads, previews and maps ZATCA UBL 2.1 XML files. It does not sign invoices, clear them with ZATCA or report them to ZATCA; those steps stay with the issuer's system. For the four ZATCA labels and the configuration check see the country guide: [Saudi Arabia](saudi-arabia.md).
{% endhint %}

| Property             | Value |
| -------------------- | ----- |
| **Country / Region** | Saudi Arabia |
| **Document Types**   | Standard Tax Invoice |
| **Format**           | UBL 2.1 XML |
| **Standard**         | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice is the standard business-to-business (B2B) tax invoice in the Saudi Arabian e-invoicing system. It requires complete buyer and seller identification (including VAT registration numbers) and detailed line items with VAT calculations. The issuer must clear it through the ZATCA platform before sharing it with the buyer.

Simplified business-to-consumer invoices use [ZATCA SIMPLIFIED](zatca-simplified.md) instead.

## Support Status

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

## Related

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Saudi Arabia country guide](saudi-arabia.md)
* [Supported Electronic Documents](./)

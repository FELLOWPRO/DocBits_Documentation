---
description: VIETNAM E-INVOICE electronic document support in DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

{% hint style="info" %}
Vietnamese e-invoices come from different invoicing providers and tax platforms, and their XML structure can differ. The label does not name a release, so check the namespace and schema of the file you receive. For configuration checks see the country guide: [Vietnam](vietnam.md).
{% endhint %}

| Property             | Value                                                 |
| -------------------- | ----------------------------------------------------- |
| **Country / Region** | Vietnam                                               |
| **Document Types**   | Invoice                                               |
| **Format**           | XML                                                   |
| **Standard**         | Vietnamese E-Invoice (Decree 123/2020, Circular 78/2021) |

Vietnam E-Invoice is the electronic invoicing standard mandated by the General Department of Taxation under Decree 123/2020 and Circular 78/2021. Businesses in Vietnam issue e-invoices that are transmitted to and validated by the tax authority's system, and each invoice carries a unique verification code. Use this entry for XML e-invoices received from Vietnamese suppliers. DocBits reads the invoice data from the XML file.

## Support Status

| Component        | Status      |
| ---------------- | ----------- |
| Preview          | ✅ Supported |
| Field Extraction | ✅ Supported |
| Transformation   | ✅ Supported |

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Vietnam E-Invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Vietnam E-Invoice</p></figcaption></figure>

## Related

* [Vietnam country guide](vietnam.md)
* [Supported Electronic Documents](./)

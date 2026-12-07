---
description: URUGUAY E-NOTA CREDITO electronic document support in DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Use this entry for credit notes issued in Uruguay's CFE system. For the full list of Uruguay formats, versions and the configuration check, see the country guide: [Uruguay](uruguay.md).
{% endhint %}

| Property             | Value                            |
| -------------------- | -------------------------------- |
| **Country / Region** | Uruguay                          |
| **Document Types**   | Credit Note (e-Nota de Crédito)  |
| **Format**           | XML                              |
| **Standard**         | e-Nota de Crédito (CFE Type 112) |

Uruguay e-Nota de Crédito is the electronic credit note within the CFE system, identified by type code 112. It is used to adjust or cancel previously issued e-Facturas and must reference the original document.

## What DocBits does with it

DocBits recognizes the document as a credit note (dedicated classification). Field extraction, transformation and preview use the shared invoice paths; there is no separate credit-note bundle for this label. Before relying on it, check that the effective invoice or credit-note mapping in your organization produces the right values (amounts, tax, reference to the original e-Factura) with a representative file. The related [URUGUAY E-FACTURA](uruguay-e-factura.md) entry covers the invoice itself.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Uruguay e-Nota de Crédito (credit note) preview in DocBits"><figcaption><p>Default DocBits preview for a Uruguay e-Nota de Crédito</p></figcaption></figure>

## Related

* [Uruguay country guide](uruguay.md)
* [URUGUAY E-FACTURA](uruguay-e-factura.md)
* [Supported Electronic Documents](./)

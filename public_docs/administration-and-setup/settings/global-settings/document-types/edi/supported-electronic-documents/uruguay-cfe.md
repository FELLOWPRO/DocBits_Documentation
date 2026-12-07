---
description: URUGUAY CFE electronic document support in DocBits (generic, CFE 24, CFE 25 and e-Factura)
---

# 🇺🇾 URUGUAY CFE

Use this page when Uruguayan suppliers send electronic tax documents (CFE) as XML. DocBits reads the XML and uses it for the preview and the invoice fields. This page covers the generic CFE entry, schema versions 24 and 25, and e-Factura.

{% hint style="info" %}
Confirm the CFE schema version of your file and use the matching entry. Reading a file does not submit anything to the DGI, and a successfully read file is not proof that the DGI has accepted it.
{% endhint %}

| Property             | Value                                        |
| -------------------- | -------------------------------------------- |
| **Country / Region** | Uruguay                                      |
| **Document Types**   | e-Invoice, e-Ticket, Credit Note, Debit Note |
| **Format**           | XML                                          |
| **Standard**         | CFE (Comprobante Fiscal Electrónico)         |

The credit note document type has its own page: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Entries and versions

| Exact format label  | Meaning                                                                                                                                                                                                                 | Document types                               |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `URUGUAY CFE`       | Generic entry. CFE is the Uruguayan electronic tax document standard regulated by the DGI (Dirección General Impositiva). It covers e-Factura (type 111), e-Ticket (type 101) and their credit and debit note variants. | e-Invoice, e-Ticket, Credit Note, Debit Note |
| `URUGUAY CFE 24`    | Schema version 24. Used by many existing documents; includes the fields required by the DGI, such as the CAE (Código de Autorización Electrónico).                                                                      | e-Invoice, Credit Note                       |
| `URUGUAY CFE 25`    | Schema version 25, with updated validation rules and field requirements for documents submitted to the DGI.                                                                                                             | e-Invoice, Credit Note                       |
| `URUGUAY E-FACTURA` | The electronic invoice document type within CFE (type 111), used for formal B2B transactions between RUT-registered entities.                                                                                           | e-Invoice                                    |

## How DocBits handles it

For invoices, each entry has classification, transformation, preview and extraction paths. The [Uruguay guide](uruguay.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: for `URUGUAY E-FACTURA` and `URUGUAY E-NOTA CREDITO` the rule list only has a classification entry for credit notes. No dedicated transformation, preview or extraction component was reported for credit notes. A shared or fallback mapping can apply, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Uruguay CFE invoice preview in DocBits"><figcaption><p>Default DocBits preview of a Uruguay CFE invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Uruguay guide](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)

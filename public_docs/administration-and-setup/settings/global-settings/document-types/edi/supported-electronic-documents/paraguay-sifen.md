---
description: PARAGUAY SIFEN electronic document support in DocBits (DTE, SIFEN and SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Use this page when Paraguayan suppliers send electronic invoices as XML. DocBits reads the XML and uses it for the preview and the invoice fields. This page covers the entries DTE, SIFEN and SIFEN 150.

{% hint style="info" %}
The three entries are not interchangeable, so check which one matches your file. Reading a file does not submit anything to SIFEN, and a successfully read file is not proof that SIFEN has accepted it.
{% endhint %}

| Property             | Value                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------------------ |
| **Country / Region** | Paraguay                                                                                               |
| **Document Types**   | Invoice, Credit Note, Debit Note, Withholding                                                          |
| **Format**           | XML                                                                                                    |
| **Standard**         | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |



## Entries and versions

| Exact format label   | Meaning                                                                                                                                                                                              | Document types                                |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| `PARAGUAY DTE`       | Paraguayan electronic tax document (DTE), regulated by the Subsecretaría de Estado de Tributación (SET). Covers electronic invoices and credit notes with RUC tax identification and tax categories. | Invoice, Credit Note                          |
| `PARAGUAY SIFEN`     | SIFEN is the national integrated electronic invoicing system operated by SET. Electronic documents are submitted to SIFEN for validation and receive a unique control code (CDC).                    | Invoice, Credit Note, Debit Note, Withholding |
| `PARAGUAY SIFEN 150` | Schema version 150 of SIFEN, with updated validation rules and field requirements.                                                                                                                   | Invoice, Credit Note                          |

## How DocBits handles it

For invoices, each entry has classification, transformation, preview and extraction paths. The [Paraguay guide](paraguay.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: for `PARAGUAY DTE` and `PARAGUAY SIFEN` the rule list only has a classification entry for credit notes, and `PARAGUAY SIFEN 150` has none. No dedicated transformation, preview or extraction component was reported for credit notes. A shared or fallback mapping can apply, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Paraguay SIFEN invoice preview in DocBits"><figcaption><p>Default DocBits preview of a Paraguay SIFEN invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Paraguay guide](paraguay.md)

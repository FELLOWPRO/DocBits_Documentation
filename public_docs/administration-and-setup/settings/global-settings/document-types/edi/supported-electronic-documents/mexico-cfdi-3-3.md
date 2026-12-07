---
description: MEXICO CFDI 3.3 electronic document support in DocBits
---

# 🇲🇽 MEXICO CFDI 3.3

Use this page for Mexican CFDI files of version 3.3. This version has been superseded by [CFDI 4.0](mexico-cfdi-4-0.md); you will mainly meet it on historical invoices.

{% hint style="info" %}
Check the namespace, the version and the `TipoDeComprobante` attribute of the file to see which document type and version you have. A credit note is not recognised by a negative amount alone. Reading a file does not submit anything to SAT, and a successfully read file is not proof that SAT has accepted it.
{% endhint %}

| Property             | Value                                              |
| -------------------- | -------------------------------------------------- |
| **Country / Region** | Mexico                                             |
| **Document Types**   | Invoice, Credit Note, Payment Receipt              |
| **Format**           | XML                                                |
| **Standard**         | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 is the previous generation of the Mexican digital tax receipt standard issued by the SAT (Servicio de Administración Tributaria). While superseded by CFDI 4.0, many historical invoices still use this version. It includes the UUID (folio fiscal), RFC identifiers, and IEPS/IVA tax calculations.

## How DocBits handles it

DocBits has a dedicated format entry for this standard (exact label: `MEXICO CFDI 3.3`). For invoices, classification, transformation, preview and extraction paths are available. The [Mexico guide](mexico.md) lists the exact configuration components. You can check or override the mapping under **Settings → Document Processing → Document Types → E-Doc**; your organization's settings take precedence over the defaults.

## Limits

* Credit notes: the rule list has no separate credit-note entry for this format. A transformation can classify a credit note through the invoice mapping, so test a representative credit note before relying on it.

## Default Preview

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Mexico CFDI 3.3 invoice preview in DocBits"><figcaption><p>Default DocBits preview for a Mexico CFDI 3.3 invoice</p></figcaption></figure>

## Related

* [Supported Electronic Documents](./)
* [Mexico guide](mexico.md)

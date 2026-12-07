---
description: >-
  Ecuador SRI (Factura Electrónica, SRI 1.0.0 – 2.1.0) electronic document
  support in DocBits
---

# 🇪🇨 ECUADOR SRI

{% hint style="info" %}
**Before you rely on this format.** The credit-note classification entry has no dedicated extraction bundle in the inspected status. Check the effective mapping and the source document type. Country overview: [Ecuador](ecuador.md).
{% endhint %}

| Property             | Value                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------- |
| **Country / Region** | Ecuador                                                                                        |
| **Document Types**   | Factura (Invoice), Nota de Crédito, Nota de Débito, Guía de Remisión, Comprobante de Retención |
| **Format**           | XML                                                                                            |
| **Standard**         | SRI (Servicio de Rentas Internas)                                                              |
| **Locale**           | `es_EC`                                                                                        |

The Ecuador SRI electronic invoice standard is issued under the authority of the Servicio de Rentas Internas (SRI), Ecuador's tax authority. Documents use a proprietary XML format with a `<factura id="comprobante" version="X.X.X">` root element. DocBits auto-detects the version from the `version` attribute and the document type from `codDoc`:

| version attribute | Document Type                   |
| ----------------- | ------------------------------- |
| `1.0.0`           | SRI 1.0.0                       |
| `1.1.0`           | SRI 1.1.0                       |
| `2.0.0`           | SRI 2.0.0                       |
| `2.1.0`           | SRI 2.1.0 / FACTURA ELECTRONICA |

The invoice number is a composite of three fields: `estab-ptoEmi-secuencial` (e.g. `001-001-000000001`). The `claveAcceso` is a 49-digit access key issued by SRI for document authentication. Ecuador uses the **US Dollar (USD)** as its official currency.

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

<figure><img src="../../../../../../.gitbook/assets/ecuador-sri-preview.png" alt="Ecuador SRI Factura preview in DocBits"><figcaption><p>Default DocBits preview for an Ecuador SRI Factura Electrónica (version 2.1.0)</p></figcaption></figure>

## Field Mapping

The tables show where DocBits reads each value in the XML file (the XPath column). Most readers only need the first and last column: the DocBits field and its note.

### Header Fields

| DocBits Field      | Source XML Element                                  | Notes                                          |
| ------------------ | --------------------------------------------------- | ---------------------------------------------- |
| `invoice_id`       | `estab` + `ptoEmi` + `secuencial`                   | Composite: `001-001-000000001`                 |
| `invoice_date`     | `infoFactura/fechaEmision`                          | Date format `DD/MM/YYYY`                       |
| `due_date`         | `infoFactura/pagos/pago/plazo` + `unidadTiempo`     | Payment term (e.g. `30 dias`)                  |
| `currency`         | Fixed: `USD`                                        | Always US Dollar (Ecuador's official currency) |
| `invoice_type`     | Fixed: `Factura`                                    | Document type label                            |
| `net_amount`       | `infoFactura/totalSinImpuestos`                     | Net total excl. VAT                            |
| `tax_amount`       | `infoFactura/totalConImpuestos/totalImpuesto/valor` | VAT amount (IVA)                               |
| `total_amount`     | `infoFactura/importeTotal`                          | Total amount incl. VAT                         |
| `supplier_name`    | `infoTributaria/razonSocial`                        | Issuer company name                            |
| `supplier_id`      | `infoTributaria/ruc`                                | RUC — 13-digit taxpayer ID                     |
| `supplier_tax_id`  | `infoTributaria/ruc`                                | RUC (same as supplier\_id)                     |
| `supplier_address` | `infoTributaria/dirMatriz`                          | Issuer headquarters address                    |
| `payment_terms`    | `infoFactura/pagos/pago/formaPago`                  | SRI payment method code                        |
| `buyer_name`       | `infoFactura/razonSocialComprador`                  | Buyer company name                             |
| `buyer_id`         | `infoFactura/identificacionComprador`               | Buyer RUC or CI                                |

### Line Item Table (`INVOICE_TABLE`)

Row path: `detalles/detalle`

| Column        | Source XML Element          | Notes                    |
| ------------- | --------------------------- | ------------------------ |
| `POSITION`    | Sequential index            | 1-based line number      |
| `DESCRIPTION` | `descripcion`               | Item description         |
| `QUANTITY`    | `cantidad`                  | Quantity                 |
| `UNIT_PRICE`  | `precioUnitario`            | Unit price excl. VAT     |
| `VAT_RATE`    | `impuestos/impuesto/tarifa` | VAT rate in % (e.g. 15%) |
| `VAT`         | `impuestos/impuesto/valor`  | VAT amount per line      |
| `NET_AMOUNT`  | `precioTotalSinImpuesto`    | Line total excl. VAT     |

## Classification Rules

DocBits detects Ecuador SRI documents by matching the root element and version attribute:

| Electronic Document Type          | Pattern                                      |
| --------------------------------- | -------------------------------------------- |
| ECUADOR SRI / FACTURA ELECTRONICA | `<factura id="comprobante"` (any version)    |
| ECUADOR SRI 1.0.0                 | `<factura id="comprobante" version="1.0.0">` |
| ECUADOR SRI 1.1.0                 | `<factura id="comprobante" version="1.1.0">` |
| ECUADOR SRI 2.0.0                 | `<factura id="comprobante" version="2.0.0">` |
| ECUADOR SRI 2.1.0                 | `<factura id="comprobante" version="2.1.0">` |

The root element is `<factura>` with `id="comprobante"`. The `version` attribute determines the specific SRI version. Classification uses the **first-match-wins** principle, sorted by pattern length (longest/most-specific first).

## Related

* [Currently Supported E-Invoice Standards](https://github.com/Fellow-Consulting-AG/docbits/tree/main/readme/administration-and-setup/settings/global-settings/document-types/currently-supported-e-invoice-standards/README.md)
* [Supported Electronic Documents](./)

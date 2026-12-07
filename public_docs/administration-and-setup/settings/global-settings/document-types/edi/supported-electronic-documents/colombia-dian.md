---
description: >-
  Colombia DIAN electronic document support in DocBits (Factura Electrónica,
  Documento Soporte)
---

# 🇨🇴 COLOMBIA DIAN

{% hint style="info" %}
**Before you rely on this format.** The credit-note classification entry has no dedicated extraction bundle in the inspected status. Confirm the effective mapping instead of inferring support from the invoice entry. Country overview: [Colombia](colombia.md).
{% endhint %}

| Property             | Value                                                                           |
| -------------------- | ------------------------------------------------------------------------------- |
| **Country / Region** | Colombia                                                                        |
| **Document Types**   | Invoice (Factura Electrónica), Credit Note (Nota de Crédito), Documento Soporte |
| **Format**           | XML (UBL 2.1)                                                                   |
| **Standard**         | DIAN 2.1 (Dirección de Impuestos y Aduanas Nacionales)                          |
| **Locale**           | `es_CO`                                                                         |

The Colombian electronic invoicing standard is regulated by the **DIAN** (Dirección de Impuestos y Aduanas Nacionales). It is based on UBL 2.1 with DIAN-specific extensions (`sts:DianExtensions`). DocBits detects Colombia DIAN documents via the DIAN namespace and routes by `CustomizationID`:

| CustomizationID | Document Type                                      |
| --------------- | -------------------------------------------------- |
| 10              | Factura Electrónica de Venta (FACTURA ELECTRONICA) |
| 20              | Nota de Crédito (Credit Note)                      |
| 91              | Nota de Crédito por devolución                     |
| 92              | Nota de Débito                                     |
| DS              | Documento Soporte (DOCUMENTO SOPORTE)              |

The DIAN identifier (**NIT** — Número de Identificación Tributaria) uses `schemeID="31"` in the UBL `CompanyID` element.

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

<figure><img src="../../../../../../.gitbook/assets/colombia-dian-preview.png" alt="Colombia DIAN Factura Electrónica preview in DocBits"><figcaption><p>Default DocBits preview for a COLOMBIA FACTURA ELECTRONICA (CustomizationID 10)</p></figcaption></figure>

## Field Mapping

The tables show where DocBits reads each value in the XML file (the XPath column). Most readers only need the first and last column: the DocBits field and its note.

### Header Fields

| DocBits Field   | Source XML Element                                  | Notes                                             |
| --------------- | --------------------------------------------------- | ------------------------------------------------- |
| `invoice_id`    | `cbc:ID`                                            | Invoice number with prefix (e.g. `SETP990000001`) |
| `invoice_date`  | `cbc:IssueDate`                                     | Issue date (ISO 8601)                             |
| `due_date`      | `cbc:DueDate`                                       | Payment due date                                  |
| `currency`      | `cbc:DocumentCurrencyCode`                          | Always `COP` (Colombian Peso)                     |
| `total_amount`  | `cac:LegalMonetaryTotal/cbc:PayableAmount`          | Total payable incl. IVA                           |
| `net_amount`    | `cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount`     | Net amount excl. IVA                              |
| `tax_amount`    | `cac:TaxTotal/cbc:TaxAmount`                        | Total IVA amount (standard rate 19%)              |
| `supplier_name` | `cac:AccountingSupplierParty//cbc:RegistrationName` | Supplier legal name                               |
| `supplier_id`   | `cac:AccountingSupplierParty//cbc:CompanyID`        | Supplier NIT (schemeID=31)                        |
| `buyer_name`    | `cac:AccountingCustomerParty//cbc:RegistrationName` | Buyer legal name                                  |
| `buyer_id`      | `cac:AccountingCustomerParty//cbc:CompanyID`        | Buyer NIT (schemeID=31)                           |

### Line Item Table (`INVOICE_TABLE`)

Row path: `cac:InvoiceLine` (or `cac:CreditNoteLine`)

| Column        | Source XML Element          | Notes                             |
| ------------- | --------------------------- | --------------------------------- |
| `POSITION`    | `cbc:ID`                    | Line number                       |
| `DESCRIPTION` | `cac:Item/cbc:Description`  | Product or service description    |
| `QUANTITY`    | `cbc:InvoicedQuantity`      | Quantity with unit code attribute |
| `UNIT_PRICE`  | `cac:Price/cbc:PriceAmount` | Unit price excl. IVA              |
| `NET_AMOUNT`  | `cbc:LineExtensionAmount`   | Line total excl. IVA              |

## Classification Rules

DocBits detects Colombia DIAN documents by the DIAN namespace string:

| Electronic Document Type     | Pattern                                                                                    |
| ---------------------------- | ------------------------------------------------------------------------------------------ |
| COLOMBIA FACTURA ELECTRONICA | `http://www.dian.gov.co/contratos/facturaelectronica/v1/Structures` + `DianExtensions`     |
| COLOMBIA DOCUMENTO SOPORTE   | `http://www.dian.gov.co/contratos/facturaelectronica/v1/Structures` + `CustomizationID=DS` |

The root element is `<Invoice>` (UBL 2.1) for invoices, `<CreditNote>` for credit notes. All documents include a `<sts:DianExtensions>` block with DIAN authorization data (`InvoiceAuthorization`, `CUFE`/`CUDE` UUID, QR code).

## Related

* [Currently Supported E-Invoice Standards](https://github.com/Fellow-Consulting-AG/docbits/tree/main/readme/administration-and-setup/settings/global-settings/document-types/currently-supported-e-invoice-standards/README.md)
* [Supported Electronic Documents](./)

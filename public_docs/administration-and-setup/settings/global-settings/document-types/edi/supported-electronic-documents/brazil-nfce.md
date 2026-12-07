---
description: BRAZIL NFC-E electronic document support in DocBits
---

# 🇧🇷 BRAZIL NFC-E

{% hint style="info" %}
**Before you rely on this format.** Brazil has several document families with different schemas: NF-e (goods, model 55), NFC-e (retail, model 65), CT-e (transport, model 57) and NFS-e (services). Choose the page that matches the model code or namespace of your file. Country overview: [Brazil](brazil.md).
{% endhint %}

| Property             | Value                                                   |
| -------------------- | ------------------------------------------------------- |
| **Country / Region** | Brazil                                                  |
| **Document Types**   | Consumer Invoice (Nota Fiscal de Consumidor Eletrônica) |
| **Format**           | XML                                                     |
| **Standard**         | NFC-e 4.0 (retail / point-of-sale consumer invoice)     |
| **Locale**           | `pt_BR`                                                 |

NFC-e (Nota Fiscal de Consumidor Eletrônica, `<mod>65</mod>`) is the Brazilian electronic invoice for retail sales to end consumers. It shares the NF-e XML schema (`nfeProc` namespace) but uses model code 65. NFC-e documents typically carry a CPF (individual tax ID) for the buyer instead of a CNPJ, and do not include PIS/COFINS per line for simple retail transactions.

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

<figure><img src="../../../../../../.gitbook/assets/brazil-nfe-preview.png" alt="Example preview of a Brazilian NF-e in DocBits"><figcaption><p>Example preview of a Brazilian NF-e. NFC-e shares the NF-e XML schema, so DocBits renders it with the same kind of layout.</p></figcaption></figure>

## Field Mapping

The tables show where DocBits reads each value in the XML file (the XPath column). Most readers only need the first and last column: the DocBits field and its note.

### Header Fields

| DocBits Field   | Source XPath                                               | Notes                    |
| --------------- | ---------------------------------------------------------- | ------------------------ |
| `invoice_id`    | `//*[local-name()='ide']/*[local-name()='nNF']`            | Nota Fiscal number       |
| `invoice_date`  | `//*[local-name()='ide']/*[local-name()='dhEmi']`          | ISO 8601 with BRT offset |
| `currency`      | Fixed: `BRL`                                               | Always Brazilian Real    |
| `total_amount`  | `//*[local-name()='ICMSTot']/*[local-name()='vNF']`        | Total NFC-e value        |
| `net_amount`    | `//*[local-name()='ICMSTot']/*[local-name()='vProd']`      | Products subtotal        |
| `tax_amount`    | `//*[local-name()='ICMSTot']/*[local-name()='vICMS']`      | ICMS tax total           |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']`         | Retailer name            |
| `supplier_id`   | `//*[local-name()='emit']/*[local-name()='CNPJ']` or `CPF` | CNPJ or CPF              |
| `buyer_name`    | `//*[local-name()='dest']/*[local-name()='xNome']`         | Consumer name            |
| `buyer_id`      | `//*[local-name()='dest']/*[local-name()='CPF']` or `CNPJ` | CPF (individual) or CNPJ |

### Line Item Table (`INVOICE_TABLE`)

Row path: `//*[local-name()='det']`

| Column         | Relative XPath                                                              | Notes                      |
| -------------- | --------------------------------------------------------------------------- | -------------------------- |
| `POSITION`     | `@nItem`                                                                    | Item sequence number       |
| `ITEM_CODE`    | `*[local-name()='prod']/*[local-name()='cProd']`                            | Product code               |
| `DESCRIPTION`  | `*[local-name()='prod']/*[local-name()='xProd']`                            | Product description        |
| `NCM_CODE`     | `*[local-name()='prod']/*[local-name()='NCM']`                              | NCM customs classification |
| `CFOP_CODE`    | `*[local-name()='prod']/*[local-name()='CFOP']`                             | Operation fiscal code      |
| `UNIT`         | `*[local-name()='prod']/*[local-name()='uCom']`                             | Unit of measure            |
| `QUANTITY`     | `*[local-name()='prod']/*[local-name()='qCom']`                             | Commercial quantity        |
| `UNIT_PRICE`   | `*[local-name()='prod']/*[local-name()='vUnCom']`                           | Unit price                 |
| `TOTAL_AMOUNT` | `*[local-name()='prod']/*[local-name()='vProd']`                            | Line total                 |
| `ICMS_AMOUNT`  | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='vICMS']` | ICMS tax per line          |
| `VAT_RATE`     | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='pICMS']` | ICMS rate (%)              |

## Classification Rule

DocBits detects BRAZIL NFC-E documents via the pattern `<mod>65</mod>` within the `http://www.portalfiscal.inf.br/nfe` namespace XML.

## Related

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL CT-E](brazil-cte.md)
* [BRAZIL NFS-E](brazil-nfse.md)
* [Supported Electronic Documents](./)

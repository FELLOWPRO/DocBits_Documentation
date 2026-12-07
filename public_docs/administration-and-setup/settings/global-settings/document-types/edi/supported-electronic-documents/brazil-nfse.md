---
description: BRAZIL NFS-E electronic document support in DocBits
---

# 🇧🇷 BRAZIL NFS-E

{% hint style="info" %}
**Before you rely on this format.** These are different document families. A configured NFS-e version does not certify every municipal schema or every national service-invoice layout. Country overview: [Brazil](brazil.md).
{% endhint %}

| Property             | Value                                                                |
| -------------------- | -------------------------------------------------------------------- |
| **Country / Region** | Brazil                                                               |
| **Document Types**   | Service Invoice (Nota Fiscal de Serviços Eletrônica)                 |
| **Format**           | XML                                                                  |
| **Standard**         | NFS-e 2.04 (ABRASF national standard for municipal service invoices) |
| **Locale**           | `pt_BR`                                                              |

NFS-e (Nota Fiscal de Serviços Eletrônica) is the Brazilian electronic invoice for services, issued at the municipal level. DocBits supports the ABRASF (Associação Brasileira das Secretarias de Finanças das Capitais) standard schema. NFS-e documents use a different XML structure than NF-e: the main tax is ISS (Imposto Sobre Serviços) rather than ICMS, and supplier/buyer are called `PrestadorServico` / `TomadorServico`. The `Discriminacao` element contains the free-text service description.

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

<figure><img src="../../../../../../.gitbook/assets/brazil-nfse-preview.png" alt="Brazil NFS-e preview in DocBits"><figcaption><p>Default DocBits preview for a BRAZIL NFS-E document</p></figcaption></figure>

## Field Mapping

The tables show where DocBits reads each value in the XML file (the XPath column). Most readers only need the first and last column: the DocBits field and its note.

### Header Fields

| DocBits Field   | Source XPath                                                          | Notes                       |
| --------------- | --------------------------------------------------------------------- | --------------------------- |
| `invoice_id`    | `//*[local-name()='Numero']`                                          | NFS-e number                |
| `invoice_date`  | `//*[local-name()='DataEmissao']`                                     | ISO 8601 emission date      |
| `currency`      | Fixed: `BRL`                                                          | Always Brazilian Real       |
| `total_amount`  | `//*[local-name()='ValorServicos']`                                   | Gross service value         |
| `net_amount`    | `//*[local-name()='ValorLiquidoNfse']`                                | Net value after deductions  |
| `tax_amount`    | `//*[local-name()='ValorIss']`                                        | ISS (municipal service tax) |
| `supplier_name` | `//*[local-name()='PrestadorServico']//*[local-name()='RazaoSocial']` | Service provider name       |
| `supplier_id`   | `//*[local-name()='PrestadorServico']//*[local-name()='Cnpj']`        | Provider CNPJ               |
| `buyer_name`    | `//*[local-name()='TomadorServico']//*[local-name()='RazaoSocial']`   | Service taker name          |
| `buyer_id`      | `//*[local-name()='TomadorServico']//*[local-name()='Cnpj']`          | Taker CNPJ                  |

> NFS-e describes a single service in the `Discriminacao` element rather than line items. No `INVOICE_TABLE` is extracted.

## Classification Rule

DocBits detects BRAZIL NFS-E documents via the namespace:

```
http://www.abrasf.org.br/nfse.xsd
```

## Related

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL CT-E](brazil-cte.md)
* [Supported Electronic Documents](./)

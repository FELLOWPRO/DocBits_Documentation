---
description: BRAZIL CT-E electronic document support in DocBits
---

# 🇧🇷 BRAZIL CT-E

{% hint style="info" %}
**Before you rely on this format.** Brazil has several document families with different schemas: NF-e (goods, model 55), NFC-e (retail, model 65), CT-e (transport, model 57) and NFS-e (services). Choose the page that matches the model code or namespace of your file. Country overview: [Brazil](brazil.md).
{% endhint %}

| Property             | Value                                                     |
| -------------------- | --------------------------------------------------------- |
| **Country / Region** | Brazil                                                    |
| **Document Types**   | Transport Invoice (Conhecimento de Transporte Eletrônico) |
| **Format**           | XML                                                       |
| **Standard**         | CT-e 3.0 (electronic freight/transport bill of lading)    |
| **Locale**           | `pt_BR`                                                   |

CT-e (Conhecimento de Transporte Eletrônico, `<mod>57</mod>`) is the Brazilian electronic transport document issued by logistics and freight companies. It documents the transport service, cargo value, origin and destination municipalities (`cMunIni` / `cMunFim`), and the freight price (`vTPrest`). Unlike NF-e, CT-e uses `cteProc` as root element and references linked NF-e documents.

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

<figure><img src="../../../../../../.gitbook/assets/brazil-cte-preview.png" alt="Brazil CT-e preview in DocBits"><figcaption><p>Default DocBits preview for a BRAZIL CT-E document</p></figcaption></figure>

## Field Mapping

The tables show where DocBits reads each value in the XML file (the XPath column). Most readers only need the first and last column: the DocBits field and its note.

### Header Fields

| DocBits Field   | Source XPath                                           | Notes                         |
| --------------- | ------------------------------------------------------ | ----------------------------- |
| `invoice_id`    | `//*[local-name()='ide']/*[local-name()='nCT']`        | CT-e number                   |
| `invoice_date`  | `//*[local-name()='ide']/*[local-name()='dhEmi']`      | ISO 8601 with BRT offset      |
| `currency`      | Fixed: `BRL`                                           | Always Brazilian Real         |
| `total_amount`  | `//*[local-name()='vPrest']/*[local-name()='vTPrest']` | Total freight service value   |
| `net_amount`    | `//*[local-name()='vPrest']/*[local-name()='vRec']`    | Amount to be received         |
| `tax_amount`    | `//*[local-name()='ICMS']//*[local-name()='vICMS']`    | ICMS on transport service     |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']`     | Carrier (transportadora) name |
| `supplier_id`   | `//*[local-name()='emit']/*[local-name()='CNPJ']`      | Carrier CNPJ                  |
| `buyer_name`    | `//*[local-name()='dest']/*[local-name()='xNome']`     | Consignee (destinatário) name |
| `buyer_id`      | `//*[local-name()='dest']/*[local-name()='CNPJ']`      | Consignee CNPJ                |

> CT-e does not include a line item table — the transport service is a single document-level charge.

## Classification Rule

DocBits detects BRAZIL CT-E documents via:

```
http://www.portalfiscal.inf.br/cte
```

in the XML namespace (root element `<cteProc>`).

## Related

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL NFS-E](brazil-nfse.md)
* [Supported Electronic Documents](./)

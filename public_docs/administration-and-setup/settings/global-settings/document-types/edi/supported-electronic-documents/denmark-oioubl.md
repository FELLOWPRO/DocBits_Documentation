---
description: Suporte a documentos eletrônicos Denmark OIOUBL 2.1 no DocBits
---

# 🇩🇰 DENMARK OIOUBL

{% hint style="info" %}
**Antes de confiar neste formato.** OIOUBL e Peppol BIS são perfis distintos. A sintaxe UBL, por si só, não identifica o perfil nacional. Visão geral do país: [Dinamarca](denmark.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Dinamarca |
| **Tipos de documento** | Fatura (Faktura), nota de crédito |
| **Formato** | XML (UBL 2.1) |
| **Padrão** | OIOUBL 2.1 (Offentlig Information Online UBL) |
| **Idioma** | `da_DK` |

O OIOUBL (Offentlig Information Online UBL) é o padrão dinamarquês de fatura eletrônica, baseado no UBL 2.1. É obrigatório para faturas destinadas a entidades do setor público dinamarquês e amplamente utilizado em transações B2B. O DocBits detecta documentos OIOUBL 2.1 pela presença de `<cbc:CustomizationID>OIOUBL-2.1</cbc:CustomizationID>`. O identificador de perfil `urn:www.nesubl.eu:profiles:profile5:ver2.0` indica o perfil de fatura NES (Northern European Subset).

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

| Componente | Status |
| --- | --- |
| Visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

Estes são os passos que o DocBits disponibiliza para este formato. Não certificam uma assinatura digital nem a aceitação por uma autoridade fiscal ou por uma rede. Teste ficheiros representativos dos seus próprios parceiros comerciais antes de entrar em produção.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Visualização de fatura Denmark OIOUBL 2.1 no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Denmark OIOUBL 2.1 (Faktura)</p></figcaption></figure>

## Mapeamento de campos

As tabelas mostram onde o DocBits lê cada valor no ficheiro XML (coluna XPath). A maioria dos leitores só precisa da primeira e da última coluna: o campo do DocBits e a respetiva nota.

### Campos de cabeçalho

| Campo DocBits | Elemento XML de origem | Observações |
| --- | --- | --- |
| `invoice_id` | `cbc:ID` | Número da fatura |
| `invoice_date` | `cbc:IssueDate` | Data de emissão ISO 8601 |
| `due_date` | `cbc:DueDate` | Data de vencimento do pagamento |
| `invoice_type` | `cbc:InvoiceTypeCode` | Código UNCL 1001 (380=Fatura, 381=Nota de crédito) |
| `currency` | `cbc:DocumentCurrencyCode` | Sempre `DKK` (coroa dinamarquesa) |
| `purchase_order` | `cac:OrderReference/cbc:ID` | Número de referência do pedido do comprador |
| `buyer_reference` | `cbc:BuyerReference` | Referência interna do comprador / número de localização EAN |
| `note` | `cbc:Note` | Instruções de pagamento ou observações em texto livre |
| `net_amount` | `cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount` | Valor líquido sem IVA |
| `tax_amount` | `cac:TaxTotal/cbc:TaxAmount` | Valor total do IVA (alíquota padrão de 25%) |
| `total_amount` | `cac:LegalMonetaryTotal/cbc:PayableAmount` | Valor total com IVA |
| `tax_rate` | `cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/cbc:Percent` | Alíquota de IVA em % |
| `supplier_name` | `cac:AccountingSupplierParty/cac:Party/cac:PartyName/cbc:Name` | Nome da empresa fornecedora |
| `supplier_id` | `cac:AccountingSupplierParty/cac:Party/cac:PartyIdentification/cbc:ID` | Número CVR (por exemplo, `DK12345678`) |
| `supplier_vat` | `cac:AccountingSupplierParty/cac:Party/cac:PartyTaxScheme/cbc:CompanyID` | Número de IVA/CVR |
| `supplier_address` | `cac:AccountingSupplierParty/.../cbc:StreetName` | Endereço (rua) do fornecedor |
| `supplier_city` | `cac:AccountingSupplierParty/.../cbc:CityName` | Cidade do fornecedor |
| `supplier_postal_code` | `cac:AccountingSupplierParty/.../cbc:PostalZone` | Código postal do fornecedor |
| `supplier_country` | `cac:AccountingSupplierParty/.../cbc:IdentificationCode` | Código de país ISO (`DK`) |
| `customer_name` | `cac:AccountingCustomerParty/cac:Party/cac:PartyName/cbc:Name` | Nome da empresa cliente |
| `customer_id` | `cac:AccountingCustomerParty/cac:Party/cac:PartyIdentification/cbc:ID` | Número CVR |
| `customer_vat` | `cac:AccountingCustomerParty/cac:Party/cac:PartyTaxScheme/cbc:CompanyID` | Número de IVA/CVR |
| `customer_address` | `cac:AccountingCustomerParty/.../cbc:StreetName` | Endereço (rua) do cliente |
| `customer_city` | `cac:AccountingCustomerParty/.../cbc:CityName` | Cidade do cliente |
| `customer_postal_code` | `cac:AccountingCustomerParty/.../cbc:PostalZone` | Código postal do cliente |
| `customer_country` | `cac:AccountingCustomerParty/.../cbc:IdentificationCode` | Código de país ISO (`DK`) |
| `iban` | `cac:PaymentMeans/cac:PayeeFinancialAccount/cbc:ID` | Conta bancária / IBAN |
| `bic` | `cac:PaymentMeans/cac:PayeeFinancialAccount/cac:FinancialInstitutionBranch/cbc:ID` | Código BIC/SWIFT |

### Tabela de itens (`INVOICE_TABLE`)

Caminho de linha: `cac:InvoiceLine`

| Coluna | Elemento XML de origem | Observações |
| --- | --- | --- |
| `POSITION` | `cbc:ID` | Número de sequência da linha |
| `DESCRIPTION` | `cac:Item/cbc:Name` | Nome / descrição do item |
| `QUANTITY` | `cbc:InvoicedQuantity` | Quantidade faturada |
| `UNIT_PRICE` | `cac:Price/cbc:PriceAmount` | Preço unitário sem IVA |
| `NET_AMOUNT` | `cbc:LineExtensionAmount` | Total da linha sem IVA |

## Regra de classificação

O DocBits detecta documentos OIOUBL 2.1 por meio da correspondência com o elemento `CustomizationID`:

| Tipo de documento eletrônico | Padrão |
| --- | --- |
| OIOUBL 2.1 | `<cbc:CustomizationID>OIOUBL-2\.1\s*</cbc:CustomizationID>` |

O elemento raiz é `<Invoice>` (ou `<CreditNote>`) no namespace UBL 2.1 `urn:oasis:names:specification:ubl:schema:xsd:Invoice-2`.

## Relacionado

* [Formatos, versões e guias por país para eDocs](README.md)
* [OIOUBL 2.1](oioubl-2-1.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Documentos eletrónicos suportados](./)

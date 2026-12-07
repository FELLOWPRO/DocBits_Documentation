---
description: Suporte a documentos eletrônicos BRAZIL NFS-E no DocBits
---

# 🇧🇷 BRAZIL NFS-E

{% hint style="info" %}
**Antes de confiar neste formato.** São famílias de documentos diferentes. Uma versão NFS-e configurada não certifica todos os esquemas municipais nem todos os formatos nacionais de faturas de serviços. Visão geral do país: [Brasil](brazil.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Brasil |
| **Tipos de documento** | Fatura de serviços (Nota Fiscal de Serviços Eletrônica) |
| **Formato** | XML |
| **Padrão** | NFS-e 2.04 (padrão nacional ABRASF para notas fiscais de serviços municipais) |
| **Idioma** | `pt_BR` |

A NFS-e (Nota Fiscal de Serviços Eletrônica) é a nota fiscal eletrônica brasileira para serviços, emitida em nível municipal. O DocBits oferece suporte ao esquema padrão da ABRASF (Associação Brasileira das Secretarias de Finanças das Capitais). Os documentos NFS-e usam uma estrutura XML diferente da NF-e: o principal imposto é o ISS (Imposto Sobre Serviços) em vez do ICMS, e o fornecedor/comprador são chamados de `PrestadorServico` / `TomadorServico`. O elemento `Discriminacao` contém a descrição do serviço em texto livre.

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

<figure><img src="../../../../../../.gitbook/assets/brazil-nfse-preview.png" alt="Visualização de NFS-e do Brasil no DocBits"><figcaption><p>Visualização padrão do DocBits para um documento BRAZIL NFS-E</p></figcaption></figure>

## Mapeamento de campos

As tabelas mostram onde o DocBits lê cada valor no ficheiro XML (coluna XPath). A maioria dos leitores só precisa da primeira e da última coluna: o campo do DocBits e a respetiva nota.

### Campos de cabeçalho

| Campo DocBits | XPath de origem | Observações |
| --- | --- | --- |
| `invoice_id` | `//*[local-name()='Numero']` | Número da NFS-e |
| `invoice_date` | `//*[local-name()='DataEmissao']` | Data de emissão ISO 8601 |
| `currency` | Fixo: `BRL` | Sempre real brasileiro |
| `total_amount` | `//*[local-name()='ValorServicos']` | Valor bruto dos serviços |
| `net_amount` | `//*[local-name()='ValorLiquidoNfse']` | Valor líquido após deduções |
| `tax_amount` | `//*[local-name()='ValorIss']` | ISS (imposto municipal sobre serviços) |
| `supplier_name` | `//*[local-name()='PrestadorServico']//*[local-name()='RazaoSocial']` | Nome do prestador de serviços |
| `supplier_id` | `//*[local-name()='PrestadorServico']//*[local-name()='Cnpj']` | CNPJ do prestador |
| `buyer_name` | `//*[local-name()='TomadorServico']//*[local-name()='RazaoSocial']` | Nome do tomador do serviço |
| `buyer_id` | `//*[local-name()='TomadorServico']//*[local-name()='Cnpj']` | CNPJ do tomador |

> A NFS-e descreve um único serviço no elemento `Discriminacao` em vez de itens de linha. Nenhuma `INVOICE_TABLE` é extraída.

## Regra de classificação

O DocBits detecta documentos BRAZIL NFS-E por meio do namespace:

```
http://www.abrasf.org.br/nfse.xsd
```

## Relacionado

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL CT-E](brazil-cte.md)
* [Documentos Eletrônicos Suportados](./)

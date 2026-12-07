---
description: Suporte para documentos eletrônicos SPS COMMERCE RSX 7.7.4 no DocBits
---

# SPS COMMERCE RSX 7.7.4

Use esta página quando parceiros comerciais enviarem transações de varejo como arquivos SPS Commerce RSX (Retail Standard XML). O DocBits lê o XML e o utiliza para a visualização e para os campos do documento.

{% hint style="info" %}
O SPS Commerce RSX é um formato XML de varejo, não um formato Peppol. O processamento de arquivos, por si só, não oferece conectividade com parceiros comerciais.
{% endhint %}

| Propriedade | Valor |
|----------|-------|
| **País / Região** | Internacional (principalmente América do Norte) |
| **Tipos de documento** | Fatura (810), Pedido de compra (850), ASN (856) |
| **Formato** | XML |
| **Padrão** | SPS Commerce RSX 7.7.4 (Retail Standard XML) |

O SPS Commerce RSX (Retail Standard XML) 7.7.4 é um padrão de tradução de EDI para XML usado na cadeia de suprimentos do varejo. Ele fornece representações em XML de transações EDI comuns, incluindo faturas (810), pedidos de compra (850) e avisos antecipados de expedição (856).

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `SPS COMMERCE RSX 7.7.4`). Fatura, pedido de compra, aviso antecipado de expedição, confirmação de pedido de compra e alteração de pedido de compra têm, cada um, a sua própria entrada de regra com classificação, transformação, visualização e caminhos de extração. O [guia Internacional](international.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia Internacional](international.md)

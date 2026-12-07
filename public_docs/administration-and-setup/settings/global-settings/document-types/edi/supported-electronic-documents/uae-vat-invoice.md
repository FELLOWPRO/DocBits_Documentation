---
description: Suporte para documentos eletrônicos UAE VAT INVOICE no DocBits
---

# 🇦🇪 UAE VAT INVOICE

Use esta página quando fornecedores dos Emirados Árabes Unidos enviarem faturas de IVA estruturadas. O DocBits lê o XML e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
Um mapeamento de fatura de IVA não significa que todas as versões Peppol ou PINT dos Emirados Árabes Unidos sejam suportadas. Confirme o conteúdo com o seu fornecedor; as integrações de entrega são separadas.
{% endhint %}

| Propriedade          | Valor                                       |
| -------------------- | ------------------------------------------- |
| **País / Região**    | Emirados Árabes Unidos                      |
| **Tipos de documento** | Fatura fiscal, Fatura fiscal simplificada |
| **Formato**          | XML                                        |
| **Padrão**           | FTA VAT Invoice (Federal Tax Authority)     |

A UAE VAT Invoice é o formato de fatura alinhado aos requisitos da Federal Tax Authority (FTA). O DocBits processa documentos estruturados de fatura de IVA que seguem as regras de IVA da FTA, incluindo a identificação por TRN (Tax Registration Number) e o cálculo do IVA (por exemplo, à taxa padrão de 5 %).

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `UAE VAT INVOICE`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia dos Emirados Árabes Unidos](united-arab-emirates.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito por meio do mapeamento de fatura; por isso, teste uma nota de crédito representativa antes de depender disso.
* Apenas o caminho XML está documentado para esta entrada. Payloads JSON não são descritos como suportados.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Visualização de UAE VAT Invoice no DocBits"><figcaption><p>Visualização padrão do DocBits para uma UAE VAT Invoice</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia dos Emirados Árabes Unidos](united-arab-emirates.md)

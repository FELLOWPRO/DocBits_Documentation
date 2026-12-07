---
description: Suporte para documento eletrônico ZATCA TAX INVOICE no DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
A ZATCA é a autoridade fiscal da Arábia Saudita (Zakat, Tax and Customs Authority). O DocBits lê, pré-visualiza e mapeia arquivos XML UBL 2.1 da ZATCA. Não assina faturas, não as submete a autorização (clearance) na ZATCA nem as comunica à ZATCA; essas etapas permanecem no sistema do emitente. Para as quatro designações ZATCA e a verificação da configuração, consulte o guia do país: [Arábia Saudita](saudi-arabia.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Arábia Saudita |
| **Tipos de documento** | Fatura fiscal padrão |
| **Formato** | XML UBL 2.1 |
| **Padrão** | Fatura fiscal padrão ZATCA |

A fatura fiscal ZATCA é a fatura fiscal padrão empresa a empresa (B2B) no sistema de faturação eletrônica da Arábia Saudita. Exige a identificação completa do comprador e do vendedor (incluindo os números de registro de IVA) e itens detalhados com cálculos de IVA. O emitente deve submetê-la a autorização (clearance) na plataforma da ZATCA antes de a compartilhar com o comprador.

As faturas simplificadas de empresa a consumidor usam [ZATCA SIMPLIFIED](zatca-simplified.md).

## Estado do suporte

| Componente | Estado |
| --- | --- |
| Pré-visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/zatca-tax-invoice-preview.png" alt="Pré-visualização da fatura fiscal ZATCA no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura fiscal ZATCA da Arábia Saudita</p></figcaption></figure>

## Relacionados

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Guia da Arábia Saudita](saudi-arabia.md)
* [Documentos eletrônicos suportados](./)

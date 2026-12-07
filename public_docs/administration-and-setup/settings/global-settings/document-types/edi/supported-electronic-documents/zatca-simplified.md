---
description: Suporte para documento eletrônico ZATCA SIMPLIFIED no DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
A ZATCA é a autoridade fiscal da Arábia Saudita (Zakat, Tax and Customs Authority). O DocBits lê, pré-visualiza e mapeia arquivos XML UBL 2.1 da ZATCA. Não assina faturas, não as submete a autorização (clearance) na ZATCA nem as comunica à ZATCA; essas etapas permanecem no sistema do emitente. Para as quatro designações ZATCA e a verificação da configuração, consulte o guia do país: [Arábia Saudita](saudi-arabia.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Arábia Saudita |
| **Tipos de documento** | Fatura fiscal simplificada |
| **Formato** | XML UBL 2.1 |
| **Padrão** | Fatura fiscal simplificada ZATCA |

A fatura fiscal simplificada ZATCA é utilizada em transações B2C na Arábia Saudita em que o valor total (incluindo IVA) não excede 1.000 SAR. Ao contrário das faturas fiscais padrão, as faturas simplificadas não exigem a identificação do comprador, mas devem incluir um código QR com as informações do vendedor codificadas em TLV, o valor do IVA e o carimbo de data/hora. As faturas simplificadas são comunicadas à ZATCA após a emissão, no prazo de 24 horas; as faturas padrão passam por autorização antes de serem compartilhadas (veja [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Estado do suporte

| Componente | Estado |
| --- | --- |
| Pré-visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Pré-visualização da fatura ZATCA Simplified no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura ZATCA Simplified da Arábia Saudita</p></figcaption></figure>

## Relacionados

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Guia da Arábia Saudita](saudi-arabia.md)
* [Documentos eletrônicos suportados](./)

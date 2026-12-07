---
description: Suporte para documento eletrônico ZATCA REPORTING no DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
A ZATCA é a autoridade fiscal da Arábia Saudita (Zakat, Tax and Customs Authority). O DocBits lê, pré-visualiza e mapeia arquivos XML UBL 2.1 da ZATCA. Não assina faturas, não as submete a autorização (clearance) na ZATCA nem as comunica à ZATCA; essas etapas permanecem no sistema do emitente. Para as quatro designações ZATCA e a verificação da configuração, consulte o guia do país: [Arábia Saudita](saudi-arabia.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Arábia Saudita |
| **Tipos de documento** | Fatura comunicada |
| **Formato** | UBL 2.1 XML |
| **Padrão** | ZATCA Reporting (Integração da Fase 2) |

A ZATCA Reporting é a designação das faturas tratadas no processo da Fase 2 (integração), em que as faturas são submetidas à plataforma da ZATCA. "Fatura comunicada" descreve o estado de processamento de uma fatura, não um tipo de fatura separado.

## O que difere das outras variantes

* As faturas simplificadas (empresa a consumidor, veja [ZATCA SIMPLIFIED](zatca-simplified.md)) são comunicadas à ZATCA após a emissão, no prazo de 24 horas.
* As faturas padrão (empresa a empresa, veja [ZATCA TAX INVOICE](zatca-tax-invoice.md)) passam por autorização (clearance) na plataforma da ZATCA antes de serem compartilhadas com o comprador.

O DocBits lê o XML de uma fatura comunicada e extrai os seus campos. O DocBits não verifica se uma fatura foi realmente autorizada ou comunicada.

## Estado do suporte

| Componente | Estado |
| --- | --- |
| Pré-visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Pré-visualização da fatura ZATCA Reporting no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura ZATCA Reporting da Arábia Saudita</p></figcaption></figure>

## Relacionados

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guia da Arábia Saudita](saudi-arabia.md)
* [Documentos eletrônicos suportados](./)

---
description: Suporte para documento eletrônico ZATCA FATOORAH no DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
A ZATCA é a autoridade fiscal da Arábia Saudita (Zakat, Tax and Customs Authority). O DocBits lê, pré-visualiza e mapeia arquivos XML UBL 2.1 da ZATCA. Não assina faturas, não as submete a autorização (clearance) na ZATCA nem as comunica à ZATCA; essas etapas permanecem no sistema do emitente. Para as quatro designações ZATCA e a verificação da configuração, consulte o guia do país: [Arábia Saudita](saudi-arabia.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Arábia Saudita |
| **Tipos de documento** | Fatura (Fatoorah) |
| **Formato** | UBL 2.1 XML |
| **Padrão** | ZATCA FATOORAH (ZATCA - Zakat, Tax and Customs Authority) |

"Fatoorah" é o nome da plataforma e do programa de faturação eletrônica da ZATCA na Arábia Saudita, não um tipo de fatura separado. A Fase 1 (geração de faturas eletrônicas) tornou-se obrigatória em dezembro de 2022; a Fase 2 (integração) exige a comunicação em tempo real à plataforma da ZATCA.

## Quando usar esta entrada

Use `ZATCA FATOORAH` para faturas UBL 2.1 de fornecedores sauditas que o DocBits reconhece sob esta designação. O tipo de fatura de um arquivo depende da variante: use [ZATCA TAX INVOICE](zatca-tax-invoice.md) para faturas padrão (empresa a empresa), [ZATCA SIMPLIFIED](zatca-simplified.md) para faturas simplificadas (empresa a consumidor) e [ZATCA REPORTING](zatca-reporting.md) para a variante de fatura comunicada. Se não tiver certeza de qual designação se aplica aos seus arquivos, teste um arquivo representativo e verifique o resultado em Configurações → Processamento de documentos → Tipos de documentos → E-Doc.

## Estado do suporte

| Componente | Estado |
| --- | --- |
| Pré-visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/zatca-fatoorah-preview.png" alt="Pré-visualização da fatura ZATCA Fatoorah no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura ZATCA Fatoorah</p></figcaption></figure>

## Relacionados

* [Documentos eletrônicos suportados](./)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guia da Arábia Saudita](saudi-arabia.md)

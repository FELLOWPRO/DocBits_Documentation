---
description: Suporte para documento eletrônico ZUGFERD 1.0 no DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Consulte o guia do país para conhecer os limites das versões, a configuração efetiva e o vídeo explicativo: [Alemanha](germany.md). A sintaxe, a versão da publicação e o perfil são escolhas diferentes; uma entrada do catálogo, por si só, não comprova que todos os arquivos ou perfis sejam processados.
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Alemanha |
| **Tipos de documento** | Fatura, Nota de crédito |
| **Formato** | CII (incorporado em PDF/A-3) |
| **Padrão** | ZUGFeRD 1.0 |
| **Perfis** | Basic, Comfort, Extended |
| **Baseado em** | Especificação ZUGFeRD 1.0 |

O ZUGFeRD 1.0 foi o padrão híbrido alemão original de fatura, lançado em 2014. Incorpora um arquivo XML CII (ZUGFeRD-invoice.xml) dentro de um documento PDF/A-3. Esta versão é anterior à norma europeia EN 16931 e utiliza o seu próprio sistema de perfis. O DocBits usa uma única configuração ZUGFeRD 1.0 para os três perfis.

## Perfis

| Perfil   | O que acrescenta |
| -------- | ---------------- |
| Basic    | Dados essenciais da fatura: número da fatura, data, vendedor e comprador, itens e totais de impostos. |
| Comfort  | Amplia o Basic com campos adicionais, como condições de pagamento, informações de entrega e detalhamentos fiscais. |
| Extended | O perfil mais completo; acrescenta extensões específicas de setores ao Basic e ao Comfort. |

Quanto mais completo o perfil, mais campos o DocBits consegue preencher automaticamente. Os campos que um perfil não contém permanecem vazios e devem ser preenchidos manualmente ou por regras.

## Configuração

O DocBits fornece entradas de Preview, Field Extraction e Transformation para o ZUGFeRD 1.0 em **Configurações → Processamento de documentos → Tipos de documentos → Fatura → E-Doc**. Consulte [Configuração do ZUGFeRD](../zugferd/configuration.md) para saber como revisá-las ou alterá-las. Essas entradas confirmam a configuração disponível, não o processamento bem-sucedido de todos os arquivos. Teste faturas e notas de crédito representativas, os campos obrigatórios e a exportação para o ERP antes do uso produtivo.

## Relacionados

* [Mapeamento de campos do ZUGFeRD 1.0](../zugferd/README.md)
* [Configuração do ZUGFeRD](../zugferd/configuration.md)
* [Documentos eletrônicos suportados](./)

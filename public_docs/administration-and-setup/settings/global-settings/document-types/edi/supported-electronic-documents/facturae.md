---
description: Suporte a documentos eletrônicos FACTURAE no DocBits
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Antes de confiar neste formato.** Verifique o espaço de nomes e a versão do esquema. Extrair dados de um XML assinado não verifica, por si só, a assinatura nem a aceitação pelo FACe. Visão geral do país: [Espanha](spain.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Espanha |
| **Tipos de documento** | Fatura, nota de crédito, fatura retificativa |
| **Formato** | XML |
| **Padrão** | Facturae |

O Facturae é o padrão espanhol de fatura eletrônica, obrigatório para transações B2G por meio do portal FACe (Punto General de Entrada de Facturas Electrónicas). O DocBits suporta as versões 3.2, 3.2.1 e 3.2.2. As três partilham uma pré-visualização e o mesmo conjunto de componentes, por isso são descritas nesta página.

## Versões

| Versão | O que é | Tipos de documento |
| --- | --- | --- |
| Facturae 3.2 | Uma versão amplamente utilizada do padrão. Define a estrutura XML das faturas, incluindo a identificação do vendedor e do comprador, as linhas, os detalhes do IVA e os requisitos de assinatura digital. | Fatura, nota de crédito, fatura retificativa |
| Facturae 3.2.1 | Uma atualização de manutenção com correções ao esquema XML, regras de validação melhoradas e categorias de imposto adicionais exigidas pela regulamentação fiscal espanhola. | Fatura, nota de crédito, fatura retificativa |
| Facturae 3.2.2 | Tratamento de impostos atualizado para a compatibilidade com o SII (Suministro Inmediato de Información) e melhor suporte para faturas retificativas. | Fatura, nota de crédito, fatura retificativa |

Verifique o espaço de nomes e a versão do esquema do seu ficheiro para ver qual versão utiliza.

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

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Visualização de fatura Facturae no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Facturae da Espanha</p></figcaption></figure>

## Relacionado

* [Espanha](spain.md)
* [Documentos eletrónicos suportados](./)

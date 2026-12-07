---
description: Suporte para o documento eletrônico JP PINT no DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Antes de confiar neste formato.** A autofaturação é uma variante do processo de negócio, não uma escolha de idioma. Verifique o identificador de personalização e a variante configurada. Visão geral do país: [Japão](japan.md).
{% endhint %}

| Propriedade          | Valor                                          |
| -------------------- | ---------------------------------------------- |
| **País / Região**    | Japão                                          |
| **Tipos de documento** | Fatura                                       |
| **Formato**          | UBL 2.1 XML                                    |
| **Padrão**           | JP PINT (Peppol International Model for Japan) |

O JP PINT é a implementação japonesa do modelo de fatura Peppol International (PINT). Adapta o padrão global Peppol aos requisitos empresariais japoneses, incluindo o suporte para o Sistema de Faturas Qualificadas (適格請求書) introduzido pela revisão da Lei do Imposto sobre o Consumo.

## Autofaturação

O DocBits tem também uma entrada **JP PINT Self-Billing** para a variante de autofaturação. Na autofaturação, o comprador emite a fatura em nome do fornecedor, o que a lei fiscal japonesa permite em condições específicas. Segue a mesma estrutura JP PINT, com os papéis das partes invertidos, e é apresentada no DocBits como fatura autofaturada. A autofaturação é uma variante do processo de negócio, não uma escolha de idioma: verifique o identificador de personalização no seu ficheiro para ver qual variante se aplica.

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

| Componente          | Status       |
| ------------------- | ------------ |
| Pré-visualização    | ✅ Suportado |
| Extração de campos  | ✅ Suportado |
| Transformação       | ✅ Suportado |

Estes são os passos que o DocBits disponibiliza para este formato. Não certificam uma assinatura digital nem a aceitação por uma autoridade fiscal ou por uma rede. Teste ficheiros representativos dos seus próprios parceiros comerciais antes de entrar em produção.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Pré-visualização de uma fatura JP PINT no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Japan JP PINT</p></figcaption></figure>

## Relacionados

* [Japão](japan.md)
* [Documentos eletrónicos suportados](./)

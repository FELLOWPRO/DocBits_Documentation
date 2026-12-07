---
description: Suporte para o documento eletrônico INVOIC02 no DocBits
---

# INVOIC02

{% hint style="info" %}
**Antes de confiar neste formato.** Esta página abrange apenas a mensagem INVOIC (fatura). As mensagens de encomenda, resposta e expedição utilizam mapeamentos diferentes. O DocBits lê o ficheiro; não disponibiliza um ponto de acesso Peppol nem uma ligação a parceiros comerciais. Visão geral do país: [Internacional](international.md).
{% endhint %}

| Propriedade          | Valor                   |
| -------------------- | ----------------------- |
| **País / Região**    | Internacional           |
| **Tipos de documento** | Fatura                |
| **Formato**          | EDIFACT                 |
| **Padrão**           | UN/EDIFACT INVOIC D.02B |

O INVOIC02 é uma mensagem de fatura UN/EDIFACT baseada na versão de diretório D.02B. O EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) é um padrão EDI amplamente utilizado na logística, no retalho e na indústria transformadora. O DocBits analisa a estrutura de segmentos EDIFACT e extrai os campos de cabeçalho, de linhas de itens e de resumo.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Pré-visualização de uma fatura INVOIC02 no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura INVOIC02</p></figcaption></figure>

## Relacionados

* [Documentos eletrônicos suportados](./)

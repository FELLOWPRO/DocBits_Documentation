---
description: Suporte para o documento eletrônico INVOICENOW no DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Antes de confiar neste formato.** Verifique os identificadores do perfil de Singapura. Um perfil nacional e Peppol BIS genérico podem partilhar a sintaxe UBL sem partilhar todas as regras de negócio. Visão geral do país: [Singapura](singapore.md).
{% endhint %}

| Propriedade          | Valor                |
| -------------------- | -------------------- |
| **País / Região**    | Singapura            |
| **Tipos de documento** | Fatura, Nota de crédito |
| **Formato**          | UBL 2.1 XML (Peppol) |
| **Padrão**           | InvoiceNow (IMDA)    |

O InvoiceNow é a iniciativa nacional de faturação eletrônica de Singapura, construída sobre a rede Peppol e liderada pela IMDA (Infocomm Media Development Authority). Permite às empresas trocar faturas eletrônicas estruturadas através de Access Points Peppol, utilizando o formato UBL 2.1.

## InvoiceNow SG

O DocBits tem também uma entrada **InvoiceNow SG**. É a localização do padrão Peppol BIS Billing para Singapura: estende o modelo Peppol de base com regras de negócio específicas de Singapura, o tratamento do GST e os requisitos de identificação por UEN (Unique Entity Number). Ambas as entradas utilizam UBL 2.1 XML, a mesma pré-visualização e o mesmo conjunto de componentes, por isso são descritas nesta página. Verifique os identificadores do perfil de Singapura no seu ficheiro para ver qual delas se aplica.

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

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Pré-visualização de uma fatura InvoiceNow no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Singapore InvoiceNow</p></figcaption></figure>

## Relacionados

* [Singapura](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Documentos eletrónicos suportados](./)

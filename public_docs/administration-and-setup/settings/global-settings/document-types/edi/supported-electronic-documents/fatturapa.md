---
description: Suporte a documentos eletrônicos FATTURAPA no DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Antes de confiar neste formato.** A designação da família não certifica todas as edições FatturaPA nem a transmissão através do SDI. Verifique o esquema de origem e os requisitos do destinatário. Visão geral do país: [Itália](italy.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Itália |
| **Tipos de documento** | Fatura, nota de crédito, fatura simplificada |
| **Formato** | XML (FatturaPA 1.2.x) |
| **Padrão** | FatturaPA (SDI) |

A FatturaPA é o padrão italiano de fatura eletrônica, exigido pela Agenzia delle Entrate. Desde janeiro de 2019, todas as faturas entre empresas italianas devem ser transmitidas por meio do Sistema di Interscambio (SDI). O DocBits processa documentos XML FatturaPA e extrai todos os campos de cabeçalho e de itens de linha.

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

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Visualização de fatura FatturaPA no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura FatturaPA da Itália</p></figcaption></figure>

## Relacionado

* [Documentos Eletrônicos Suportados](./)

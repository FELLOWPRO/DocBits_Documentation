---
description: Suporte para o documento eletrônico INDONESIA E-FAKTUR no DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Antes de confiar neste formato.** A entrada não indica um número de edição. Confirme o conteúdo XML real; uma fatura impressa ou uma imagem de código QR não comprovam o suporte de XML. Visão geral do país: [Indonésia](indonesia.md).
{% endhint %}

| Propriedade          | Valor                                      |
| -------------------- | ------------------------------------------ |
| **País / Região**    | Indonésia                                  |
| **Tipos de documento** | Fatura fiscal (Faktur Pajak)             |
| **Formato**          | XML/CSV                                    |
| **Padrão**           | e-Faktur (DJP - Direktorat Jenderal Pajak) |

O e-Faktur é o sistema indonésio de fatura fiscal eletrônica operado pela Direção-Geral de Impostos (DJP). É obrigatório para todos os contribuintes PKP (Pengusaha Kena Pajak) e inclui o número de série NSFP (Nomor Seri Faktur Pajak), os identificadores fiscais NPWP e os cálculos de PPN (IVA).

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Pré-visualização de uma fatura Indonesia E-Faktur no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Indonesia E-Faktur</p></figcaption></figure>

## Relacionados

* [Documentos eletrônicos suportados](./)

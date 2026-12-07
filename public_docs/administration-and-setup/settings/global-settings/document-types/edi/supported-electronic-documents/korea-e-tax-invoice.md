---
description: Suporte para o documento eletrônico KOREA E-TAX INVOICE no DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Antes de confiar neste formato.** As designações não indicam uma edição. Faça corresponder a estrutura XML real e não considere a extração como prova de aceitação pela plataforma fiscal. Visão geral do país: [Coreia do Sul](korea.md).
{% endhint %}

| Propriedade          | Valor                              |
| -------------------- | ---------------------------------- |
| **País / Região**    | Coreia do Sul                      |
| **Tipos de documento** | Fatura fiscal                    |
| **Formato**          | XML                                |
| **Padrão**           | Korean E-Tax Invoice (NTS HomeTax) |

A Korea E-Tax Invoice é o padrão de fatura fiscal eletrônica operado pelo Serviço Nacional de Impostos (NTS) através do sistema HomeTax. As empresas têm de emitir faturas fiscais eletrônicas nas transações B2B e transmiti-las ao NTS. O formato inclui o número de registro comercial, a discriminação do imposto e o número de aprovação do NTS.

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

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Pré-visualização de uma Korea e-Tax Invoice no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma Korea e-Tax Invoice</p></figcaption></figure>

## Relacionados

* [Korea NTS](korea-nts.md) (família de documentos NTS mais ampla, incluindo recibos de caixa)
* [Documentos eletrónicos suportados](./)

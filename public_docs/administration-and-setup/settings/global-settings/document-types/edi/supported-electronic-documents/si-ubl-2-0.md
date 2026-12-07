---
description: Suporte para documentos eletrônicos SI-UBL 2.0 no DocBits
---

# 🇳🇱 SI-UBL 2.0

Utilize esta página quando fornecedores neerlandeses enviarem faturas SI-UBL 2.0. O DocBits lê o XML UBL e utiliza-o para a pré-visualização e para os campos da fatura.

{% hint style="info" %}
Um ficheiro UBL não é automaticamente SI-UBL 2.0. O DocBits reconhece a norma neerlandesa pelo seu identificador de personalização; por isso, verifique esse identificador no ficheiro e o mapeamento nacional correspondente.
{% endhint %}

| Propriedade          | Valor                                |
| -------------------- | ------------------------------------ |
| **País / Região**    | Países Baixos                        |
| **Tipos de documento** | Fatura, Nota de crédito            |
| **Formato**          | UBL 2.1 XML                          |
| **Padrão**           | SI-UBL 2.0 (Standaard Invoice - UBL) |

O SI-UBL 2.0 é o padrão holandês de faturamento eletrônico baseado no OASIS UBL 2.1. É mantido pelo NLCIUS (Netherlands Core Invoice Usage Specification) e está alinhado à norma EN 16931. O SI-UBL é amplamente usado em transações B2G e B2B nos Países Baixos, especialmente por meio da rede Peppol.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `SI-UBL 2.0`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia dos Países Baixos](netherlands.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Visualização de fatura SI-UBL 2.0 no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura SI-UBL 2.0 dos Países Baixos</p></figcaption></figure>

## Veja também

* [Documentos eletrónicos suportados](./)
* [Guia dos Países Baixos](netherlands.md)

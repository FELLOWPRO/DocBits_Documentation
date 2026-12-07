---
description: Suporte para documentos eletrônicos PHILIPPINES EIS no DocBits
---

# 🇵🇭 PHILIPPINES EIS

Utilize esta página quando receber documentos do Sistema de Faturação Eletrónica das Filipinas (EIS). O DocBits lê o conteúdo XML e utiliza-o para a pré-visualização e para os campos da fatura.

{% hint style="info" %}
A entrada não tem número de edição. Verifique o esquema do conteúdo e o tipo de documento antes de depender desta entrada EIS genérica. Ler um ficheiro não submete nada ao BIR, e um ficheiro lido com êxito não é prova de que o BIR o aceitou.
{% endhint %}

| Propriedade          | Valor                                   |
| -------------------- | --------------------------------------- |
| **País / Região**    | Filipinas                               |
| **Tipos de documento** | Fatura, Recibo oficial                |
| **Formato**          | XML                                     |
| **Padrão**           | EIS (Electronic Invoicing System - BIR) |

O Philippines EIS é o Sistema de Faturamento Eletrônico (Electronic Invoicing System) do Bureau of Internal Revenue (BIR). Seu objetivo é digitalizar a emissão de faturas e recibos das empresas filipinas, exigindo a transmissão eletrônica dos dados de vendas ao sistema do BIR para o monitoramento da conformidade fiscal.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `PHILIPPINES EIS`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia das Filipinas](philippines.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.
* Apenas o caminho XML está documentado para esta entrada. Os conteúdos JSON não estão descritos como suportados.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Visualização de fatura Philippines EIS no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Philippines EIS</p></figcaption></figure>

## Veja também

* [Documentos eletrónicos suportados](./)
* [Guia das Filipinas](philippines.md)

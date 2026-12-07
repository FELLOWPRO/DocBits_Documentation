---
description: "e-SLOG 1.6 e 2.0 têm entradas distintas."
---

# Eslovénia

Utilize este guia para ver que formatos de e-fatura o DocBits tem configurados para Eslovénia, que versões e sintaxes as entradas abrangem e onde os encontrar nas definições. Indica o que verificar antes de testar uma e-fatura recebida relativa a este país.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

e-SLOG 1.6 e 2.0 têm entradas distintas.

**Sintaxe:** XML

As duas versões têm estruturas XML diferentes. Faça a correspondência pelo esquema de origem, em vez de selecionar uma regra com base no nome do ficheiro.

## Formatos e componentes

Todos os formatos da tabela têm configurados os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths). O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation pode ainda assim classificar uma nota de crédito através de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento guardado.

| Formato | Tipo de documento |
| --- | --- |
| `E-SLOG 1.6` | Fatura |
| `E-SLOG 2.0` | Fatura |

## Vídeo explicativo

Este vídeo curto percorre a seleção do formato e a configuração para Eslovénia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_slovenia/v2/pt.mp4" %}

## Verificar um formato na sua organização

Conserve o XML original (ou o PDF com o XML incorporado) e leia nele a versão ou o perfil declarado. Em seguida, abra **Definições → Processamento de documentos → Tipos de documento → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

* [eSLOG 1.6 e 2.0](../eslog-1.6-and-2.0.md)

---
description: "EHF Invoice 3.0 está listado juntamente com EHF Order, Order Response e Despatch Advice."
---

# Noruega

Utilize este guia para ver que formatos de e-fatura o DocBits tem configurados para Noruega, que versões e sintaxes as entradas abrangem e onde os encontrar nas definições. Indica o que verificar antes de testar uma e-fatura recebida relativa a este país.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

EHF Invoice 3.0 está listado juntamente com EHF Order, Order Response e Despatch Advice.

**Sintaxe:** UBL XML

Escolha o mapeamento para o documento de negócio real. Uma encomenda ou um aviso de expedição não é uma fatura.

## Formatos e componentes

Todos os formatos da tabela têm configurados os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths). O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation pode ainda assim classificar uma nota de crédito através de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento guardado.

| Formato | Tipo de documento |
| --- | --- |
| `EHF DESPATCH ADVICE` | Guia de remessa |
| `EHF INVOICE 3.0` | Fatura |
| `EHF ORDER` | Encomenda |
| `EHF ORDER RESPONSE` | Confirmação de encomenda |

## Vídeo explicativo

Este vídeo curto percorre a seleção do formato e a configuração para Noruega.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_norway/v2/pt.mp4" %}

## Verificar um formato na sua organização

Conserve o XML original (ou o PDF com o XML incorporado) e leia nele a versão ou o perfil declarado. Em seguida, abra **Definições → Processamento de documentos → Tipos de documento → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

* [🇳🇴 EHF INVOICE 3.0](ehf-invoice-3-0.md)

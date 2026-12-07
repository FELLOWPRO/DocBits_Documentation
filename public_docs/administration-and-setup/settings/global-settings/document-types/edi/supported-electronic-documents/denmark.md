---
description: "OIOUBL 2.1 é a entrada dinamarquesa identificada."
---

# Dinamarca

Utilize este guia para ver que formatos de e-fatura o DocBits tem configurados para Dinamarca, que versões e sintaxes as entradas abrangem e onde os encontrar nas definições. Indica o que verificar antes de testar uma e-fatura recebida relativa a este país.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

OIOUBL 2.1 é a entrada dinamarquesa identificada.

**Sintaxe:** UBL XML

OIOUBL e Peppol BIS são perfis distintos. A sintaxe UBL, por si só, não identifica o perfil nacional.

## Formatos e componentes

Todos os formatos da tabela têm configurados os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths). O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation pode ainda assim classificar uma nota de crédito através de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento guardado.

| Formato | Tipo de documento |
| --- | --- |
| `OIOUBL 2.1` | Fatura |

## Vídeo explicativo

Este vídeo curto percorre a seleção do formato e a configuração para Dinamarca.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_denmark/v2/pt.mp4" %}

## Verificar um formato na sua organização

Conserve o XML original (ou o PDF com o XML incorporado) e leia nele a versão ou o perfil declarado. Em seguida, abra **Definições → Processamento de documentos → Tipos de documento → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

* [🇩🇰 DENMARK OIOUBL](denmark-oioubl.md)
* [🇩🇰 OIOUBL 2.1](oioubl-2-1.md)

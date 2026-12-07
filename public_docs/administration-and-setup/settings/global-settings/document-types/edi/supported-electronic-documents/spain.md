---
description: "Facturae tem entradas genéricas, 3.2, 3.2.1 e 3.2.2."
---

# Espanha

Use este guia para ver quais formatos de e-fatura o DocBits configurou para a Espanha, quais versões e sintaxes as entradas cobrem e onde encontrá-los nas configurações. Ele indica o que verificar antes de testar uma e-fatura recebida da Espanha.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

Facturae tem entradas genéricas, 3.2, 3.2.1 e 3.2.2.

**Sintaxe:** XML

Verifique o espaço de nomes e a versão do esquema. Extrair dados de um XML assinado não verifica, por si só, a assinatura nem a aceitação pelo FACe.

## Formatos e componentes

Todos os formatos da tabela têm os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths) configurados. O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation ainda pode classificar uma nota de crédito por meio de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento armazenado.

| Formato | Tipo de documento |
| --- | --- |
| `FACTURAE` | Fatura |
| `FACTURAE 3.2` | Fatura |
| `FACTURAE 3.2.1` | Fatura |
| `FACTURAE 3.2.2` | Fatura |

## Vídeo explicativo

Este vídeo curto mostra a seleção do formato e a configuração para a Espanha.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/pt.mp4" %}

## Verificar um formato na sua organização

Guarde o XML original (ou o PDF com o XML incorporado) e leia dele a versão ou o perfil declarado. Em seguida, abra **Configurações → Processamento de documentos → Tipos de documentos → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organização). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

* [🇪🇸 FACTURAE](facturae.md)

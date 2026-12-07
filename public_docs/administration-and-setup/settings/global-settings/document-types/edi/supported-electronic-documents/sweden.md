---
description: "Svefaktura 1.0 é a entrada sueca identificada."
---

# Suécia

Use este guia para ver quais formatos de e-fatura o DocBits configurou para a Suécia, quais versões e sintaxes as entradas cobrem e onde encontrá-los nas configurações. Ele indica o que verificar antes de testar uma e-fatura recebida da Suécia.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

Svefaktura 1.0 é a entrada sueca identificada.

**Sintaxe:** XML

Distinga esta família antiga de Peppol BIS Billing 3.0. Verifique o perfil esperado pelo destinatário.

## Formatos e componentes

Todos os formatos da tabela têm os quatro componentes (reconhecimento, Transformation, Preview e Extraction Paths) configurados. O tipo de documento é o tipo sob o qual a configuração é consultada. Uma Transformation ainda pode classificar uma nota de crédito por meio de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento armazenado.

| Formato | Tipo de documento |
| --- | --- |
| `SVEFAKTURA 1.0` | Fatura |

## Vídeo explicativo

Este vídeo curto mostra a seleção do formato e a configuração para a Suécia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/pt.mp4" %}

## Verificar um formato na sua organização

Guarde o XML original (ou o PDF com o XML incorporado) e leia dele a versão ou o perfil declarado. Em seguida, abra **Configurações → Processamento de documentos → Tipos de documentos → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo testes e ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organização). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

* [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)

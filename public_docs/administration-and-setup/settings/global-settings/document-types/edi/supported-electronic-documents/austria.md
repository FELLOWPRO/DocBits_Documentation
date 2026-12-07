---
description: "ebInterface 4.3, 5.0, 6.0 e 6.1 têm entradas distintas."
---

# Áustria

Utilize este guia para ver que formatos de fatura eletrónica o DocBits configurou para a Áustria, que versões e sintaxes as entradas cobrem e onde encontrá-los nas definições. Ele indica o que verificar antes de testar uma fatura eletrónica recebida de a Áustria.

[Todos os países e âmbito do suporte](README.md)

## Variantes e limites das versões

ebInterface 4.3, 5.0, 6.0 e 6.1 têm entradas distintas.

**Sintaxe:** XML

Faça corresponder o espaço de nomes XML à versão configurada. Um espaço de nomes diferente pode exigir outro mapeamento.

## Formatos e componentes

Todos os formatos da tabela têm os quatro componentes (reconhecimento, Transformação, Pré-visualização e Caminhos de extração) configurados. O tipo de documento é o tipo sob o qual a configuração é procurada. Uma Transformação pode, ainda assim, classificar uma nota de crédito através de um mapeamento de fatura; por isso, teste uma nota de crédito e verifique o tipo de documento armazenado.

| Formato | Tipo de documento |
| --- | --- |
| `EBINTERFACE 4.3` | Fatura |
| `EBINTERFACE 5.0` | Fatura |
| `EBINTERFACE 6.0` | Fatura |
| `EBINTERFACE 6.1` | Fatura |

## Vídeo explicativo

Este vídeo curto percorre a seleção do formato e a configuração para a Áustria.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/pt.mp4" %}

## Verificar um formato na sua organização

Conserve o XML original (ou o PDF com o XML incorporado) e leia dele a versão ou o perfil declarados. Depois, abra **Definições → Processamento de documentos → Tipos de documentos → Fatura → E-Doc** e procure a designação exata do formato na tabela acima. O procedimento geral, incluindo o teste e a ativação segura, está descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao). O significado dos componentes é explicado em [Interpretar corretamente a matriz de suporte](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Referência de formato relacionada

- [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)

---
description: "Uruguay CFE tem entradas genéricas, 24 e 25. E-Factura e E-Nota Credito também estão listadas."
---

# Uruguai

Esta página lista os formatos de documentos eletrônicos do Uruguai configurados no DocBits, as designações exatas dos formatos a procurar em Configurações e os componentes de configuração disponíveis para cada um. Como verificar e testar um formato está descrito na [visão geral](README.md#verificar-um-formato-na-sua-organização).

[Todos os países e âmbito do suporte](README.md)

## Vídeo explicativo do país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/pt.mp4" %}

[Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/pt.vtt)

## Variantes e limites das versões

Uruguay CFE tem entradas genéricas, 24 e 25. E-Factura e E-Nota Credito também estão listadas.

**Sintaxe:** XML

As entradas de notas de crédito não têm conjuntos de extração dedicados no estado examinado. Confirme a versão CFE e o mapeamento efetivo de fatura ou nota de crédito.

As tabelas refletem uma verificação da configuração de outubro de 2026. Listam as regras e os componentes de configuração disponíveis, não certificam todos os arquivos, requisitos legais ou implantações em produção. Veja [como ler a matriz de componentes](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Matriz de regras e componentes examinados

| Designação exata do formato | Tipo de documento | Componentes disponíveis (C / T / P / E) |
| --- | --- | --- |
| `URUGUAY E-FACTURA` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY CFE` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 24` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 25` | `INVOICE` | C / T / P / E |
| `URUGUAY E-FACTURA` | `INVOICE` | C / T / P / E |

C = classificação, T = Transformation, P = Preview, E = Extraction Paths. Um travessão significa que nenhum componente dedicado foi reportado para este formato e tipo de documento. Detalhes: [ler a matriz de componentes](README.md#interpretar-corretamente-a-matriz-de-suporte).

## Encontrar o mapeamento no DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-pt.png" alt="Lista E-Doc nas Configurações com URUGUAY CFE 25 e os respectivos componentes de configuração"><figcaption><p>O formato representativo na lista E-Doc com os respectivos componentes de configuração. As outras versões estão indicadas na matriz.</p></figcaption></figure>

## Testar antes da implantação

Teste um arquivo de origem representativo antes de confiar em um formato, conforme descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organização) e [Verificações de aceitação](../credit-note-recognized-as-invoice.md).

## Referência de formato relacionada

* [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
* [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)

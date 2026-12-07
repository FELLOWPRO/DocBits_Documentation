---
description: "Argentina AFIP e Factura Electronica são designações configuradas."
---

# Argentina

Esta página lista os formatos de documento eletrônico da Argentina que o DocBits configurou, as designações exatas dos formatos a procurar nas Definições e quais componentes de configuração existem para cada um. Como verificar e testar um formato está descrito na [visão geral](README.md#verificar-um-formato-na-sua-organizacao).

[Todos os países e âmbito do suporte](README.md)

## Vídeo explicativo do país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/pt.mp4" %}

[Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/pt.vtt)

## Variantes e limites das versões

Argentina AFIP e Factura Electronica são designações configuradas.

**Sintaxe:** XML

Existe uma entrada de classificação de notas de crédito, mas ela não tem um conjunto de extração dedicado. Verifique o mapeamento efetivo e teste com uma amostra real de nota de crédito.

As tabelas refletem uma verificação da configuração de outubro de 2026. Elas listam as regras e os componentes de configuração disponíveis, não uma certificação de todos os ficheiros, requisitos legais ou implementações em produção. Consulte [como ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-por-pais).

## Matriz de regras e componentes examinados

| Designação exata do formato | Tipo de documento | Componentes disponíveis (C / T / P / E) |
| --- | --- | --- |
| `ARGENTINA AFIP` | `CREDIT_NOTE` | C / — / — / — |
| `ARGENTINA AFIP` | `INVOICE` | C / T / P / E |
| `ARGENTINA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = classificação, T = Transformação, P = Pré-visualização, E = Caminhos de extração. Um travessão significa que nenhum componente dedicado foi comunicado para este formato e tipo de documento. Detalhes: [ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-por-pais).

## Encontrar o mapeamento no DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-argentina-pt.png" alt="Lista de E-Doc nas Definições mostrando ARGENTINA AFIP e seus componentes de configuração"><figcaption><p>O formato representativo na lista de E-Doc com seus componentes de configuração. As outras versões estão indicadas na matriz.</p></figcaption></figure>

## Testar antes da implementação

Teste um ficheiro de origem representativo antes de confiar em um formato, como descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao).

## Referência de formato relacionada

- [🇦🇷 ARGENTINA AFIP](argentina-afip.md)
- [🇦🇷 ARGENTINA FACTURA ELECTRONICA](argentina-factura-electronica.md)

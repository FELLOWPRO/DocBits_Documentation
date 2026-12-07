---
description: "Mexico CFDI 3.3 e 4.0 têm entradas distintas."
---

# México

Esta página lista, para México, os formatos de documentos eletrónicos que o DocBits tem configurados, as designações exatas a procurar nas Definições e os componentes de configuração que existem para cada um. Como verificar e testar um formato está descrito na [visão geral](README.md#verificar-um-formato-na-sua-organizacao).

[Todos os países e âmbito do suporte](README.md)

## Vídeo explicativo do país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_mexico/v2/pt.mp4" %}

[Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_mexico/v2/pt.vtt)

## Variantes e limites das versões

Mexico CFDI 3.3 e 4.0 têm entradas distintas.

**Sintaxe:** XML

Verifique o espaço de nomes, a versão e TipoDeComprobante. Um documento de nota de crédito não é identificado apenas por um montante negativo; analisar o ficheiro não certifica a aprovação pelo SAT.

As tabelas refletem uma verificação da configuração de outubro de 2026. Listam as regras e os componentes de configuração disponíveis, não uma certificação de cada ficheiro, requisito legal ou implementação em produção. Consulte [como ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

## Matriz de regras e componentes examinados

| Designação exata do formato | Tipo de documento | Componentes disponíveis (C / T / P / E) |
| --- | --- | --- |
| `MEXICO CFDI 3.3` | `INVOICE` | C / T / P / E |
| `MEXICO CFDI 4.0` | `INVOICE` | C / T / P / E |

C = classificação, T = Transformation, P = Preview, E = Extraction Paths. Um travessão significa que não foi comunicado nenhum componente dedicado para este formato e tipo de documento. Detalhes: [ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

## Encontrar o mapeamento no DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-mexico-pt.png" alt="Lista de E-Docs nas Definições com MEXICO CFDI 4.0 e os respetivos componentes de configuração"><figcaption><p>O formato representativo na lista de E-Docs com os respetivos componentes de configuração. As outras versões estão indicadas na matriz.</p></figcaption></figure>

## Testar antes da implementação

Teste um ficheiro de origem representativo antes de depender de um formato, conforme descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao) e em [Verificações de aceitação](../credit-note-recognized-as-invoice.md).

## Referência de formato relacionada

- [🇲🇽 MEXICO CFDI 3.3](mexico-cfdi-3-3.md)
- [🇲🇽 MEXICO CFDI 4.0](mexico-cfdi-4-0.md)

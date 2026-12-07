---
description: "ZATCA Fatoorah, Reporting, Simplified e Tax Invoice têm entradas distintas."
---

# Arábia Saudita

Esta página lista, para Arábia Saudita, os formatos de documentos eletrónicos que o DocBits tem configurados, as designações exatas a procurar nas Definições e os componentes de configuração que existem para cada um. Como verificar e testar um formato está descrito na [visão geral](README.md#verificar-um-formato-na-sua-organizacao).

[Todos os países e âmbito do suporte](README.md)

## Vídeo explicativo do país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/pt.mp4" %}

[Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/pt.vtt)

## Variantes e limites das versões

ZATCA Fatoorah, Reporting, Simplified e Tax Invoice têm entradas distintas.

**Sintaxe:** UBL XML

Estas designações descrevem processos e variantes de fatura diferentes. Analisar um ficheiro não comprova a assinatura, a aprovação fiscal nem a comunicação através da ZATCA.

As tabelas refletem uma verificação da configuração de outubro de 2026. Listam as regras e os componentes de configuração disponíveis, não uma certificação de cada ficheiro, requisito legal ou implementação em produção. Consulte [como ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

## Matriz de regras e componentes examinados

| Designação exata do formato | Tipo de documento | Componentes disponíveis (C / T / P / E) |
| --- | --- | --- |
| `ZATCA FATOORAH` | `INVOICE` | C / T / P / E |
| `ZATCA REPORTING` | `INVOICE` | C / T / P / E |
| `ZATCA SIMPLIFIED` | `INVOICE` | C / T / P / E |
| `ZATCA TAX INVOICE` | `INVOICE` | C / T / P / E |

C = classificação, T = Transformation, P = Preview, E = Extraction Paths. Um travessão significa que não foi comunicado nenhum componente dedicado para este formato e tipo de documento. Detalhes: [ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

## Encontrar o mapeamento no DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-saudi-arabia-pt.png" alt="Lista de E-Docs nas Definições com ZATCA TAX INVOICE e os respetivos componentes de configuração"><figcaption><p>O formato representativo na lista de E-Docs com os respetivos componentes de configuração. As outras versões estão indicadas na matriz.</p></figcaption></figure>

## Testar antes da implementação

Teste um ficheiro de origem representativo antes de depender de um formato, conforme descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao) e em [Verificações de aceitação](../credit-note-recognized-as-invoice.md).

## Referência de formato relacionada

- [🇸🇦 ZATCA FATOORAH](zatca-fatoorah.md)
- [🇸🇦 ZATCA REPORTING](zatca-reporting.md)
- [🇸🇦 ZATCA SIMPLIFIED](zatca-simplified.md)
- [🇸🇦 ZATCA TAX INVOICE](zatca-tax-invoice.md)

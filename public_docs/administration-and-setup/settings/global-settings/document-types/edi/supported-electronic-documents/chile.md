---
description: "Chile DTE tem entradas para faturas, notas de crédito e guias de expedição."
---

# Chile

Esta página lista, para Chile, os formatos de documentos eletrónicos que o DocBits tem configurados, as designações exatas a procurar nas Definições e os componentes de configuração que existem para cada um. Como verificar e testar um formato está descrito na [visão geral](README.md#verificar-um-formato-na-sua-organizacao).

[Todos os países e âmbito do suporte](README.md)

## Vídeo explicativo do país

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/pt.mp4" %}

[Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/pt.vtt)

## Variantes e limites das versões

Chile DTE tem entradas para faturas, notas de crédito e guias de expedição.

**Sintaxe:** XML

Selecione o tipo de documento de negócio antes de verificar os campos. Faturas, notas de crédito e informações de entrega utilizam mapeamentos diferentes.

As tabelas refletem uma verificação da configuração de outubro de 2026. Listam as regras e os componentes de configuração disponíveis, não uma certificação de cada ficheiro, requisito legal ou implementação em produção. Consulte [como ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

## Matriz de regras e componentes examinados

| Designação exata do formato | Tipo de documento | Componentes disponíveis (C / T / P / E) |
| --- | --- | --- |
| `CHILE DTE FACTURA` | `INVOICE` | C / T / P / E |
| `CHILE DTE GUIA DESPACHO` | `DELIVERY_NOTE` | C / T / P / E |
| `CHILE DTE NOTA CREDITO` | `CREDIT_NOTE` | C / T / P / E |

C = classificação, T = Transformation, P = Preview, E = Extraction Paths. Um travessão significa que não foi comunicado nenhum componente dedicado para este formato e tipo de documento. Detalhes: [ler a matriz de componentes](README.md#ler-a-matriz-de-componentes-nas-paginas-de-pais).

### Designações de configuração adicionais

Estas designações têm entradas de configuração, mas não têm uma regra de classificação autónoma no catálogo examinado. Uma família genérica ou um refinamento da identificação pode selecionar um caminho compatível. A sua presença, por si só, não comprova a deteção automática dessa publicação ou desse perfil.

- `CHILE DTE`
- `CHILE FACTURA ELECTRONICA`

## Encontrar o mapeamento no DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-chile-pt.png" alt="Lista de E-Docs nas Definições com CHILE DTE FACTURA e os respetivos componentes de configuração"><figcaption><p>O formato representativo na lista de E-Docs com os respetivos componentes de configuração. As outras versões estão indicadas na matriz.</p></figcaption></figure>

## Testar antes da implementação

Teste um ficheiro de origem representativo antes de depender de um formato, conforme descrito em [Verificar um formato na sua organização](README.md#verificar-um-formato-na-sua-organizacao) e em [Verificações de aceitação](../credit-note-recognized-as-invoice.md).

## Referência de formato relacionada

- [🇨🇱 CHILE DTE](chile-dte.md)

# Painel de Análises

## Visão Geral

O Analytics Dashboard mostra quanto tempo os documentos passam em cada etapa, da importação à exportação. Você pode identificar gargalos, comparar organizações, tipos de documento e fornecedores, e comparar seus resultados com a DocBits Global Average.

Todo documento percorre etapas distintas:

**New** (importado) → **Running** (processando) → **Ready for Validation** (aguardando revisão do usuário) → **Pending Approval** (aguardando aprovação) → **Export** (concluído e exportado)

O tempo corre em cada etapa — o Analytics Dashboard informa exatamente **quanto**, e **onde** concentrar suas melhorias.

### Dois Tipos de Gargalos

O dashboard ajuda você a distinguir entre:

* **Gargalos do Sistema** — Quanto tempo o DocBits fica ocupado com o processamento automático (OCR e extração de texto, classificação de documentos, extração de campos, validação automática). Otimizável por meio de configuração e recursos do sistema.
* **Gargalos de Usuário** — Tempo gasto aguardando validação e aprovação manuais (tempo de espera na fila, correção manual de dados, revisão e validação, fluxos de aprovação). Otimizável por meio de fluxo de trabalho e alocação de recursos.

## Como Ativar

O Analytics Dashboard é controlado por uma configuração de módulo. Uma vez ativado, uma entrada **Analytics Dashboard** aparece na barra lateral esquerda.

1. Navegue até **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Ative a opção **Analytics Dashboard**.

<mark style="color:red;">**Note**</mark>: O Analytics Dashboard requer uma **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark>: O acesso ao Analytics Dashboard é limitado a usuários com direitos de **administrator**.

## Tipos de Flow Type

Escolha a perspectiva certa para sua análise. Cada tipo de fluxo oferece uma perspectiva diferente sobre os mesmos dados.

| Flow Type            | Finalidade                                     | Pergunta-Chave                                                      |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Acompanhar o ciclo de vida do documento da importação à exportação | _"Qual é o tempo total dos meus documentos da importação à exportação?"_ |
| **Processing**       | Análise técnica de desempenho do módulo        | _"Quais etapas de processamento são gargalos?"_                     |
| **User Interaction** | Pontos de contato humano e tempos de espera    | _"Quanto tempo os documentos esperam pelos usuários?"_              |

Use o seletor **Flow Type** no topo do dashboard para alternar entre as perspectivas.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-pt.png" alt="Vistas de processo, interação do usuário e status das análises."><figcaption><p>Vistas de processo, interação do usuário e status das análises.</p></figcaption></figure>

### Fluxo de Status

Acompanha a jornada do documento de **New** a **Exported** — útil para análise de ciclo de vida de ponta a ponta.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-pt.png" alt="Vista de status das análises."><figcaption><p>Vista de status das análises.</p></figcaption></figure>

### Fluxo de Processing

Analisa o desempenho em todos os **módulos técnicos de processamento** (OCR, classificação, extração, validação) — útil para identificar gargalos do lado do sistema.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-pt.png" alt="Vista de processamento com etapas de fluxo agregadas."><figcaption><p>Vista de processamento com etapas de fluxo agregadas.</p></figcaption></figure>

### Fluxo de User Interaction

Foca nos **pontos de contato humano** — tempo de espera na fila, validação manual, revisão e aprovação — útil para identificar gargalos de fluxo de trabalho e de pessoal.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-pt.png" alt="Vista de interação do usuário sem dados para os filtros selecionados."><figcaption><p>Vista de interação do usuário sem dados para os filtros selecionados.</p></figcaption></figure>

## Opções de Filtro

Você pode combinar vários filtros. Gráficos, cartões e tabelas são atualizados em tempo real com base nos filtros ativos.

### Pesquisa

Localize instantaneamente qualquer documento por **nome** ou **ID exclusivo**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-pt.png" alt="Análises filtradas pelo termo Validation."><figcaption><p>Análises filtradas pelo termo Validation.</p></figcaption></figure>

### Flow Steps

Selecione etapas específicas para focar sua análise. Ativar/desativar etapas também recalcula as métricas de tempo nos outros componentes do dashboard.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-pt.png" alt="Filtro de etapas de fluxo acima do painel de análises."><figcaption><p>Filtro de etapas de fluxo acima do painel de análises.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Compare o desempenho entre:

* **Sub-Organizations** — diferentes unidades de negócio ou locatários
* **Document Types** — faturas, pedidos de compra, notas de entrega, etc.
* **Suppliers** — para identificar quais fornecedores causam os maiores tempos de processamento
* **Groups** — para comparar o desempenho entre grupos de usuários atribuídos (disponível para os tipos de fluxo **Status** e **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-pt.png" alt="Filtros de análises para etapas de fluxo, sub-organização, tipo de documento e fornecedor."><figcaption><p>Filtros de análises para etapas de fluxo, sub-organização, tipo de documento e fornecedor.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark>: O filtro **Group** aplica-se apenas a documentos que estão **atribuídos diretamente a um grupo**. Documentos atribuídos a um usuário individual — mesmo que esse usuário seja membro de um grupo — **não** são incluídos nos resultados do filtro de grupo.

### Apenas Documentos Exportados

Ativado por padrão — apenas documentos que concluíram a exportação são considerados nas métricas do dashboard.

<mark style="color:red;">**Note**</mark>: Desativar essa opção pode resultar em valores médios imprecisos, pois documentos que ainda não foram concluídos também são incluídos nos cálculos.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-pt.png" alt="Alternador de apenas documentos exportados nas análises."><figcaption><p>Alternador de apenas documentos exportados nas análises.</p></figcaption></figure>

### Intervalo de Tempo

Analise qualquer período de **7 dias** até **um ano completo**, ou defina um **intervalo personalizado** usando o seletor de datas.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-pt.png" alt="Intervalo de tempo personalizado na barra de filtros de análises em inglês."><figcaption><p>Intervalo de tempo personalizado na barra de filtros de análises em inglês.</p></figcaption></figure>

## Cartões de Flow Steps

Cada cartão representa uma etapa do fluxo com base no **Flow Type** selecionado. Os cartões se adaptam à sua seleção — mostrando estágios do ciclo de vida para *Status*, módulos de processamento para *Processing* ou pontos de contato do usuário para *User Interaction*.

Cada cartão exibe:

* Tempos **Min, Avg, Max** para a etapa
* Uma comparação entre **seu Avg Time** e a **DocBits Global Average** (quando o seletor de comparação está ativado)
* Um círculo de seleção para **incluir ou excluir** a etapa dos cálculos agregados de tempo usados pelo Average Time Chart, Time Trend Chart e Data Table

Um seletor **Select All** no cabeçalho permite incluir ou excluir todas as etapas de uma só vez.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-pt.png" alt="Cartões de etapas de fluxo com tempos de processamento agregados."><figcaption><p>Cartões de etapas de fluxo com tempos de processamento agregados.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Ativar/desativar etapas"><figcaption></figcaption></figure>

### Compare with Global Average

O seletor **Compare with Global Average** controla se a DocBits Global Average é exibida nos cartões e no gráfico. Quando ativado, o tempo médio em cada cartão é codificado por cor:

* **Green** — seu Avg Time está igual ou abaixo da Média Global
* **Orange** — seu Avg Time está até **+25%** acima da Média Global
* **Red** — seu Avg Time está **+25%** ou mais acima da Média Global

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-pt.png" alt="Tempo médio de processamento comparado com a média global."><figcaption><p>Tempo médio de processamento comparado com a média global.</p></figcaption></figure>

## Average Time Chart

O Average Time Chart visualiza como o tempo de processamento está distribuído para as etapas de fluxo selecionadas. Use o seletor **Group By** para comparar entre diferentes dimensões:

* **Flow Steps** — veja quais etapas consomem mais tempo
* **Sub-Organization** — identifique variações entre unidades de negócio
* **Document Type** — compare os tempos de processamento entre tipos de documento
* **Supplier** — descubra quais fornecedores têm os maiores tempos de processamento
* **Group** — compare entre grupos de usuários atribuídos (somente tipos de fluxo Status e User Interaction)

Quando **Compare with Global Average** está ativado, o gráfico também exibe a DocBits Global Average para benchmarking.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

O cartão **Top Documents** lista documentos individuais que correspondem ao conjunto de filtros ativos, classificados pelo tempo total gasto.

* Seletor **Sort order** — alterne entre **descendente** (mais lentos primeiro) e **crescente** (mais rápidos primeiro).
* Lista suspensa **Page size** e paginação — navegue pelo conjunto de resultados.
* **Ocultar / mostrar** um documento pelo ícone de olho ao lado dele — documentos ocultos são excluídos de todos os cálculos de tempo no dashboard.
* **Ocultar / mostrar todos** os documentos no filtro pelo ícone de olho no cabeçalho.
* **Clique em um documento** (nome do arquivo ou barra de progresso) para copiar o ID do documento para a área de transferência.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Acompanhe tendências de desempenho ao longo do tempo e identifique anomalias. O Time Trend Chart mostra o **Avg Time** das etapas de fluxo atualmente selecionadas e pode ser agrupado por:

* **Flow Steps** — uma linha por etapa selecionada
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (disponível para os tipos de fluxo **Status** e **User Interaction**)

Isso facilita detectar um pico repentino para um fornecedor específico, ou um aumento gradual para um tipo de documento específico, antes que se torne um problema crítico.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart agrupado"><figcaption></figcaption></figure>

## Data Table

O Data Table fornece acesso completo a todos os dados de linha subjacentes para o conjunto de filtros ativos.

* **Arraste colunas para o painel Hidden Columns** (à esquerda da tabela) para removê-las da visualização. Colunas ocultas são usadas para agregação — os tempos **Min / Max / Avg** são recalculados dinamicamente com base nas colunas visíveis. Arraste um chip de volta para a tabela (ou clique no ícone **+**) para restaurar a coluna.
* **Classifique** clicando nos cabeçalhos das colunas e **reordene** as colunas arrastando e soltando.
* **Download CSV** pelo botão no cabeçalho do cartão — apenas as colunas atualmente visíveis são exportadas.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-pt.png" alt="Tabela de dados de análises com cabeçalhos de coluna em inglês; os valores dos documentos estão ocultos."><figcaption><p>Tabela de dados de análises com cabeçalhos de coluna em inglês; os valores dos documentos estão ocultos.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Ocultar colunas para recalcular agregações"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Exportar Data Table como CSV"><figcaption></figcaption></figure>

## Touchless Intelligence

A aba **Touchless Intelligence** mostra quantos documentos passam pelo DocBits sem que ninguém os toque e por que os demais param. Veja [Touchless Intelligence](touchless-intelligence/).

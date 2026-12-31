# Métricas de desempenho

Quanto tempo decorre entre a validação de uma fatura e a sua aprovação? Quantos documentos processou o serviço de reconhecimento de texto esta semana? O relatório permite comparar o tempo entre etapas com o tempo de processamento de cada serviço.

<figure><img src="../.gitbook/assets/performance-metrics-business-pt-20261231.png" alt="Separador Visão de negócios com um período de 30 dias e os botões Filtro e Limpar"><figcaption><p>No separador Visão de negócios, escolha o período a analisar para comparar as etapas de processamento.</p></figcaption></figure>

## Abrir o relatório

Precisa de permissões de administrador. O relatório não tem uma entrada própria na barra lateral das definições. Pode abri-lo de três formas.

1. Clique na lupa na parte inferior da barra lateral esquerda. No [mapa do site](../end-user-and-partner-section/end-user-section/sitemap.md), procure as métricas de desempenho nas definições avançadas.
2. Abra a [pesquisa rápida global](../end-user-and-partner-section/end-user-section/global-quick-search.md) com **Ctrl+K** ou, num Mac, **Cmd+K**. Procure o relatório, selecione-o e prima **Enter**.
3. No seu ambiente DocBits, abra `/settings/performance-metrics`. O endereço anterior `/performance_report` também dá acesso ao relatório.

## Aplicar filtros

| Controlo | Utilização |
| --- | --- |
| **Unidade de tempo** | Escolha **Últimos 7 dias**, **Últimos 30 dias** ou **Selecione o intervalo de tempo**. Para definir um período personalizado, clique no ícone do calendário, selecione as datas de início e fim e confirme com **Ok**. |
| **Microsserviço** | Apenas no separador **Visão de TI**. Selecione um serviço, por exemplo o reconhecimento ótico de carateres (OCR). Deixe o campo em branco para comparar todos os serviços. |
| **Grupos de tempo (somente para frequência)** | Apenas no separador **Visão de TI**. Agrupe os documentos por hora, dia, semana ou mês. Este agrupamento só afeta o gráfico da frequência de processamento. |
| **Filtro** | Clique neste botão após cada alteração para atualizar os gráficos. |
| **Limpar** | Repõe os filtros predefinidos e mantém os documentos intactos. |

## Tempo entre etapas

O separador **Visão de negócios** mostra o tempo que decorre entre duas etapas. As durações são apresentadas em horas, minutos e segundos.

| Gráfico | Como interpretar os dados |
| --- | --- |
| Duração média | Compare os tempos desde a validação até ao estado pronto, de pronto a validado, de validado a aprovado, do segundo nível de aprovação até ao estado aprovado e da aprovação à conclusão. |
| Duração média noutras organizações | Compare as mesmas etapas com as de outras organizações. Tenha em conta as diferenças entre os circuitos de aprovação. |
| Resumo | O mínimo e o máximo indicam a duração mais curta e a mais longa de cada etapa. Um máximo elevado com uma média baixa pode indicar atrasos pontuais. |

## Desempenho dos serviços

<figure><img src="../.gitbook/assets/performance-metrics-it-pt-20261231.png" alt="Separador Visão de TI com os campos Microsserviço e Grupos de tempo (somente para frequência)"><figcaption><p>Para comparar o volume diário no separador Visão de TI, escolha um serviço e agrupe os documentos por dia.</p></figcaption></figure>

No separador **Visão de TI**, compare o desempenho de serviços como o OCR, a extração de dados e a exportação.

| Gráfico | Como interpretar os dados |
| --- | --- |
| Duração média | Tempo que cada serviço demora, em média, a processar um documento. |
| Frequência de processamento | Número de documentos processados por cada serviço em cada intervalo. Selecione **1 dia** para comparar os dias do mês. |
| Resumo | Compare as durações mínima e máxima de cada serviço para identificar operações invulgarmente demoradas. |

No menu no canto superior direito de cada gráfico pode transferir a imagem em formato SVG ou PNG e os dados em formato CSV.

## Investigar um atraso

* Comece pelo separador **Visão de negócios**. Se decorrer muito tempo entre a validação e a aprovação, verifique se há documentos a aguardar uma revisão manual.
* Escolha o mesmo período no separador **Visão de TI**. Compare a duração do OCR e da extração com o volume processado. Um aumento do volume por si só não indica uma avaria.
* Se um gráfico estiver vazio, alargue o período em **Unidade de tempo** e clique em **Filtro**. Pode também repor os filtros com **Limpar**. A mensagem «Not Found» indica que a consulta falhou. Não significa que o processamento tenha demorado zero segundos. Anote o identificador do erro, o período e o separador para a equipa de apoio.

## Páginas relacionadas

* [Painel de análises](analytics-dashboard/README.md) para consultar os tempos por documento, fornecedor e tipo de documento.
* [Registo de atividade](settings/log-settings/README.md) para filtrar e exportar eventos.
* [Página de relatórios](report-page.md) para consultar o número de documentos, os campos alterados e as estatísticas de exportação.

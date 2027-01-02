# Análise

> **A página de análise mudou.** O endereço `/settings/analytics` abre agora o separador **Logins** em **Atividade e Auditoria**. Para investigar tentativas de acesso falhadas, consulte [Registos de acesso](../global-settings/groups-users-and-permissions/users/login-analytics.md).

<figure><img src="../../../.gitbook/assets/users-signins-20261207-pt.png" alt="Gráfico de acessos diários e lista de tentativas com os respetivos resultados"><figcaption><p>Selecione um período e filtre a lista por resultado.</p></figcaption></figure>

**Vista anterior**

As secções seguintes ajudam a interpretar relatórios antigos. Na página anterior, os administradores podiam analisar registos, tentativas de acesso e utilização da API. A opção **View Event Logs** permitia consultar cada evento.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-pt-20261030-final.png" alt="Página de análise anterior com quatro separadores, filtros de registos e quatro indicadores"><figcaption><p>Dados de exemplo na página de análise anterior.</p></figcaption></figure>

## Abas

| Aba | Descrição |
|-----|-----------|
| **Logs Analytics** | Distribuição dos níveis dos logs, evolução no tempo e divisão por serviço. |
| **Auth Security** | Eventos de autenticação, tentativas de login e métricas de segurança. |
| **API Metrics** | Volume de requisições à API, tempos de resposta e taxas de erro. |
| **Executive Dashboard** | Visão geral para administradores da organização; a disponibilidade depende do perfil. |

Cada aba tem seus próprios controles de período. Confira novamente o período selecionado ao trocar de aba.

## Filtros de logs

| Filtro | Descrição |
|--------|-----------|
| **Time Range** | Escolha **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** ou **Custom**. A opção personalizada mostra campos de data e hora inicial e final. |
| **Severity** | Clique em **Debug** (Debug), **Info**, **Warning** ou **Error** para incluir ou excluir esse nível. O número em cada filtro mostra a contagem atual. |
| **Service** | Selecione um ou mais serviços cujos eventos deseja consultar. |

## Cartões de resumo

Quatro cartões aparecem abaixo dos filtros:

| Cartão | Descrição |
|--------|-----------|
| **Peak Activity** | Momento com o maior volume de logs e a contagem correspondente. |
| **Errors** | Número de erros no período selecionado. |
| **Warnings** | Número de avisos no período selecionado. |
| **Top Source** | Serviço que gera mais logs, com sua contagem. |

## Monitoramento de usuários reais (RUM)

Quando há telemetria do navegador, a seção RUM mostra métricas de desempenho do frontend. Os dados disponíveis dependem do ambiente e do período. Um gráfico vazio, uma mensagem de dados indisponíveis ou um indicador de carregamento não constitui um resultado medido.

## Gráficos de logs e downloads

Em **Logs Analytics**, escolha uma destas visualizações:

| Visualização | Descrição |
|--------------|-----------|
| **Severity** | Gráfico de setores com a distribuição dos níveis de log. |
| **Timeline** | Gráfico de linhas com o volume de logs ao longo do tempo. |
| **Service** | Gráfico de barras com a divisão por serviço. |

No gráfico **Timeline**, abra o menu no canto superior direito e escolha **Download SVG**, **Download PNG** ou **Download CSV**. Essas opções se referem ao gráfico exibido; outros gráficos podem não oferecer a mesma barra de ferramentas.

Se não houver dados disponíveis, tente ampliar **Time Range** ou usar menos filtros de **Severity**.

## Erros de JS com rastreamento de pilha

Quando esse cartão está disponível, sua etiqueta de ambiente identifica o escopo dos erros, por exemplo **dev only**. O cartão lista exceções recentes do navegador, limitadas a 24 horas. **Copy all JSON** copia as entradas atualmente carregadas nesse cartão, em vez do registro completo de eventos. O botão fica desativado quando não há entradas.

Para uma entrada disponível, clique na mensagem para expandir o rastreamento de pilha. As ações da linha copiam essa entrada como JSON ou copiam seu rastreamento de pilha. Um link de rastreamento só aparece se a entrada tiver um identificador de rastreamento.

**Guias relacionados** · [Registo de atividade](README.md)

# Registo de atividade

<figure><img src="../../../.gitbook/assets/dbdc-855-activity-logs-service-en-20261031.png" alt="Registo de atividade na interface em inglês: os cabeçalhos da tabela de registos são Timestamp, Severity, Service e Message. Service identifica o serviço que gerou o registo e corresponde ao filtro Service acima. As entradas de registo e os metadados de exportação não fazem parte desta vista."><figcaption><p>Registo de atividade na interface em inglês: os cabeçalhos da tabela de registos são Timestamp, Severity, Service e Message. Service identifica o serviço que gerou o registo e corresponde ao filtro Service acima. As entradas de registo e os metadados de exportação não fazem parte desta vista.</p></figcaption></figure>

O Activity Logging oferece uma visão em tempo real dos eventos do sistema em todos os serviços do DocBits. Use-o para monitorar a atividade de processamento, solucionar erros e auditar o comportamento do sistema. Perguntas típicas a que responde: por que razão falhou a importação ou a exportação de um documento? Que serviço comunicou um erro e quando?

Abra-o em **Configurações → Sistema e Administração → Activity Logging**. A página está disponível para administradores.

## Páginas relacionadas

| Página | O que mostra |
|------|---------------|
| [Analytics](analytics.md) | Gráficos e métricas sobre o sistema, acessíveis a partir do banner desta página. |
| [Auditoria de acesso](access-audit.md) | Quem acedeu a quê e quando. |
| [Gerenciamento de Tarefas](task-management.md) | Tarefas de fundo agendadas e as suas horas de execução. |
| [Sincronização de dados](data-synchronization.md) | Quando os dados mestre foram sincronizados pela última vez. |
| [Configurações de pesquisa de texto completo](fulltext-search-settings.md) | O que o DocBits indexa para pesquisa. |

## Banner de Analytics

Na parte superior da página, um banner leva ao **Painel de Análise**, com gráficos, métricas e monitoramento em tempo real.

## Filtros

| Filtro | Descrição |
|--------|-------------|
| **Intervalo de tempo** | Selecione uma janela de tempo (por exemplo, Today, Last 7 Days, Last 30 Days). |
| **Gravidade** | Ative ou desative os níveis de severidade a incluir ou excluir: **Depurar**, **Informações**, **Aviso**, **Erro**. Cada chip mostra a contagem atual. |
| **Serviço** | Filtre os logs por serviço (por exemplo, api, auth, api-service). |
| **Search logs** | Pesquisa de texto livre nas mensagens de log. |

## Tabela de Logs

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-pt-20261031.png" alt="Registo de atividade na interface portuguesa: a coluna Serviço identifica o serviço que gerou o registo e corresponde ao filtro Serviço. As entradas e os metadados de exportação ficam fora desta vista."><figcaption><p>Registo de atividade na interface portuguesa: a coluna Serviço identifica o serviço que gerou o registo e corresponde ao filtro Serviço. As entradas e os metadados de exportação ficam fora desta vista.</p></figcaption></figure>

| Coluna | Descrição |
|--------|-------------|
| **Carimbo de data e hora** | Data e hora em que o evento ocorreu. Ordenável. |
| **Gravidade** | Selo colorido: Info (azul), Warning (amarelo), Error (vermelho), Debug (cinza). |
| **Serviço** | O serviço ou módulo que gerou o log (por exemplo, api, auth, api-service). |
| **Mensagem** | A mensagem de log completa com os detalhes do evento. |

Os resultados são paginados — use os controles na parte inferior para navegar entre as páginas.

## Detalhes do registo

Selecione uma linha de registo para abrir a vista de detalhes. O resumo mostra a gravidade, o carimbo de data e hora, o serviço e o ID do registo, com a mensagem do evento por baixo.

A secção **Detalhes do registo** contém o evento completo formatado em JSON. Consoante o evento, pode incluir metadados como a origem, o ambiente, o utilizador, o recurso, a ação e informações de rede ou do cliente. Os campos sem valor podem aparecer como `null`.

Selecione o ícone de cópia no canto inferior direito de **Detalhes do registo** para copiar o registo JSON completo para a área de transferência. Use a seta de retrocesso junto a **Registo de atividade** para voltar à lista.

## Ações do Rodapé

| Ação | Descrição |
|--------|-------------|
| **Auto-refresh** | Ative para atualizar automaticamente a visualização dos logs em intervalos regulares. |
| **Refresh Now** | Atualize manualmente os dados de log. |
| **Export JSON** | Exporte os logs filtrados atuais como um arquivo JSON. Defina primeiro os filtros para exportar apenas o que precisa. |
| **Download Logs** | Baixe os dados de log completos, independentemente dos filtros. |

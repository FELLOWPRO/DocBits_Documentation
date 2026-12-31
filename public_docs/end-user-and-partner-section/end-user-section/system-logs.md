# Logs do sistema

Um documento não apareceu após a importação ou houve uma falha na exportação? Procure o número do documento em **Logs Do Sistema**. Compare as mensagens anteriores e posteriores à falha para identificar a hora, o serviço afetado e outros documentos que possam ter o mesmo problema.

## Acesso e separadores

Com [permissões de administrador](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md), abra `/system-logs` no seu ambiente DocBits ou procure **Logs Do Sistema** na [pesquisa rápida global](global-quick-search.md). Se não tiver acesso, [abra um pedido de suporte](technical-support-in-docbits/create-a-ticket.md). Para recolher os dados da sessão atual do navegador, use o [Debug Collector](debug-collector.md).

Os separadores mantêm os nomes em inglês. Comece por **Log Entries**.

| Separador | Função |
| --- | --- |
| **System Overview** | Exemplos de indicadores da disponibilidade do sistema e do processamento de documentos |
| **Performance Metrics** | Gráficos previstos por organização e fornecedor para identificar atrasos |
| **Error Analysis** | Agrupamento previsto de erros recorrentes por frequência |
| **Real-time Monitoring** | Visualização prevista de novas entradas em tempo real |
| **Service Health** | Indicadores de estado previstos para cada serviço |
| **Log Entries** | Pesquisa, leitura e exportação de mensagens |

<figure><img src="../../.gitbook/assets/system-logs-overview-pt.png" alt="Separador System Overview dos logs do sistema com o indicador HEALTHY"><figcaption><p>HEALTHY é um valor fixo de demonstração. Para investigar uma falha, abra Log Entries.</p></figcaption></figure>

## Localizar uma operação

1. Use os ícones de calendário para definir **Data de início** e **Data de término**. A consulta inicial abrange os últimos sete dias.
2. Em **Nível de Log**, selecione, por exemplo, **ERROR**. Escolha o componente em **Serviço**. Ao abrir a página, o DocBits consulta `doc2-api` mesmo que o campo esteja vazio.
3. Introduza o número do documento ou o identificador do lote em **Pesquisar texto**. Selecione **Aplicar filtros**. O botão **Limpar** remove os filtros e repõe o período de sete dias sem apagar os registos.

<figure><img src="../../.gitbook/assets/system-logs-filters-pt.png" alt="Filtros de data, nível, serviço e texto com cinco contadores e os cabeçalhos da tabela"><figcaption><p>Os valores estão ocultos. Selecione Erros para ver apenas as entradas desse nível.</p></figcaption></figure>

## Interpretar os contadores e ler as mensagens

Os cartões **Total de registros**, **Erros**, **Avisos**, **Informações** e **Depurar** têm em conta o serviço e o texto pesquisado. Abrangem sempre sete dias, mesmo que altere as datas da lista. Selecione um cartão para filtrar por nível ou o total para retirar esse filtro.

Em **Visualização de tabela**, abra uma linha para consultar a data e hora, o nível, o serviço e a mensagem completa. Use as setas para percorrer as entradas e **×** para fechar os detalhes. Abaixo da tabela pode mudar de página e ajustar o número de entradas por página.

## Exportar registos para o suporte

Selecione **Visão bruta** para ler as mesmas entradas em texto simples. Clique em **Exportar Logs** para solicitar um ficheiro de texto com os dados filtrados.

<figure><img src="../../.gitbook/assets/system-logs-raw-pt.png" alt="Botão de exportação junto às opções de visualização em tabela e em texto simples"><figcaption><p>O botão de exportação aparece na vista de texto simples.</p></figcaption></figure>

Antes de anexar o ficheiro, confirme o período e as mensagens e remova os dados confidenciais. Se a lista não carregar, indique no pedido de suporte a hora, o serviço e a mensagem de erro apresentada.

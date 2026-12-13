# Painel

## Visão geral

As configurações do Painel permitem que os administradores controlem como o painel do DocBits se comporta para a organização: quando os filtros são limpos, quem pode atribuir ou reiniciar documentos, quais filtros de status são oferecidos e por quanto tempo os pedidos entregues permanecem visíveis. As alterações afetam todos os usuários da organização, portanto combine-as com as pessoas que trabalham no painel todos os dias.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Controles gerais do painel para redefinição de filtros, atualização automática e exportação de dados do painel, seguidos das permissões de Ação e dos controles de documentos"><figcaption><p><em>Imagem · inglês</em> — As seções Em geral e Ação das configurações do Painel.</p></figcaption></figure>

## Acessando as configurações do Painel

Para acessar as configurações do painel, navegue até:\
**Configurações → Sistema e Administração → Painel**

Expanda uma seção para revisar os seus controles. As configurações são salvas quando uma chave, uma seleção ou um valor numérico é alterado; **Aplicar** salva a seleção de status personalizada.

## **Em geral**

* **Redefinir filtros**: Três chaves (**Após o upload do documento**, **Após reiniciar o documento**, **Após a exportação do documento**) decidem quando os filtros que um usuário definiu no painel são limpos. As três vêm desativadas por padrão, portanto os filtros permanecem como o usuário os deixou. Ative uma delas se os usuários devem ver a lista completa novamente depois dessa etapa.
* **Dados do painel**:
  * **Atualização automática do painel em atualizações de documentos**: Uma chave que controla se o painel recarrega os seus dados automaticamente quando os documentos são atualizados. Quando ativada, as alterações nos documentos — por exemplo, uma mudança de status feita por outro usuário — são captadas automaticamente, de modo que a lista sempre mostra o estado atual sem uma atualização manual.
  * **Exportar dados do painel**: Este recurso adiciona um novo botão **Exportar** à barra de ferramentas do painel, permitindo que você exporte a visualização atual do painel como um arquivo **.csv** ou **.xlsx**. Para um passo a passo, consulte [Exportar dados do painel](../../document-processing/module/export-dashboard-data.md).

## **Histórico de Exportação**

No **Histórico de Exportação**, você verá uma tabela listando todas as exportações anteriores junto com informações-chave sobre cada solicitação.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-pt.png" alt="Tabela do Histórico de Exportação com chips de filtro em uma linha"><figcaption><p>Linhas do Histórico de Exportação com chips de filtro e contadores +N para filtros adicionais. Os endereços dos destinatários estão ocultos.</p></figcaption></figure>

Os seguintes detalhes estão incluídos:

* **E-mail**: O endereço de e-mail do destinatário registrado para a exportação.
* **Status**: O status atual da exportação (Pendente, Concluído ou Com falha).
* **Solicitado em**: A data e hora em que a exportação foi iniciada.
* **Concluído em**: A data e hora em que a exportação foi concluída.
* **Formato**: O formato de arquivo usado para a exportação (CSV, XLSX).
* **Filtros Usados**: Até três filtros ativos aparecem como chips em uma única linha. Se mais filtros foram aplicados, um chip **+N** mostra quantos há além desses. Aponte para a célula de filtros para ver a lista completa em uma dica. Os filtros com o valor **None** são omitidos.

{% hint style="info" %}
Para exportar dados do painel, a opção **Exportar dados do painel** na seção [Em geral](./#em-geral) deve estar ativa.
{% endhint %}

## **Ação**

* **Atribuir a**: Define quem pode atribuir documentos. O padrão é **Apenas para Admin**.
  * **Apenas para Admin**: Apenas usuários administradores podem atribuir documentos, independentemente das permissões concedidas a usuários não administradores.
  * **Todos os usuários**: Todos os usuários que receberam as [permissões](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) necessárias podem atribuir documentos.
* **Reiniciar**: Define quem pode reiniciar documentos. O padrão é **Apenas Admin e Atribuído**.
  * **Apenas para Admin**: Apenas usuários com privilégios de Admin podem reiniciar documentos, independentemente das permissões concedidas a usuários não administradores.
  * **Apenas Admin e Atribuído**: Apenas usuários com privilégios de Admin e o usuário atribuído podem reiniciar o documento.
  * **Todos os usuários**: Todos os usuários que receberam as [permissões](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) necessárias podem reiniciar documentos.
  * O que um reinício descarta e quando a entrada é oferecida está descrito em [Ações de linha](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#reiniciar).

* **Acesso pendente (dias)**: Define por quantos dias a pessoa a quem foi pedida uma informação no fluxo de atividade pode abrir o documento somente para leitura; depois disso, o link deixa de funcionar. O padrão é 14 dias, e o acesso também termina assim que o documento avança. Consulte [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Voltar à Validação (Documentos Exportados)**: Uma chave que permite enviar documentos exportados de volta para a validação, por exemplo para corrigir um valor após a exportação. Vem desativada por padrão.
* **Bloquear documentos finalizados**: O texto de ajuda explica que, depois de bloqueados, os documentos finalizados só podem ser arquivados ou definidos com um status de erro. Os workflows que devem continuar após a exportação usam o status **Exportado**.
* **Manter exportações com falha como erro até que sejam repetidas**: Para uma configuração de exportação inativa iniciada por um workflow, mantém o **erro de exportação** até que essa configuração exporte com sucesso novamente. Reiniciar apenas a exportação não limpa a falha, conforme explicado no texto de ajuda do controle.

## **Filtros**

O **Estilo de filtro de status** controla quais filtros de status o painel oferece: **Todos**, **Estático** (uma lista predefinida e mais curta) ou **Personalizado** (os status que você escolhe e salva com **Aplicar**). Os passos estão descritos em [Filtro de status do painel](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Filtros do painel com o estilo Personalizado, seleção de status e Aplicar, seguidos de Visibilidade dos pedidos entregues"><figcaption><p><em>Imagem · inglês</em> — A seção Filtros e a configuração do Painel de Remessa Avançada.</p></figcaption></figure>

## Painel de Remessa Avançada

* **Visibilidade dos pedidos entregues**: O número de dias em que os pedidos entregues permanecem visíveis no painel de Remessa Avançada. Informe um número inteiro de dias. Esta configuração só importa se a sua organização usa o painel de Remessa Avançada.

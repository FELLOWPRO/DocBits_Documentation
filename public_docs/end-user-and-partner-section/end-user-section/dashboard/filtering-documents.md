# Filtrar documentos

No painel, pode combinar a pesquisa por nome com filtros de estado, responsável, data de importação e tipo de documento. A tabela mostra apenas os documentos que cumprem todos os critérios selecionados.

## Encontrar um documento pelo nome

1. Abra o **Painel**.
2. Digite parte do nome de um documento na barra de pesquisa acima da tabela e pressione **Enter**. A contagem no indicador do painel e a tabela são atualizadas para mostrar os documentos correspondentes.
3. Substitua o termo de pesquisa quando quiser procurar outro documento. Para pesquisas por campo e sintaxe de pesquisa, consulte [Pesquisa rápida](quick-search.md).

<figure><img src="../../../.gitbook/assets/dbdc167_search-result_pt_20261010.png" alt="Painel em português mostrando uma fatura de teste correspondente após uma pesquisa pelo nome do documento"><figcaption>Uma pesquisa pelo nome do documento restringe a lista de documentos de teste.</figcaption></figure>

## Filtrar por status, responsável ou necessidade de reinicialização

<figure><img src="../../../.gitbook/assets/filtros-documentos-detalhe-pt-20270102.png" alt="Filtros do painel em português com Status, Atribuído A e Reinicialização Necessária"><figcaption><p>Selecione os filtros e clique em Aplicar. Para remover os filtros deste painel, clique em Limpar filtros.</p></figcaption></figure>

1. Clique no ícone com os controlos deslizantes à direita da barra de pesquisa.
2. Em **Status**, selecione um ou mais estados de processamento.
3. Em **Atribuído A**, selecione os utilizadores cujos documentos pretende ver. Se a sua organização tiver permissões de grupo ativas, também pode selecionar os grupos disponíveis na mesma lista.
4. Selecione **Reinicialização Necessária** para ver apenas os documentos que precisam de ser reiniciados.
5. Clique em **Aplicar**. A opção **Limpar filtros** remove as seleções deste painel. O termo de pesquisa e o intervalo de datas mantêm-se inalterados.

<figure><img src="../../../.gitbook/assets/dbdc167_filter-panel_pt_20261010.png" alt="Painel de filtros do painel em português com Status, Atribuído A, Reinicialização Necessária, Limpar filtros e Aplicar"><figcaption>O painel de filtros atual tem três critérios e duas ações.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_status-options_pt_20261010.png" alt="Menu suspenso de Status no painel de filtros do painel em português com status de processamento selecionáveis"><figcaption>Selecione os status de processamento de que precisa.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_assignee-options_pt_20261010.png" alt="Menu suspenso Atribuído A mostrando os utilizadores fictícios na organização de teste"><figcaption>Selecione um utilizador em Atribuído A.</figcaption></figure>

Para uma explicação do significado de cada status de processamento, consulte [Status do Documento](document-status.md).

## Escolher um intervalo de datas de importação

Acima da barra de pesquisa, selecione **30D**, **90D**, **180D**, **365D** ou **Todos** para alterar o intervalo de datas de importação. Selecione **Personalizado**, escolha **Data De Início** e **Data De Término** e, em seguida, selecione **Aplicar** para um intervalo específico. A opção atual fica destacada.

<figure><img src="../../../.gitbook/assets/dbdc167_custom-dates_pt_20261010.png" alt="Intervalo de datas personalizado no painel em português com Data De Início, Data De Término e Aplicar"><figcaption>Use Personalizado quando os intervalos de datas predefinidos não forem adequados.</figcaption></figure>

## Usar abas de tipos de documento

1. Selecione **+** ao lado de **Todos**. O menu lista os tipos de documento disponíveis para a sua organização.
2. Selecione um tipo, como **Fatura**, para adicionar a sua aba. Em seguida, selecione a nova aba para filtrar a tabela por esse tipo. **Todos** remove a restrição de tipo sem excluir a aba.
3. Para remover uma aba de tipo, selecione o **×** dela. A aba **Todos** não pode ser removida.

O DocBits guarda as suas abas nas definições de utilizador, por isso voltam a estar presentes na próxima vez que abrir o painel. Uma aba que adicionar mantém-se até a remover.

<figure><img src="../../../.gitbook/assets/dbdc167_document-type-menu_pt_20261010.png" alt="Menu de adição no painel em português mostrando Fatura como um tipo de documento disponível"><figcaption>Adicione uma aba de tipo de documento pelo menu de adição.</figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc167_invoice-tab_pt_20261010.png" alt="Aba do tipo de documento Fatura selecionada no painel em português, com o ícone de remoção visível"><figcaption>Escolha a aba para aplicar o filtro de tipo; use × para remover a aba.</figcaption></figure>

Se o menu **+** não tiver tipos, peça a um administrador para verificar quais tipos de documento estão ativos para a sua organização. Consulte [Tipos de documento](../../../administration-and-setup/settings/global-settings/document-types/README.md). Para guardar uma combinação de filtros e voltar a utilizá-la mais tarde, consulte [Painéis pessoais](personal-dashboards.md).

**Que filtro oculta o documento?** · [Importação e pesquisa](../../../practice/50-cases.md#set-1)

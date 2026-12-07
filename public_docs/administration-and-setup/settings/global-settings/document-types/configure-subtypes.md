# Configurar subtipos

Use um subtipo de documento quando faturas do mesmo tipo de documento precisam de campos diferentes, um layout de validação diferente ou scripts de processamento próprios. Comece por [criar um subtipo](document-sub-types.md#adicionar-um-subtipo), depois abra **Configurações → Processamento de documentos → Tipos de documentos**, escolha o tipo de documento e abra **Subtipos de documentos**. Na linha do subtipo, abra **Ações** (os três pontos). O menu oferece **Campos**, **Construtor de layout** e **Roteiros**; também contém [Cópia, Editar e Excluir](using-actions.md).

<figure><img src="../../../../.gitbook/assets/subtype-actions-menu-pt-20261011.png" alt="Menu Ações de um subtipo de documento mostrando Campos, Construtor de layout, Roteiros, Cópia, Editar e Excluir"><figcaption><p>Escolha a parte do subtipo que deseja configurar.</p></figcaption></figure>

## Campos

Selecione **Campos** para decidir quais informações os usuários veem e inserem para este subtipo. Você pode selecionar **Criar campo** dentro de um grupo, marcar um campo existente como obrigatório, somente leitura ou oculto, e ajustar as opções de reconhecimento. Selecione **Salvar configurações** depois de fazer alterações. A página tem uma segunda aba, com o nome do tipo de documento pai e terminada em **Fields (ReadOnly)**, que mostra os campos herdados do tipo de documento pai. Use [Adicionando e Editando Campos](fields/adding-and-editing-fields.md) para os passos, [Configurando Propriedades de Campo](fields/configuring-field-properties-1.md) para as opções de coluna, e [Configurações de dados mestre](fields/master-data-settings.md) quando um campo deve usar dados de consulta.

<figure><img src="../../../../.gitbook/assets/subtype-fields-pt-20261011.png" alt="Configurações de campo em português para um subtipo de fatura, com grupos de campos, colunas de propriedades e Salvar configurações"><figcaption><p>Configurações de campo de um subtipo de fatura.</p></figcaption></figure>

## Construtor de layout

Selecione **Construtor de layout** para organizar grupos e campos na tela de validação do documento. A parte esquerda lista os elementos; a parte direita aceita um documento de exemplo para pré-visualização. Verifique o resultado e selecione **Salvar** quando o layout estiver pronto. O [guia do Construtor de Layout](../../../setup/document-types/layout-builder.md) explica os elementos, a pré-visualização do documento e como salvar um layout.

<figure><img src="../../../../.gitbook/assets/subtype-layout-pt-20261011.png" alt="Construtor de layout em português para um subtipo de fatura, mostrando grupos, importação de pré-visualização e Salvar"><figcaption><p>Layout do subtipo antes de adicionar um documento de exemplo.</p></figcaption></figure>

## Roteiros

Selecione **Roteiros** para ver os scripts deste subtipo. Em uma lista vazia, selecione **Criar roteiro** ou **Novo** para começar; a pesquisa e os filtros **Todos**, **Ativo** e **Inativo** ajudam a encontrar os scripts existentes. Siga [Criando e Editando Scripts](script/creating-and-editing-scripts.md) para criar um, e [Ativação e Gestão de Scripts](script/script-activation-and-management.md) antes de ativá-lo para o processamento.

<figure><img src="../../../../.gitbook/assets/subtype-scripts-pt-20261011.png" alt="Lista de scripts em português para um subtipo de fatura, com Novo e os filtros de status"><figcaption><p>Um subtipo sem scripts mostra uma lista vazia.</p></figcaption></figure>

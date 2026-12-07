# Listas de valores

## Visão geral

Uma lista de valores fornece opções predefinidas para um campo, como tipos de fatura ou moedas. Cada entrada tem um **Valor** guardado e pode ter **Sinônimos** e **Rótulos** traduzidos. Use listas ao configurar listas pendentes em [Campos](../global-settings/document-types/fields/README.md) e na validação de campos.

As listas e as entradas podem ser limitadas a uma suborganização. As traduções controlam o rótulo apresentado para um idioma; o valor subjacente permanece o mesmo. Se não existir um rótulo para o idioma do utilizador, o valor subjacente serve de alternativa.

## Como aceder

Abra **Configurações → Processamento de Documentos** (grupo **Processamento de Documentos** da barra lateral), expanda **Dados mestres** e selecione **Listas de valores**.

Use **Listas de pesquisa**, no painel esquerdo, para encontrar uma lista e depois selecione o seu nome. As entradas aparecem à direita. Um número junto ao nome da lista mostra a quantidade de entradas carregadas. O ícone de pasta com estrela identifica uma lista definida pelo sistema.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-pt.png" alt="Vista inicial das Listas de valores com a pesquisa de listas e Novo, antes de selecionar uma lista; os nomes configurados estão ocultos"><figcaption><p>Encontre e selecione uma lista no painel esquerdo para abrir as suas entradas. Os nomes configurados estão ocultos nesta vista geral.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc-36-selected-system-list-pt-20261031.png" alt="A lista do sistema selecionada abre a tabela de valores. A-Z e Z-A ordenam os valores; Adicionar linha abre o formulário."><figcaption><p>Selecionar uma lista existente abre a tabela de entradas. A-Z e Z-A ordenam os seus valores; Adicionar linha abre o formulário de uma nova entrada.</p></figcaption></figure>

## Como adicionar ou eliminar uma lista

### Criar uma nova lista de valores

1. Selecione **Novo** acima dos nomes das listas, no painel esquerdo.
2. Introduza um **Nome**.
3. Opcionalmente, selecione **Suborganizações** para limitar o âmbito da lista.
4. Selecione **Salvar** para a criar. Feche a janela com o **X** para sair sem criar uma lista.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-pt-20261031.png" alt="Novo abre a janela vazia Criar nova lista com Nome, Suborganizações, X e Salvar."><figcaption><p>Novo abre esta janela. O nome identifica a lista; Suborganizações limita o seu âmbito. Salvar cria a lista.</p></figcaption></figure>

### Como eliminar uma lista

Para uma lista criada pela sua organização, abra o menu de três pontos junto ao nome e utilize a opção de eliminação. Uma caixa de diálogo de confirmação pergunta se pretende removê-la. Confirme apenas a lista pretendida. As listas definidas pelo sistema não têm menu de eliminação.

## Como adicionar, editar ou remover valores de uma lista existente

### Adicionar valores manualmente

1. Selecione a lista no painel esquerdo.
2. Selecione **Adicionar linha** acima da tabela. O formulário **Criar valores** abre-se abaixo da tabela.
3. Introduza o **Valor** guardado e, se necessário, a **Suborganização**.
4. Opcionalmente, adicione **Sinônimos**. Prima **Enter** depois de cada um para que se torne uma etiqueta.
5. Em **Traduções**, selecione uma **Linguagem** e introduza um **Rótulo** não vazio. Uma nova entrada exige pelo menos uma tradução completa.
6. Selecione **Salvar** para guardar a entrada, ou **Cancelar** para fechar o formulário sem guardar.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-pt-20261031.png" alt="Adicionar linha abre Criar valores abaixo da tabela: Valor, Suborganização, Sinônimos, Linguagem, Rótulo e Adicionar tradução. Salvar cria o valor; Cancelar descarta o rascunho não guardado."><figcaption><p>Adicionar linha abre o formulário da entrada abaixo da tabela. Introduza o valor e pelo menos um rótulo de idioma antes de guardar; Cancelar sai do formulário sem guardar uma entrada.</p></figcaption></figure>

### Editar valores existentes

Selecione uma linha para abrir o seu formulário de edição abaixo da tabela, ou use a edição no menu **Ações** da linha. Altere os campos editáveis e guarde o formulário. **Cancelar** descarta a edição não guardada. Os campos protegidos permanecem só de leitura; o Valor guardado também pode ficar bloqueado quando já existem traduções.

O menu da linha também oferece a duplicação. Para duplicar várias entradas, selecione as respetivas caixas e use o controlo de cópia acima da tabela. A duplicação cria entradas adicionais.

### Eliminar valores

Para uma entrada criada pela sua organização, o menu **Ações** da linha inclui a eliminação. Esta ação remove a entrada, por isso escolha-a apenas para uma entrada que pretende remover. As entradas definidas pelo sistema não oferecem esta ação.

## Adicionar traduções aos seus valores

No formulário da entrada, escolha a **Linguagem** e introduza o seu **Rótulo**. Selecione **Adicionar tradução** para outro idioma e rótulo. Preencha ou remova as linhas de tradução vazias adicionais antes de guardar. Quando existe uma linha de tradução removível, o respetivo controlo de lixeira remove essa tradução do formulário; guarde o formulário para gravar a alteração.

## Listas e linhas definidas pelo sistema

As listas do sistema são marcadas com um ícone de pasta com estrela e não podem ser eliminadas. Podem conter entradas adicionais criadas pela sua organização.

As entradas definidas pelo sistema e as traduções herdadas têm campos protegidos. Use os controlos editáveis para as entradas e traduções da sua própria organização. A ausência da ação de eliminação identifica uma entrada protegida; uma lista do sistema pode conter entradas protegidas e entradas criadas pela organização.

## Vídeo tutorial: Dados mestres e listas de valores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/pt.mp4" %}
Fontes de dados mestres, listas de valores e configurações de dados mestre no DocBits
{% endembed %}

O vídeo mostra as fontes de dados mestres, as listas de valores e as configurações de dados mestre de um tipo de documento.

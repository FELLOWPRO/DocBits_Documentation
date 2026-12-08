# Listas de valores

## Visão geral

Uma lista de valores fornece opções predefinidas para um campo, como tipos de fatura ou moedas. Cada entrada tem um **Valor** guardado e pode ter **Sinônimos** e **Rótulos** traduzidos. Use listas ao configurar listas pendentes em [Campos](../global-settings/document-types/fields/README.md) e na validação de campos.

As listas e as entradas podem ser limitadas a uma suborganização. As traduções controlam o rótulo apresentado para um idioma; o valor subjacente permanece o mesmo.

Altere uma lista quando os seus dados mestres mudarem, por exemplo quando é introduzido um novo tipo de fatura. Os campos e as regras de validação que se referem a uma lista leem as suas entradas; por isso, verifique onde uma lista é utilizada antes de renomear ou eliminar as suas entradas.

## Como aceder

Abra **Configurações → Processamento de Documentos** (grupo **Processamento de Documentos** da barra lateral), expanda **Pesquisar Dados Mestres** e selecione **Lista de Valores**.

Use **Listas de pesquisa**, no painel esquerdo, para encontrar uma lista e depois selecione o seu nome. As entradas aparecem à direita. Um número junto ao nome da lista mostra a quantidade de entradas carregadas. O ícone de pasta com estrela identifica uma lista definida pelo sistema.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-pt.png" alt="Vista inicial das Listas de valores com a pesquisa de listas e Novo, antes de selecionar uma lista; os nomes configurados estão ocultos"><figcaption><p>Encontre e selecione uma lista no painel esquerdo para abrir as suas entradas. Os nomes configurados estão ocultos nesta vista geral.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-pt.png" alt="Lista Invoice Type selecionada no painel esquerdo; a barra de ferramentas mostra Ordenar por: Valor com A-Z e Z-A, Importar CSV e Adicionar linha acima da tabela com Valor, Suborganização, Sinônimos, Linguagem e Rótulo"><figcaption><p>Selecionar uma lista abre a tabela de entradas. A barra de ferramentas oferece a ordenação, <strong>Importar CSV</strong> e <strong>Adicionar linha</strong>.</p></figcaption></figure>

### A tabela de entradas

A barra de ferramentas acima da tabela oferece **Ordenar por: Valor** com **A-Z** e **Z-A**, **Importar CSV** e **Adicionar linha**. A tabela tem as colunas **Valor**, **Suborganização**, **Sinônimos**, **Linguagem** e **Rótulo**, além de um menu **Ações** por linha.

- Selecione o cabeçalho **Valor**, **Suborganização** ou **Sinônimos** para ordenar por essa coluna.
- Arraste o cabeçalho de uma coluna para alterar a ordem das colunas. A ordem é memorizada apenas no seu navegador, pelo que não muda para outros usuários.
- Use a caixa de seleção de uma linha, ou a caixa do cabeçalho para selecionar todas as linhas. Com linhas selecionadas, aparece acima da tabela um controlo de cópia para **Duplicate**.

## Como adicionar ou eliminar uma lista

### Criar uma nova lista de valores

1. Selecione **Novo** acima dos nomes das listas, no painel esquerdo.
2. Introduza um **Nome**. O nome só pode conter letras e sublinhados e tem de ser único; um nome já existente é rejeitado com "Already exists".
3. Opcionalmente, selecione **Suborganizações** para limitar o âmbito da lista. Deixe vazio se a lista deve estar disponível para toda a organização.
4. Selecione **Salvar** para a criar. Feche a janela com o **X** para sair sem criar uma lista.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-pt-20261031.png" alt="Novo abre a janela vazia Criar nova lista com Nome, Suborganizações, X e Salvar."><figcaption><p>Novo abre esta janela. O nome identifica a lista; Suborganizações limita o seu âmbito. Salvar cria a lista.</p></figcaption></figure>

### Como eliminar uma lista

Para uma lista criada pela sua organização, abra o menu de três pontos junto ao nome e selecione **Delete**. Uma caixa de diálogo de confirmação pergunta se pretende removê-la. Confirme apenas a lista pretendida. As listas definidas pelo sistema não têm menu de eliminação.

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

Selecione uma linha para abrir o seu formulário **Edit Value** abaixo da tabela, ou use **Edit** no menu **Ações** da linha. Altere os campos editáveis e selecione **Save Changes**. **Cancelar** ou o **X** no cabeçalho do formulário descarta a edição não guardada. Selecionar de novo a mesma linha fecha o formulário. Os campos protegidos permanecem só de leitura; o Valor guardado também pode ficar bloqueado quando já existem traduções.

O menu da linha também oferece **Duplicate**. Para duplicar várias entradas, selecione as respetivas caixas e use o controlo de cópia acima da tabela. A duplicação cria entradas adicionais.

### Eliminar valores

Para uma entrada criada pela sua organização, o menu **Ações** da linha inclui **Delete**. **Delete** remove a entrada de imediato. Não existe caixa de diálogo de confirmação nem forma de anular, por isso escolha-a apenas para uma entrada que pretende remover. (Eliminar uma lista inteira, pelo contrário, pede confirmação.) As entradas definidas pelo sistema não oferecem esta ação.

## Importar valores a partir de CSV

Use **Importar CSV** para adicionar ou atualizar muitas entradas da lista selecionada de uma só vez, em vez de as introduzir uma a uma com **Adicionar linha**. Use-o para a carga inicial de uma lista grande de dados mestres ou para atualizações periódicas em massa a partir de outro sistema.

1. Selecione a lista no painel esquerdo e selecione **Importar CSV** na barra de ferramentas. A caixa de diálogo **Importar valores de CSV** abre-se para essa lista.
2. Se precisar de um modelo, transfira **CSV de exemplo: um idioma** ou **CSV de exemplo: vários idiomas** na caixa de diálogo.
3. Escolha o **Arquivo** (um ficheiro `.csv`).
4. Defina o **Delimitador**. A predefinição é `;`; `,` também está disponível. Escolha o que o seu ficheiro realmente utiliza, caso contrário o cabeçalho não é reconhecido.
5. Opcionalmente, selecione uma **Suborganização** (apresentada apenas se a sua organização tiver suborganizações) para lhe atribuir as entradas importadas.
6. Para um ficheiro antigo de um só idioma com uma coluna `label`, defina **Idioma da coluna label**. A predefinição é inglês; não é necessário para ficheiros com uma coluna por idioma.
7. Selecione **Importar CSV**. O botão fica desativado até ser escolhido um ficheiro. **Fechar** sai da caixa de diálogo sem importar.

**Formato do ficheiro**

- A primeira linha indica os nomes das colunas. Os nomes não distinguem maiúsculas de minúsculas e a ordem não importa.
- `value` é obrigatória. Adicione pelo menos uma coluna de idioma com os códigos de idioma `en-us`, `de`, `fr`, `es-es`, `it`, `nl` ou `zh`. Uma coluna `synonyms` é opcional.
- Apenas as células preenchidas são gravadas. Uma célula vazia, ou uma coluna de idioma que falte no ficheiro, deixa inalterado o rótulo existente nesse idioma; assim, um ficheiro de um só idioma nunca remove rótulos de outros idiomas.
- As entradas que já existem na lista são atualizadas em vez de duplicadas; o mesmo valor não pode aparecer duas vezes no mesmo ficheiro.
- Um valor pode ter no máximo 100 carateres e um rótulo no máximo 255 carateres.

Após a importação, a caixa de diálogo indica quantos valores e rótulos foram criados e atualizados. Se o ficheiro for rejeitado, a caixa de diálogo lista as linhas afetadas com o motivo, por exemplo uma coluna `value` em falta, uma coluna de idioma não suportada ou um valor duplicado, e nada do ficheiro é guardado. Corrija as linhas e importe novamente.

## Adicionar traduções aos seus valores

No formulário da entrada, escolha a **Linguagem** e introduza o seu **Rótulo**. Os idiomas disponíveis são inglês, alemão, francês, espanhol, italiano, neerlandês e chinês. Selecione **Adicionar tradução** para outro idioma e rótulo. Preencha ou remova as linhas de tradução vazias adicionais antes de guardar. Quando existe uma linha de tradução removível, o respetivo controlo de lixeira remove essa tradução do formulário; guarde o formulário para gravar a alteração.

## Listas e linhas definidas pelo sistema

As listas do sistema são marcadas com um ícone de pasta com estrela e não podem ser eliminadas. Podem conter entradas adicionais criadas pela sua organização.

As entradas definidas pelo sistema e as traduções herdadas têm campos protegidos. Use os controlos editáveis para as entradas e traduções da sua própria organização. A ausência da ação de eliminação identifica uma entrada protegida; uma lista do sistema pode conter entradas protegidas e entradas criadas pela organização.

## Vídeo tutorial: Dados mestres e listas de valores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/pt.mp4" %}
Fontes de dados mestres, listas de valores e configurações de dados mestre no DocBits
{% endembed %}

O vídeo mostra as fontes de dados mestres, as listas de valores e as configurações de dados mestre de um tipo de documento.

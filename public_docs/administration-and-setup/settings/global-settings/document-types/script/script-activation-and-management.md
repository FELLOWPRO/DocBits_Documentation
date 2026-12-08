# Ativação e Gestão de Scripts

## Guia em vídeo: gerir scripts

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/pt.mp4" %}
Gerir os scripts de um tipo de documento
{% endembed %}

O vídeo mostra a lista de scripts com filtro e ordenação, a ativação e desativação de scripts, a cópia, o histórico de versões e a eliminação com confirmação.

Os administradores usam **Roteiros** para gerir regras de processamento de um tipo de documento. Este guia mostra onde encontrar scripts, como ativá-los ou desativá-los e como alterar um script publicado com segurança.

## Encontrar um script

**Pré-requisitos:** o módulo **Document Script** tem de estar ativado para a sua organização (caso contrário, a ligação **Roteiros** não é mostrada) e o editor requer uma conta de administrador. Sem acesso, o editor mostra um cartão **Sem acesso**.

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No tipo de documento que pretende gerir, selecione **Roteiros**. A página lista os scripts desse tipo de documento. Também pode abrir a lista a partir do ícone de scripts no ecrã de validação.
3. Pesquise pelo nome, tipo de documento, subtipo de documento ou gatilho, ou use **Todos**, **Ativo** e **Inativo** (com contadores) para limitar a lista.
4. Abra o painel de **filtro** para filtrar por **Tipo de documento**, **Evento de gatilho** e um intervalo de datas **Modificado de / até**. **Aplicar** aplica o filtro, **Limpar** repõe-no.
5. Escolha a ordenação com os botões de ordenação: **Execution order** (predefinição), **A-Z**, **Z-A**, modificados mais recentes ou mais antigos primeiro.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-pt.png" alt="O painel de filtro aberto da lista de scripts com Evento de gatilho, Modificado de e Modificado para, Limpar Filtros e Aplicar"><figcaption><p>O painel de filtro: Evento de gatilho e um intervalo de datas de modificação. Aplicar aplica o filtro, Limpar Filtros repõe-no.</p></figcaption></figure>

Cada cartão mostra o nome do script, a sua ordem de execução como uma etiqueta numerada, o gatilho, a versão, quem o criou e o modificou pela última vez, e o estado. Um distintivo **Standard** marca um script predefinido que o DocBits fornece: é só de leitura e não pode ser eliminado. O lápis abre o editor; o ícone de cópia duplica o script (a caixa de diálogo sugere o nome "<nome> (Copy)"); o ícone do caixote do lixo elimina o script após uma confirmação. **Novo** abre o editor para um novo script. Quando ainda não existe nenhum script, a página mostra **No scripts yet** com um botão para criar um.

### Trabalhar com vários scripts ao mesmo tempo

Selecione vários cartões para mostrar a barra de seleção. Ela oferece **Ativar**, **Desativar**, **Copiar** e **Eliminar** para todos os scripts selecionados; a eliminação pede confirmação ("Delete Multiple Scripts?") e ignora os scripts **Standard**. Um botão **Exportar** é visível na barra, mas a exportação ainda não está disponível.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-pt.png" alt="Lista de scripts de um tipo de documento, ordenada por ordem de execução, com cada cartão a mostrar junto ao nome do script uma etiqueta numerada com a ordem de execução"><figcaption><p>A etiqueta numerada em cada cartão é a ordem de execução do script.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-659-script-scripts-list-inactive-pt-20261011.png" alt="Lista de scripts para o tipo de documento Fatura com um exemplo de documentação inativo e os filtros Todos, Ativo e Inativo"><figcaption><p>Verifique o estado à direita do cartão do script antes de o alterar.</p></figcaption></figure>

## Definir a ordem de execução

Use **Execution order** para controlar a sequência dos scripts que têm o **mesmo gatilho**: os números mais baixos são executados primeiro. Os scripts com gatilhos diferentes são executados pela ordem dos passos de processamento (por exemplo **After Extraction** antes de **Before Validation**), sejam quais forem os seus números. Os scripts com o gatilho **All** são executados depois dos scripts dos gatilhos específicos.

1. Abra o script no editor.
2. Introduza um número inteiro a partir de 0 em **Execution order**. Deixe o campo vazio para manter 0.
3. Guarde o script. Letras, decimais e números negativos são rejeitados com um erro no campo e nada é guardado.

Se alterar a ordem de execução e depois ativar uma versão, o DocBits guarda primeiro o script e só ativa a versão quando esse registo é bem-sucedido.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-editor-pt.png" alt="Editor de scripts com o campo Execution order à direita do seletor do gatilho"><figcaption><p>A ordem de execução no editor de scripts.</p></figcaption></figure>

## Ativar ou desativar um script

Use o interruptor **Ativo/Inativo** no cartão do script. A alteração é guardada imediatamente; os contadores da lista atualizam-se para mostrar o resultado. Um script inativo continua disponível para consulta ou edição, mas não é executado durante o processamento de documentos.

**Verifique o estado depois de criar um script.** Depois de guardar um novo script, olhe para o interruptor **Ativo/Inativo** no seu cartão e coloque-o em **Inativo** se o script for apenas um rascunho ou um exemplo de teste.

## Alterar um script existente

1. Selecione o cartão do script ou o seu ícone de lápis. Uma versão publicada é só de leitura, pelo que não pode escrever diretamente sobre ela.
2. Em **Histórico de Versões**, selecione o ícone de lápis da versão que pretende alterar. Isto cria um **Rascunho** com base nessa versão.
3. Edite o rascunho e selecione o ícone de guardar. Reveja o nome, o tipo de documento, o gatilho e o código antes de guardar.
4. Teste o script alterado processando documentos representativos num ambiente de teste (o editor não tem um botão **Testar**). Quando estiver pronto, selecione o ícone de verificação do rascunho no **Histórico de Versões** para tornar essa versão ativa. O DocBits avisa que as alterações não guardadas se perdem quando ativa outra versão.
5. Regresse à lista de scripts e verifique o interruptor **Ativo/Inativo** do cartão. A versão marcada como **ATIVO** no Histórico de Versões identifica a versão selecionada; o interruptor do cartão controla se o script é executado.

<figure><img src="../../../../../.gitbook/assets/dbdc-659-script-script-published-version-pt-20261011.png" alt="Versão publicada do script apresentada como só de leitura com uma mensagem para a clonar como rascunho"><figcaption><p>Uma versão publicada não pode ser editada diretamente. Use o lápis no Histórico de Versões para criar um rascunho.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-659-script-script-editable-draft-pt-20261011.png" alt="Rascunho editável no Histórico de Versões junto à versão atualmente ativa do script"><figcaption><p>Guarde e verifique o rascunho antes de o tornar a versão ativa.</p></figcaption></figure>

### Histórico de versões

**Mostrar histórico de versões** abre uma lista de todas as versões do script. Cada versão mostra o seu estado (**RASCUNHO**, **ATIVO** ou **APROVADO**), o utilizador e as ações seguintes; use **Carregar mais** para ver versões mais antigas.

* **Marcar como ativa** (ícone de verificação): torna a versão a versão ativa.
* **Restaurar versão**: restaura uma versão mais antiga. Não é oferecido para a versão ativa nem para a aprovada.
* **Criar rascunho** (ícone de lápis): cria um rascunho editável a partir da versão.
* **Eliminar rascunho**: remove um rascunho. É oferecido apenas para rascunhos, e só enquanto o script tiver mais de uma versão.

Quando torna outra versão a versão ativa, o DocBits avisa que as alterações não guardadas se perdem. **Anular alterações não guardadas** na barra de ferramentas descarta as suas edições não guardadas.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-pt.png" alt="O editor de scripts com nome, tipo de documento, gatilho e ordem de execução, o código e o painel Histórico de versões aberto com a versão ativa 2 e a versão aprovada 1"><figcaption><p>O editor com o painel Histórico de versões aberto: a versão 2 está ATIVA e a versão 1 APROVADA. Uma versão publicada é só de leitura; clone-a como rascunho para fazer alterações.</p></figcaption></figure>

Para exemplos de scripts e funções disponíveis, consulte [Scripting no DocBits](scripting-in-docbits/README.md).

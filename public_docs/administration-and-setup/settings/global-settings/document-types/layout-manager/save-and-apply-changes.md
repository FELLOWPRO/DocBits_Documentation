# Salvar e aplicar alterações

As alterações feitas no Layout Builder só entram em vigor depois de salvas. Ao salvar, o layout fica associado ao tipo de documento, para que os novos documentos o utilizem.

## Salvar as alterações

Depois de editar o layout, selecione **Salvar** no canto superior direito do cabeçalho, ou pressione **Ctrl+S** (**Cmd+S** no Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-pt.png" alt="Cabeçalho do Construtor de Layout com o nome do layout, o Tipo de documento e o Tipo de layout à esquerda e, à direita, os botões de ícone Gerar modelo automaticamente, Desfazer, Refazer, Editar JSON, Copiar JSON, Configurações de layout e o botão Salvar esmaecido"><figcaption><p>O cabeçalho do Construtor de Layout sem alterações: <strong>Salvar</strong> está esmaecido.</p></figcaption></figure>

Enquanto você trabalha, o cabeçalho mostra o estado das suas alterações:

- **Salvar** fica esmaecido enquanto o layout não for alterado — não há nada a guardar.
- **Alterações não salvas** aparece assim que você modifica o layout, inclusive ao renomeá-lo. **Salvar** fica então disponível.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-pt.png" alt="Cabeçalho do Construtor de Layout com a indicação Alterações não salvas ao lado dos botões de ícone, com Desfazer disponível e Salvar ativo"><figcaption><p>A indicação <strong>Alterações não salvas</strong> aparece enquanto o layout ainda não foi salvo.</p></figcaption></figure>

Após salvar com êxito, a indicação é substituída pela hora em que o layout foi salvo pela última vez.

Um layout **System default** não pode ser alterado. O cabeçalho dele mostra "This is a system default layout and cannot be edited." e não tem botão **Salvar**. [Clone](README.md) o layout na aba **Layouts** e edite a cópia.

### A verificação antes de salvar

Antes de um layout ser guardado, o DocBits verifica-o. Se algo estiver errado, uma caixa de diálogo lista todos os problemas, e ao selecionar uma entrada você salta para o elemento no canvas:

- o layout **não tem nome** (todo layout precisa de um — renomeie-o com o lápis ao lado do nome),
- um **campo é usado duas vezes** no layout,
- um **grupo está vazio**,
- um campo do layout **já não existe** nas [Configurações de Campos](../fields/configuring-field-properties-1.md) do tipo de documento, por exemplo porque foi renomeado.

Para o último caso, a caixa de diálogo oferece **Remove missing fields** e **Remove missing fields (and save)**. Ambos retiram do layout os elementos afetados; depois você pode colocar o campo de novo com o novo nome. Corrija os outros problemas no canvas e selecione **Salvar** novamente. Layouts com um nome de campo usado duas vezes também são recusados, com uma mensagem que indica o campo.

### Sair com alterações não salvas

Se você tentar sair do Layout Builder com alterações não salvas, o DocBits pergunta **Descartar alterações?**. Selecione **Cancelar** para permanecer e salvar, ou **OK** para sair sem salvar. A mesma pergunta aparece ao mudar o tipo de documento, o tipo de layout ou, no construtor baseado na origem, a origem. Se você fechar a aba do navegador, é o próprio navegador que avisa.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-pt.png" alt="Caixa de diálogo pedindo a confirmação da saída do Layout Builder com alterações não salvas"><figcaption>Confirmação exibida ao sair com alterações não salvas.</figcaption></figure>

## Outras ações do cabeçalho

As outras ações de layout são botões de ícone separados ao lado de **Salvar**; passe o rato sobre um ícone para ver o nome dele:

- **Undo** e **Redo** — voltam atrás e avançam nas suas edições no construtor. **Ctrl+Z** desfaz, **Ctrl+Shift+Z** (ou **Ctrl+Y**) refaz; no Mac use **Cmd** em vez de **Ctrl**. Dentro de um campo de texto vale o desfazer do próprio navegador.
- **Editar JSON** (num layout somente de leitura: **Ver JSON**) — mostra ou edita a definição bruta do layout em JSON. Use-o apenas se você conhecer o formato do layout.
- **Copiar JSON** — copia a definição do layout para a área de transferência.
- **Configurações de layout** — abre as configurações gerais do layout, veja abaixo.
- **Gerar modelo automaticamente** — cria um layout automaticamente a partir dos campos do tipo de documento. Disponível apenas em layouts de Field Validation.
- **Apply Default layout to Origins** e **Use default template** — só são exibidos quando **Manage Layouts** está desligado para o tipo de documento (o construtor baseado na origem, veja [Origin Layouts](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** copia o layout padrão para os layouts das origens que você selecionar; **Use default template** repõe o layout atual para o padrão depois de você confirmar. Ambos substituem a disposição que você vê, portanto verifique antes o tipo de documento e o layout, ou clone o layout antes.

{% hint style="warning" %}
**Gerar modelo automaticamente** e **Use default template** substituem a disposição no construtor. Verifique o resultado antes de selecionar **Salvar**.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-pt.png" alt="Caixa de diálogo Configurações de layout com as quatro caixas de seleção Mostrar índice da guia, Gerar índice de tabulação automaticamente, Desativar extração e Contador de tempo gasto na validação"><figcaption><p>A caixa de diálogo <strong>Configurações de layout</strong>.</p></figcaption></figure>

### Configurações de layout

**Configurações de layout** abre uma pequena caixa de diálogo com caixas de seleção para todo o layout:

- **Mostrar índice da guia** — mostra o número do índice de tabulação nos campos do construtor, para você verificar a ordem de tabulação. É um auxílio de exibição para a edição.
- **Gerar índice de tabulação automaticamente** — os índices de tabulação são atribuídos automaticamente aos campos de entrada, em ordem sequencial.
- **Desativar extração** — oculta a caixa cinza de confirmação da extração na tela de validação de campos.
- **Contador de tempo gasto na validação** — mostra um contador de tempo gasto na vista de validação.

Lembre-se de selecionar **Salvar** depois de alterar uma configuração.

## Aplicar as alterações

Um layout não é copiado para um documento. O DocBits escolhe o layout de um documento sempre que ele é aberto, e novamente depois de salvo, verificando as [regras de seleção](layout-selection-rules.md) com os valores atuais do documento:

- Depois de salvo, o layout atualizado é usado por todos os documentos que as regras lhe atribuem, novos e já processados.
- Para mudar o layout que um documento recebe, altere as regras de seleção, não o layout.

## Testar as alterações

Depois de salvar, abra um documento desse tipo de documento e verifique se os campos e os grupos aparecem como esperado. Se algo estiver faltando, volte ao Layout Builder, ajuste o layout e salve novamente.

# Annotation Mode

O Annotation Mode permite colocar anotações diretamente em um documento durante a validação. Você pode editar, mover ou excluir uma anotação antes de baixar um PDF anotado. O administrador precisa primeiro ativar o recurso para a organização. Se um documento contiver anotações, elas são incluídas na **exportação para o IDM**.

## Ativar o Annotation Mode

Um administrador abre **Settings → Document Processing → Module → Document Integration → Document Type** e liga **Annotation Mode**. Se você não vir o botão de anotação durante a validação, peça a um administrador que verifique essa configuração e o seu acesso.

<figure><img src="../../../../.gitbook/assets/dbdc-123-annotation-settings-en-20261101.png" alt="Seção Document Type em inglês com Workflow Builder e Annotation Mode ativados"><figcaption><p><em>Imagem · inglês</em> — O cartão Document Type em Settings → Document Processing → Module → Document Integration. Neste exemplo, o Annotation Mode aparece ativado.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
Tutorial do Annotation Mode do DocBits: adicionar notas na validação e baixar com ou sem anotações
{% endembed %}

## Adicionar uma nota durante a validação

1. Abra o documento na [tela de validação](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Selecione o **balão de fala** na barra de ferramentas à direita. A dica dele diz **Activate annotation-mode**. Selecione-o novamente para sair do Annotation Mode.
3. Arraste sobre a parte do PDF em que a nota deve aparecer. Uma pequena barra de ferramentas aparece ao lado da área selecionada.
4. Selecione a **caneta** para abrir **Create/Edit Annotation**. Digite a nota em **Annotation-Text**. Você pode escolher a fonte e o tamanho, usar **Bold** ou *Italic* e definir **Text-Color**. **Cancel** fecha a caixa de diálogo sem aplicar o texto; **Save** o aplica à anotação selecionada.
5. Use o botão de **disquete** na barra de ferramentas da anotação para salvar a alteração. Use o botão de **lixeira** para remover a anotação se ela não for mais necessária.

<figure><img src="../../../../.gitbook/assets/annotation-mode-toolbar-en.png" alt="Botão de balão de fala na barra de ferramentas de validação para entrar no Annotation Mode"><figcaption><p><em>Imagem · inglês</em> — Abra o Annotation Mode pela barra de ferramentas de validação.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-edit-toolbar-en.png" alt="Barra de ferramentas da anotação com caneta para editar, disquete para salvar e lixeira para excluir"><figcaption><p><em>Imagem · inglês</em> — A barra de ferramentas aparece depois que você seleciona uma área no PDF.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-en.png" alt="Caixa de diálogo Create/Edit Annotation com fonte, tamanho, negrito, itálico, cor do texto, caixa de texto, Cancel e Save"><figcaption><p><em>Imagem · inglês</em> — Escreva e formate a nota na caixa de diálogo da anotação.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-filled-en.png" alt="Caixa de diálogo da anotação com o texto de exemplo Please check this amount entered before saving"><figcaption><p><em>Imagem · inglês</em> — Revise a nota antes de selecionar Save.</p></figcaption></figure>

## Gerenciar uma nota existente

Selecione uma nota no Annotation Mode para exibir a barra de ferramentas dela. Use a **caneta** para alterar o texto ou a formatação, arraste a nota selecionada para movê-la ou use a **lixeira** para excluí-la. Você pode criar várias anotações no mesmo documento. As anotações só ficam visíveis enquanto o Annotation Mode está ativo e aparecem no PDF depois de salvas. O botão de balão de fala não mostra se um documento já tem notas; ative o Annotation Mode para vê-las.

<figure><img src="../../../../.gitbook/assets/annotation-mode-saved-en.png" alt="Nota de exemplo salva em inglês em uma fatura sintética, com os botões de editar, salvar e excluir abaixo dela"><figcaption><p><em>Imagem · inglês</em> — Uma nota salva permanece visível no documento no Annotation Mode.</p></figcaption></figure>

As anotações também estão disponíveis na [aprovação de documentos](../../global-settings/document-types/more-settings/approval/README.md), onde você pode visualizá-las, adicioná-las e alterá-las. Para a saída pelo Infor IDM, consulte [Exporting to IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## Baixar o PDF original ou anotado

No **Dashboard**, abra o menu de ações de três pontos do documento. Escolha **Download** para o PDF original ou **Download annotated PDF** para a versão com as notas salvas. A opção anotada aparece depois que uma anotação é salva. O menu também oferece **Validate** (abrir a tela de validação), **Assign to** (escolher uma pessoa), **Document flow** (ver o [fluxo do documento](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)), **Restart** (processar o documento novamente), **Document Logs** (ver a atividade) e **Delete** (remover o documento). Use essas ações somente quando pretender alterar ou inspecionar o documento. Todas as entradas, as respetivas condições e efeitos estão explicados em [Ações de linha](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md).

<figure><img src="../../../../.gitbook/assets/annotation-mode-download-menu-en.png" alt="Menu de ações do painel com Download para o PDF original e Download annotated PDF para as notas salvas"><figcaption><p><em>Imagem · inglês</em> — Escolha no menu de ações do documento a versão do PDF de que você precisa.</p></figcaption></figure>

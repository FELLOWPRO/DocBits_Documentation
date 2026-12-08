# Editando e excluindo colunas

As caixas controlam valores obrigatórios, edição e visibilidade. Use AI é configurado separadamente na lista de três estados explicada abaixo.

Os indicadores e Use AI são alterados diretamente na lista. O título é editado diretamente ou na caixa de diálogo *Update translation key* (veja abaixo).

**Onde:** Settings → Document Processing → Document Types → cartão do tipo de documento → ligação **Tables** (somente administradores)

## Alterando um indicador

Marque ou desmarque a caixa de seleção na linha. A alteração é salva imediatamente; nenhuma mensagem de confirmação aparece.

| Indicador | Ativado | Desativado |
|---|---|---|
| **Is Required** | A aprovação é bloqueada enquanto a coluna estiver vazia em qualquer linha; a tela de validação marca a célula. | Células vazias são permitidas. |
| **Read Only** | O valor é exibido, mas não pode ser sobrescrito. Use para valores que vêm de uma consulta ou de um script. | Os usuários podem editar a célula. |
| **Hidden** | A coluna desaparece da tela de validação e da exportação. Os dados dela são mantidos. | A coluna é exibida e exportada. |

{% hint style="info" %}
Os indicadores passam a valer para documentos enviados ou reiniciados **depois** da alteração. Documentos abertos mantêm a tabela atual até serem reiniciados.
{% endhint %}

## Renomeando o título

Há duas formas:

* Clique no título na lista, altere o texto na janela *Update title* e pressione Enter.
* Clique no ícone de tradução na coluna *Actions* para abrir a caixa de diálogo *Atualizar chave de tradução*. Ela mostra o *Nome da coluna* (somente leitura), o *Título* e a *Chave de tradução* (somente leitura, com um botão de geração automática), e os botões **Voltar** e **Atualizar**. Uma mensagem de confirmação aparece após **Atualizar**.

<figure><img src="../../../../../.gitbook/assets/table-columns-translation-key-20261207-pt.png" alt="Caixa de diálogo Atualizar chave de tradução da coluna ITEM_NUMBER com Nome da coluna, Título e Chave de tradução e os botões Voltar e Atualizar"><figcaption><p>A caixa de diálogo <strong>Atualizar chave de tradução</strong>.</p></figcaption></figure>

O ícone de informações ao lado mostra qual rótulo está em vigor no momento e de onde ele vem. Somente o rótulo muda; o *Column name* técnico permanece o mesmo, de modo que scripts, mapeamentos de exportação e regras treinadas continuam funcionando.

## Alterando o tipo ou a tabela

Não é possível. Oculte a coluna (ou exclua-a, se for sua) e adicione uma nova com o tipo correto.

## Excluindo uma coluna

A ação de exclusão só é oferecida para colunas criadas pela sua organização. As colunas padrão não podem ser excluídas; oculte-as em vez disso.

1. Abra o menu de três pontos na coluna *Actions* e escolha **Excluir**. A entrada não existe para colunas padrão.
2. A coluna é excluída imediatamente. Não há caixa de diálogo de confirmação, portanto confira a linha antes de clicar.

<figure><img src="../../../../../.gitbook/assets/table-columns-row-menu-20261207-pt.png" alt="Lista Colunas da tabela com o menu de três pontos de uma linha aberto, com a entrada Excluir"><figcaption><p>O menu de três pontos de uma coluna oferece <strong>Excluir</strong>.</p></figcaption></figure>

O que acontece:

* A coluna é removida da configuração. Os documentos processados **a partir de agora** deixam de a ter.
* Os documentos já extraídos mantêm a coluna e os seus valores até serem reiniciados.
* As regras treinadas que mapeavam esta coluna continuam funcionando para as outras colunas; o mapeamento da coluna excluída é ignorado.
* Se a coluna for referenciada num mapeamento de exportação ou num script, remova essa referência; caso contrário, a exportação ou o script falha com um erro de coluna em falta.

## Desfazendo uma exclusão

Uma coluna excluída não pode ser restaurada a partir da lista. Você pode adicioná-la novamente com o mesmo título: o nome técnico é derivado do título, portanto a nova coluna recebe o mesmo *Column name*. Verifique depois se os mapeamentos e scripts funcionam como esperado.

## Use AI: Padrão, Sim ou Não

Abra [Colunas de tabela](README.md) para o tipo de documento e a tabela corretos. **Use AI** é uma lista de três estados, não uma caixa de seleção. As alterações são salvas imediatamente.

| Opção no menu atual | Significado para o esquema base |
| --- | --- |
| **Default · requested** ou **Default · not requested** | Usa o padrão do DocBits para este tipo de documento e nome de coluna. Padrão não significa sempre ativado nem sempre desativado. |
| **Yes · requested** | Solicita explicitamente esta coluna configurada à IA. |
| **No · not requested** | Exclui a coluna do esquema base, mesmo que pertença à seleção de IA padrão. |

Voltar a **Default** remove a escolha explícita Yes/No. Uma coluna própria recém-criada normalmente não pertence à seleção de IA padrão; defina-a como **Yes** se a IA deve devolvê-la. As colunas de IA padrão não são todas as colunas incorporadas. Verifique o efeito indicado e a prévia.

**Required**, **Read Only** e **Hidden** controlam verificações de completude, edição e visibilidade. Nenhum substitui a escolha de IA. **No** não exclui a coluna nem apaga valores existentes e não impede que regras, scripts ou outras fontes a preencham. O treinamento do fornecedor e as tags de IA adicionais podem ampliar o pedido de uma execução; resolva também ali as instruções contraditórias. O interruptor Structured Output não substitui automaticamente um resultado obtido apenas por regras.

Consulte também [Structured Output para tabelas](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).

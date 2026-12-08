# Colunas de tabela

As colunas de tabela definem quais colunas a tabela de itens de linha de um tipo de documento possui: o que o DocBits extrai para cada coluna, o que o usuário vê na tela de validação e o que é enviado ao ERP na exportação.

**Onde:** Settings → Document Processing → Document Types → cartão do tipo de documento → ligação **Tables** (a página chama-se *Table columns*). Só os administradores a podem abrir. Esta página configura as colunas da tabela de itens de linha, não as colunas do painel.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-pt.png" alt="A lista Colunas da tabela do tipo de documento Fatura com a lista Usar IA de uma coluna aberta, com Padrão, Sim e Não"><figcaption><p>A lista de colunas da tabela. A lista <strong>Usar IA</strong> de uma coluna oferece <strong>Padrão</strong>, <strong>Sim</strong> e <strong>Não</strong>.</p></figcaption></figure>

## O que você vê

Cada linha é uma coluna de uma tabela. A lista mostra:

| Coluna | Significado |
|---|---|
| **Column name** | Nome técnico, gerado a partir do título (maiúsculas, sublinhados). Usado em scripts, mapeamentos de exportação e na API. Não pode ser alterado depois. |
| **Title** | Rótulo exibido na tela de validação. Clique no título para o editar diretamente, ou use o ícone de tradução na coluna *Actions* (*Update translation key*). |
| **Column Type** | Amount, STRING, Date, Number ou BOOLEAN. Determina a validação e a formatação. |
| **Table name** | A tabela à qual a coluna pertence, por exemplo `INVOICE_TABLE`. |
| **Is Required** | O documento não pode ser aprovado enquanto esta coluna estiver vazia em qualquer linha. |
| **Read Only** | Os usuários veem o valor, mas não podem editá-lo. |
| **Hidden** | A coluna não é exibida nem exportada. Usado para desativar colunas padrão de que você não precisa. |
| **Use AI** | Escolha de três estados para a IA: Padrão herda a seleção de IA do tipo de documento, Sim solicita a coluna explicitamente e Não a exclui do esquema base. É independente de Required, Read Only e Hidden. Consulte [Use AI: Padrão, Sim ou Não](editing-and-deleting-columns.md#use-ai-default-yes-or-no). |
| **Actions** | Ícone de tradução: abre a caixa de diálogo *Update translation key*. Ícone de informações: de onde vem o rótulo exibido (sua tradução, o padrão, a chave). Menu de três pontos: *Delete*, somente para colunas criadas pela sua organização; as colunas padrão só podem ser ocultadas. |

Acima da lista, um **campo de pesquisa** filtra as linhas (pesquisa em todas as células). As colunas da lista podem ser reordenadas arrastando; esta ordem é guardada apenas no seu navegador. Dois botões:

* **Create new table**: uma segunda tabela de itens de linha para o tipo de documento (por exemplo, uma tabela de encargos ao lado da tabela de itens). A caixa de diálogo pede um *Table name*: é guardado em maiúsculas, pode conter letras, números, hífen e sublinhado (sem espaços) e tem de ser único.
* **Add new table column**: abre a caixa de diálogo descrita em [Adicionando uma nova coluna](adding-a-new-column.md).

## Colunas padrão e colunas próprias

Todo tipo de documento acompanha um conjunto de colunas padrão (para faturas: número do item, descrição, quantidade, preço unitário, valor total, imposto, …). Elas pertencem ao DocBits, não à sua organização, portanto não podem ser excluídas; oculte-as em vez disso. As colunas que você mesmo adiciona pertencem à sua organização e podem ser excluídas.

{% hint style="info" %}
**As alterações se aplicam somente a novos documentos.** Uma coluna que você adiciona, oculta ou exclui aparece nos documentos enviados ou reiniciados após a alteração. Os documentos que já estão no dashboard mantêm a tabela como foi extraída. Reinicie um documento para que ele use a nova configuração.
{% endhint %}

## Páginas relacionadas

* [Finalidade e uso](purpose-and-use.md): onde as colunas de tabela aparecem
* [Adicionando uma nova coluna](adding-a-new-column.md)
* [Editando e excluindo colunas](editing-and-deleting-columns.md)
* [Melhores práticas](best-practices-2.md)
* [Solução de problemas](troubleshooting-1.md)
* [Structured Output para tabelas](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): como a IA usa as colunas
* [Training Line Fields / Table Training](../../../../setup/document-training/training-line-fields-table-training/README.md): ensine ao DocBits onde fica a tabela de um fornecedor
* [AI Table](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): o que o usuário vê na tela de validação

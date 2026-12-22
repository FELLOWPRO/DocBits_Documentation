# Adicionando uma nova coluna

Adicione uma coluna quando um valor precisar ser capturado por item de linha e as colunas padrão não o cobrirem, como um centro de custo, um número de projeto ou um número de artigo interno.

## Antes de começar

* Decida a qual **tabela** a coluna pertence. A maioria dos tipos de documento tem uma tabela (por exemplo, `INVOICE_TABLE`). Se a lista estiver vazia, clique primeiro em **Create new table**; a caixa de diálogo pede apenas um nome de tabela.
* Decida o **tipo**: **Amount** para valores monetários, **Number** para quantidades, **Date**, **BOOLEAN** para sim/não, **STRING** para todo o resto. A lista mostra exatamente estes rótulos. O tipo não pode ser alterado depois de salvar.
* Verifique se já existe uma **coluna padrão** com o mesmo significado, mas oculta. As colunas ocultas aparecem na lista com o indicador *Hidden* ativado; reexiba-a em vez de criar uma duplicata.

## Etapas

1. Abra **Settings → Document Processing → Document Types** e clique na ligação **Tables** no rodapé do cartão do tipo de documento. A página chama-se *Table columns* e está disponível apenas para administradores.
2. Clique em **Adicionar nova coluna de tabela**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-pt.png" alt="Caixa de diálogo Adicionar nova coluna de tabela com Título, A coluna é obrigatória?, Selecione o tipo de coluna e Selecionar tabela e os botões Cancelar e Prosseguir"><figcaption><p>Adicionar nova coluna de tabela</p></figcaption></figure>

3. Preencha a caixa de diálogo:

| Campo | O que informar |
|---|---|
| **Título** | Rótulo que o usuário vê na tela de validação, por exemplo `Cost Centre`. Use apenas letras e números (a dica da caixa de diálogo diz *Use apenas palavras e números*). Os espaços tornam-se sublinhados; trémas e hífenes são rejeitados. O DocBits deriva dele o *Column name* técnico em maiúsculas (`COST_CENTRE`). |
| **A coluna é obrigatória?** | Marque quando o documento não puder ser aprovado enquanto a coluna estiver vazia em qualquer linha. |
| **Selecione o tipo de coluna** | Consulte a lista de tipos acima. |
| **Selecionar tabela** | A tabela que receberá a coluna. Pré-selecionada quando o tipo de documento tem uma ou duas tabelas. |

4. Clique em **Prosseguir**. Uma caixa de confirmação lembra que a nova coluna vale para **todos os documentos futuros de todos os fornecedores**, não apenas para o documento aberto.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-pt.png" alt="Caixa de confirmação «Criar uma nova coluna na tabela?» com os botões Cancelar e Criar coluna"><figcaption><p>Confirme antes de a coluna ser criada para todos os fornecedores.</p></figcaption></figure>

5. Após criar a coluna, confira as configurações na lista. Read Only e Hidden começam desativadas. Use AI começa em Padrão; uma coluna própria normalmente não é solicitada assim. Escolha Sim para solicitá-la na extração estruturada por IA.

## Depois de adicionar

* A coluna fica **vazia nos documentos existentes**. Ela é preenchida nos documentos enviados ou reiniciados após a alteração.
* Para fornecedores com **regras treinadas**, abra um dos documentos deles no treinamento de tabelas e mapeie a nova coluna; caso contrário, a coluna permanece vazia para esse fornecedor. Consulte [Defining tables and columns](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Para extração estruturada por IA, defina Use AI da coluna própria como Sim e verifique a prévia. Criar a coluna não basta para solicitá-la. Confira associações e instruções do fornecedor, reprocesse um documento de teste e verifique o resultado.
* Adicione a coluna ao **mapeamento de exportação** se o ERP deve recebê-la; consulte [Export](../../../document-processing/export/README.md).

## Mensagens

| Mensagem | Significado |
|---|---|
| *Column name already exists* | Já existe na tabela uma coluna com este nome técnico, possivelmente uma coluna padrão oculta. Escolha outro título ou desative o indicador *Hidden* da coluna existente. |
| *Another column with this name already exists.* | O servidor encontrou uma coluna com este nome ao guardar. Escolha outro título. |
| *Column name already exists – Please activate it in Table Column settings* | Uma mensagem geral mostrada quando a criação da coluna falha. Se o nome não estiver ocupado, verifique o título e o tipo e tente de novo; se continuar a falhar, contacte o suporte. |
| *No table exists. Please create table before creating columns.* | O tipo de documento ainda não tem tabela: clique primeiro em **Create new table**. |

Para saber como a IA usa as colunas, consulte [Structured Output para tabelas](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).

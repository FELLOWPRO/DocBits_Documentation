# And

Use um cartão **And** para decidir se um workflow deve continuar após o seu acionador **When**. Adicione as verificações necessárias antes da ação **Then**. Cada cartão mostra campos para preencher, como **Operator**, **Field Name** ou **Value**; as capturas de ecrã mostram os modelos de cartão disponíveis, não regras concluídas.

No **Workflow Builder**, selecione **Add Card** em **And...**. Escolha uma categoria à esquerda ou escreva o nome de um cartão em **Search Card**. Selecione uma pré-visualização de cartão para o adicionar ao workflow. Pode deslocar-se na lista de pré-visualizações para ver mais cartões. Use **×** para fechar o seletor sem escolher outro cartão. Depois de configurar os cartões, guarde o workflow. Consulte [Workflow](../../) para os passos **When**, **And** e **Then** envolventes.

## Compare with Purchase Order

Use estes cartões para comparar dados de encomendas ou faturas com uma ordem de compra, como preço unitário, data de entrega prometida, encargos ou quantidade. Escolha os campos, o operador e qualquer tolerância que o cartão selecionado peça. Consulte [Compare with Purchase Order](../../and/compare-with-purchase-order/README.md) para os cartões individuais.

<figure><img src="../../../../.gitbook/assets/prior-u035-pt.png" alt="Condições de comparação com ordens de compra."><figcaption><p>Condições de comparação com ordens de compra.</p></figcaption></figure>

## Document Field

Escolha esta categoria para verificar uma caixa de seleção ou o estado de um campo, comparar um campo com um valor ou comparar dois campos. Preencha os marcadores **Field Name** e **Operator** no cartão escolhido. Algumas comparações pedem também uma tolerância. Consulte [Document Field](../../and/document-field/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u036-pt.png" alt="Condições de campos do documento."><figcaption><p>Condições de campos do documento.</p></figcaption></figure>

## Date & Time

Use **Date & Time** para comparar uma data ou hora com um intervalo, ou compare **Today** com uma data escolhida. Selecione o **Operator** e os valores de data no cartão. Consulte [Date & Time](../../and/date-and-time/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u037-pt.png" alt="Condições de data e hora."><figcaption><p>Condições de data e hora.</p></figcaption></figure>

## Document

Use estes cartões quando um workflow depender do **document type** ou da **sub-organization**. Escolha o tipo ou a organização indicada no cartão. Veja [Document](../../and/document/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u038-pt.png" alt="Condições de documento."><figcaption><p>Condições de documento.</p></figcaption></figure>

## Logic

Esta categoria inclui verificações baseadas numa tabela de decisão, numa resposta HTTPS, na disponibilidade de um módulo, num preço de artigo cotado, num valor de probabilidade ou em dois valores. Abra o cartão específico e preencha os marcadores indicados; por exemplo, o cartão HTTPS pede um URL, um método e um código de estado aceite. Veja [Logic](../../and/logic/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u039-pt.png" alt="Condições lógicas."><figcaption><p>Condições lógicas.</p></figcaption></figure>

## Status

Use **Status** para verificar se um documento tem um status escolhido ou se o seu status pertence a um conjunto selecionado. Escolha o **Operator** e **Status** no cartão. Consulte [Status](../../and/status/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u040-pt.png" alt="Condições de status."><figcaption><p>Condições de status.</p></figcaption></figure>

## Table

Estes cartões examinam as linhas de tabela do documento. As opções visíveis incluem verificações de data, padrões de texto, prazo de validade e comparações entre colunas. Selecione o nome da tabela e o nome da coluna antes de escolher um operador ou padrão. Veja [Table](../../and/table/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u041-pt.png" alt="Condições de tabelas de dados."><figcaption><p>Condições de tabelas de dados.</p></figcaption></figure>

## Compare with Quote Price

Use estes cartões para comparar um artigo com dados de preços cotados. As opções visíveis abrangem ID do artigo, tipo de fornecedor, ID do artigo do fornecedor, preço unitário e unidade de medida. O **Operator** e os marcadores de dados dependem do cartão selecionado.

<figure><img src="../../../../.gitbook/assets/prior-u042-pt.png" alt="Condições de preços de propostas."><figcaption><p>Condições de preços de propostas.</p></figcaption></figure>

## Assignee

Use **Assignee** quando a condição depender do utilizador ou grupo atribuído. Escolha se pretende comparar com um utilizador ou grupo ou com um conjunto selecionado. Veja [Assignee](../../and/assignee/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u043-pt.png" alt="Condições de atribuição."><figcaption><p>Condições de atribuição.</p></figcaption></figure>

[Cartões detalhados de comparação de cotações e comportamento Any/All](../quote-comparison-guide.md).

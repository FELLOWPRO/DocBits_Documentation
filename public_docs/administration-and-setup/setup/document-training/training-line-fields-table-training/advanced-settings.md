# Configurações Avançadas

O primeiro item de um pedido ocupa três linhas e o seguinte ocupa apenas uma. Como o DocBits sabe quais linhas pertencem ao mesmo item? No modo de treinamento, você indica onde termina o cabeçalho, como agrupar as linhas e onde separar o texto entre duas colunas.

Abra a tela de extração de tabelas e ative o **Modo de treinamento**. Se nenhuma tabela aparecer, use a detecção automática. Clique na engrenagem **Configurações** acima da tabela detectada. Expanda **Configurações avançadas** para ver as opções de agrupamento.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-pt.png" alt="Modo de treinamento ativo e engrenagem de configurações acima da tabela" width="571"><figcaption></figcaption></figure>

## Contagem de Linhas de Cabeçalho

Conte as linhas que contêm os nomes das colunas e as unidades de medida. Se a primeira linha mostra “Preço” e a segunda indica “em EUR”, as duas fazem parte do cabeçalho.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-pt.png" alt="Nomes das colunas na primeira linha do cabeçalho e moedas na segunda" width="700"><figcaption><p>Nomes das colunas na primeira linha do cabeçalho e moedas na segunda</p></figcaption></figure>

Neste exemplo, digite **2** em **Contagem de linhas de cabeçalho**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-pt.png" alt="Contagem de linhas de cabeçalho definida como 2" width="700"><figcaption></figcaption></figure>

### Por que isso é importante?

Se você indicar apenas uma linha, o DocBits poderá interpretar a segunda como um item. Compare o primeiro item extraído com o documento original.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Antes da correção, a segunda linha do cabeçalho aparece entre os dados."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Após a correção, a tabela começa pelo primeiro item."><figcaption></figcaption></figure>

## Mover Linhas Extras para o Lixo

A descrição de um item pode ocupar várias linhas. Antes de descartar as linhas seguintes, verifique se elas contêm informações importantes, como o código do produto.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-pt.png" alt="Itens com descrições de várias linhas no documento original" width="700"><figcaption><p>Itens com descrições de várias linhas no documento original</p></figcaption></figure>

Se precisar apenas da primeira linha de cada item, selecione **Lixo** em **Mover linhas extras para**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-pt.png" alt="Lixo selecionado como destino das linhas extras" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Tabela extraída com uma linha por item"><figcaption></figcaption></figure>

## Mínimo de Linhas Agrupadas

Se cada item ocupa duas linhas, seis linhas representam três itens. Digite **2** em **Linhas agrupadas mínimas**. Esse valor define quantas linhas são necessárias para formar um grupo.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-pt.png" alt="Mínimo de duas linhas por grupo" width="700"><figcaption></figcaption></figure>

Para descartar também as linhas extras, selecione **Lixo**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-pt.png" alt="Duas linhas de cabeçalho, no mínimo duas linhas por grupo e Lixo como destino" width="700"><figcaption></figcaption></figure>

Abra o menu da coluna que identifica cada grupo, por exemplo, *Posição*, e escolha **Agrupar linhas**. Confira se cada posição aparece apenas uma vez.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Menu da coluna com a opção de agrupar linhas"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Resultado do agrupamento pelo número da posição"><figcaption></figcaption></figure>

## Máximo de linhas agrupadas

Se cada item costuma ocupar duas ou três linhas, digite **3** em **Máximo de linhas agrupadas**. Um bloco de quatro linhas ficará sem agrupamento para que você possa analisá-lo separadamente. Deixe o campo em branco se não precisar de um limite superior.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-pt.png" alt="Mínimo de duas e máximo de três linhas por grupo" width="700"><figcaption></figcaption></figure>

## Colunas de grupos distintos

Quando a mesma chave de agrupamento aparece várias vezes, marque **Colunas de grupos distintos**. O DocBits exibe o valor da chave apenas na primeira ocorrência. Nos grupos seguintes com a mesma chave, a célula correspondente fica vazia. As demais colunas mantêm os valores originais.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-pt.png" alt="Opção Colunas de grupos distintos marcada" width="700"><figcaption></figcaption></figure>

## Agrupamento Reverso

Quando o número da posição aparece abaixo da descrição, as linhas acima do número pertencem a essa posição.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-pt.png" alt="Descrição acima da linha que contém o número da posição e o valor" width="700"><figcaption><p>Descrição acima da linha que contém o número da posição e o valor</p></figcaption></figure>

Marque **Agrupamento reverso** e agrupe as linhas pela coluna que contém a chave. Confira principalmente o primeiro e o último item.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-pt.png" alt="Agrupamento reverso ativo e Lixo selecionado para as linhas extras" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Descrições associadas às posições indicadas abaixo delas"><figcaption></figcaption></figure>

## Dividir texto

Se a descrição e a quantidade aparecerem na mesma célula, verifique primeiro onde está a linha que separa as duas colunas. Marque **Dividir texto**. Na próxima extração, o DocBits dividirá o texto ao longo dessa linha.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-pt.png" alt="Opção Dividir texto marcada no fim das configurações avançadas" width="700"><figcaption></figcaption></figure>

Ao marcar a caixa, você verá uma solicitação de confirmação. Clique em **Prosseguir** para extrair a tabela novamente ou em **Cancelar** para voltar às configurações. Após a extração, confira os valores dos dois lados da linha divisória.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-pt.png" alt="Confirmação da nova extração com os botões Cancelar e Prosseguir" width="346"><figcaption></figcaption></figure>

## Resumo

Antes de salvar as regras, compare o número de itens, a primeira e a última linha, as quantidades e os valores com o documento original. Confira também um item cuja descrição ocupe várias linhas. As regras salvas podem ser aplicadas a outros documentos do mesmo tipo e com o mesmo layout.

**Guias relacionados** · [Treinar campos de linha e tabelas](README.md) · [Treino de documentos](../README.md)

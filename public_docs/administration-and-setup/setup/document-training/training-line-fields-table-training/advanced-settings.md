# Configurações Avançadas

Em alguns documentos, as estruturas de tabela podem ser complexas - abrangendo várias linhas, contendo informações agrupadas ou incluindo linhas extras desnecessárias. As _Configurações Avançadas_ no modo de treinamento permitem ajustar a extração de tabelas para esses casos, melhorando a precisão e consistência.

Para acessar essas configurações, ative o **Modo de Treinamento** e clique no ícone de engrenagem **Configurações** na barra de ação superior:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Contagem de Linhas de Cabeçalho

**Use essa configuração para definir quantas linhas compõem o cabeçalho da tabela.**

Algumas tabelas têm cabeçalhos com várias linhas. Por exemplo, o cabeçalho desta tabela abrange duas linhas:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Defina a **Contagem de linhas de cabeçalho** para corresponder:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### Por que isso é importante?

Se você não definir isso, o DocBits pode tratar a segunda linha como dados em vez de parte do cabeçalho, levando a erros de extração:

**Antes:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Depois:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Mover Linhas Extras para o Lixo

**Use isso para descartar entradas de várias linhas indesejadas, como descrições que transbordam.**

Neste exemplo, a descrição se estende por várias linhas, mas apenas a primeira linha é relevante:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Habilite **Mover Linhas Extras para o Lixo** para remover o excesso:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Resultado após mapeamento:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Mínimo de Linhas Agrupadas

**Use isso quando as linhas precisam ser agrupadas sob uma linha principal (por exemplo, itens de linha com várias sublinhas).**

Aqui, apenas três de seis linhas são relevantes. Duas colunas principais são mapeadas (por exemplo, Posição, Descrição), enquanto outras são tratadas como campos personalizados.

Comece definindo a **Contagem de linhas de cabeçalho** e o **Mínimo de linhas agrupadas**:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

Também habilite **Mover Linhas Extras para o Lixo** para limpar dados irrelevantes:

<figure><img src="../../../../.gitbook/assets/image.png" alt="" width="522"><figcaption></figcaption></figure>

Em seguida, defina a coluna-chave de agrupamento, por exemplo, _Posição_:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Resultado:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Agrupamento Reverso

**Use isso quando a linha de agrupamento aparece** _**após**_ **as linhas que devem ser agrupadas.**

Se a linha que deve ser agrupada com outros dados aparecer _acima_ da chave de agrupamento, habilite esta opção:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Habilite **Agrupamento Reverso**, agrupe por uma coluna principal (por exemplo, Valor líquido) e use **Mover Linhas Extras para o Lixo** se necessário:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Resultado final:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Resumo

Use as _Configurações Avançadas_ para ensinar ao DocBits como lidar com precisão estruturas de tabela mais complexas ou inconsistentes. Essas configurações melhoram a precisão da extração ao considerar:

* Cabeçalhos de várias linhas
* Descrições de várias linhas
* Itens de linha agrupados
* Ordem reversa de dados agrupados

Habilitar essas opções durante o treinamento garante que o DocBits lembre a estrutura correta da tabela para futuros documentos com o mesmo layout.

**Guias relacionados** · [Treinar campos de linha e tabelas](README.md) · [Treino de documentos](../README.md)

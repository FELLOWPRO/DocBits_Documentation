# Gestão de regras

A Gestão de regras define o que o DocBits faz quando uma fatura não corresponde ao seu pedido de compra (PO): por exemplo, quando a quantidade, o preço unitário, os encargos adicionais ou o imposto diferem. Um conjunto de regras descreve, por tipo de diferença, se os valores da fatura são aceites, se são usados os valores do PO e como uma diferença restante é transmitida na exportação (por exemplo, como encargo de linha ou como nota de débito/crédito).

Use-a quando exporta para um ERP e o seu processo exige um tratamento definido dos desvios do PO. Os conjuntos de regras são editados por administradores, normalmente em conjunto com quem é responsável pelo mapeamento da exportação para o ERP. Um conjunto de regras é um ficheiro TOML: pode ser selecionado como ficheiro de mapeamento de uma exportação M3 (veja [Exportação](../export/README.md), opção **Select TOML**) e, por isso, também determina o que é enviado para o ERP.

## Onde encontrar

**Configurações** → **Processamento de Documentos** → **Pesquisar Dados Mestres** → **Gerenciamento de regras** (junto a **Lista de Valores**). Se a entrada não estiver visível, um administrador pode verificar se o módulo Rule Management está ativo em **Configurações** → **Módulos**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-pt.png" alt="Lista da Gestão de regras com o botão New; os nomes dos conjuntos de regras estão ocultos. Alguns cabeçalhos da aplicação permanecem em inglês."><figcaption><p>Lista da Gestão de regras. Os nomes configurados estão ocultos neste exemplo.</p></figcaption></figure>

## A lista de conjuntos de regras

| Coluna | Significado |
| --- | --- |
| **Nome** | Nome do conjunto de regras. As entradas com um selo laranja **Padrão** são modelos fornecidos com o DocBits. |
| **Descrição** | Breve resumo do que o conjunto de regras trata. |
| **Última Modificação Por** | Usuário que alterou o conjunto de regras pela última vez. |
| **Última Modificação Em** | Data e hora da última alteração. |
| **Ações** | O menu da linha (três pontos) oferece **Editar**, **Duplicado** e **Excluir**. **Excluir** não é oferecido nas linhas **Padrão**. |

**Nome** e **Descrição** podem ser ordenados e filtrados; a lista mostra 25 linhas por página.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-pt.png" alt="Lista da Gestão de regras com o menu da linha aberto, com Editar, Duplicado e Excluir"><figcaption><p>O menu da linha de um conjunto de regras: Editar, Duplicado e Excluir.</p></figcaption></figure>

Clique em **Novo** para criar um conjunto de regras. Um novo conjunto de regras parte do modelo predefinido, quando existe um; o **Nome** é obrigatório antes de poder guardar. Clique numa linha (ou escolha **Editar**) para abrir o editor.

{% hint style="info" %}
Os modelos **Padrão** são só de leitura: abrem-se como "Ver Modelo", as caixas de seleção das regras e **Salvar** estão desativados e não podem ser excluídos. Para adaptar um, duplique-o. A cópia recebe o sufixo "(Copy)" e pode ser editada livremente.
{% endhint %}

## O editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-pt.png" alt="Editor de regras com os campos Nome e Descrição, uma linha Adicionar regra com uma lista Seção, a tabela de regras com as colunas Ativo, Nome, Seção e Ações e o ficheiro TOML à direita"><figcaption><p>Editor de regras (modelo padrão, só de leitura): as regras à esquerda, o ficheiro TOML subjacente à direita.</p></figcaption></figure>

* **Nome** e **Descrição** identificam o conjunto de regras na lista.
* **Adicionar regra**: introduza um nome de regra, escolha a **Seção** a que se aplica (**Linhas de Custo**, **Linhas de Impostos**, **Position Lines**, **Tarifas de linha** ou **Cobranças de cabeçalho**) e clique em **Adicionar regra**. A secção **Position Lines** é apresentada como **Linhas de Recibo** na tabela de regras.
* A tabela de regras lista cada regra com a sua caixa de seleção **Ativo**, **Nome** e **Seção**, além de um menu **Ações** (três pontos) com **Delete** para a regra. As regras que não estão ativas não são aplicadas.
* Clique numa regra para a selecionar. O botão **Adicionar regra** passa então a **Update Rule** (com **Cancel**) e abrem-se os painéis **Critérios** e **Ações** dessa regra (veja abaixo).
* O painel **Arquivo TOML** mostra a configuração completa do conjunto de regras em texto. As regras que adiciona são escritas nele; os usuários avançados podem editá-lo diretamente.
* **Salvar** guarda o conjunto de regras.
* **Teste Exportar Json** abre um painel de teste: introduza um **Document id** e clique em **Teste**. Mostra o JSON de exportação que o documento produz atualmente com a configuração de exportação guardada para o seu tipo de documento. As alterações às regras só aparecem aí depois de o TOML ser guardado e atribuído nas definições de exportação (**Select TOML**); as edições não guardadas no editor não são utilizadas. O botão também funciona nos modelos **Padrão**, por isso pode consultar o JSON de exportação deles antes de duplicar um.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-pt.png" alt="O painel de teste ao lado do ficheiro TOML com o campo Document id e o botão Teste"><figcaption><p>O painel de teste abre-se ao lado do ficheiro TOML: introduza um id de documento e clique em Teste.</p></figcaption></figure>

Teste com um documento que represente o desvio que está a configurar antes de confiar num conjunto de regras alterado em produção.

## Como as regras são construídas

Cada regra é composta por critérios e ações, editados nos painéis **Critérios** e **Ações** depois de selecionar uma regra.

* Os **Critérios** decidem quando a regra se aplica. Escolha o valor a comparar (por exemplo quantidade, preço unitário ou encargo por unidade), o **Tipo De Comparação** (**Diferença** ou **Value**) e o **Operador De Comparação** (**Igual**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Tolerância externa**) e introduza o **Valor**. A seleção **Approved** / **Rejected** só é oferecida para **Tolerância externa**. Os critérios individuais podem ser eliminados na tabela de critérios.
* As **Ações** dizem o que fazer quando os critérios se verificam: escolha o **Tipo de ação** (usar a linha de receção, a linha de custo, o encargo de cabeçalho, o encargo de linha ou a linha de imposto, ou criar a entrada correspondente de nota de débito ou de crédito; na nota de crédito também a linha de imposto). Consoante a ação, pode definir valores como quantidade, preço unitário, montante, elemento de custo, sequência, conta contabilística, texto do documento e **Dimension 1** a **Dimension 7**, e opcionalmente ativar **Adicionar expressão de condição** para restringir ainda mais a ação.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-pt.png" alt="Os painéis Critérios e Ações de uma regra selecionada, abaixo da tabela de regras"><figcaption><p>Os painéis Critérios e Ações da regra selecionada.</p></figcaption></figure>

O ficheiro TOML contém ainda um bloco de metadados (versão, revisão, autor, descrição, data de criação e de atualização) e uma configuração de exportação que mapeia os campos do DocBits para os campos da exportação (cabeçalho, linhas de imposto, encargos de cabeçalho do pedido, linhas de receção, encargos de linha do pedido, linhas de custo, nota de débito e nota de crédito). Altere a configuração de exportação apenas em conjunto com as pessoas responsáveis pela exportação para o ERP.

## Exemplos

O [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) percorre 18 casos ilustrativos (quantidade, preço unitário, encargos e imposto, cada um dentro ou fora da tolerância, aprovado ou rejeitado) com números de exemplo.

## Riscos

* Os conjuntos de regras influenciam os resultados do PO Matching e o que é exportado para o ERP. Uma regra errada pode levar a montantes ou documentos errados no sistema de destino.
* Se uma diferença se torna nota de débito, nota de crédito, encargo de linha ou nada, depende do conjunto de regras e do mapeamento da exportação. Confirme o tratamento contabilístico pretendido com a sua equipa financeira.
* Excluir um conjunto de regras (ou uma única regra) tem efeito imediato; não existe pedido de confirmação. Duplique primeiro o conjunto de regras se puder precisar dele novamente.

# Gestão de regras

A Gestão de regras define o que o DocBits faz quando uma fatura não corresponde ao seu pedido de compra (PO): por exemplo, quando a quantidade, o preço unitário, os encargos adicionais ou o imposto diferem. Um conjunto de regras descreve, por tipo de diferença, se os valores da fatura são aceites, se são usados os valores do PO e como uma diferença restante é transmitida na exportação (por exemplo, como encargo de linha ou como nota de débito/crédito).

Use-a quando exporta para um ERP e o seu processo exige um tratamento definido dos desvios do PO. Os conjuntos de regras são editados por administradores, normalmente em conjunto com quem é responsável pelo mapeamento da exportação para o ERP.

## Onde encontrar

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management**. Se a entrada não estiver visível, um administrador pode verificar se o módulo Rule Management está ativo em **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-pt.png" alt="Lista da Gestão de regras com o botão New; os nomes dos conjuntos de regras estão ocultos. Alguns cabeçalhos da aplicação permanecem em inglês."><figcaption><p>Lista da Gestão de regras. Os nomes configurados estão ocultos neste exemplo.</p></figcaption></figure>

## A lista de conjuntos de regras

| Coluna | Significado |
| --- | --- |
| **Nome** | Nome do conjunto de regras. As entradas marcadas como **default** são modelos fornecidos com o DocBits. |
| **Descrição** | Breve resumo do que o conjunto de regras trata. |
| **Última modificação por** | Usuário que alterou o conjunto de regras pela última vez. |
| **Última modificação em** | Data e hora da última alteração. |
| **Ações** | Editar, duplicar ou excluir um conjunto de regras. |

Clique em **New** para criar um conjunto de regras. Um novo conjunto de regras parte do modelo predefinido, quando existe um. Clique num nome (ou escolha editar) para abrir o editor.

{% hint style="info" %}
Os modelos **default** são só de leitura: não pode guardar alterações nem excluí-los. Para adaptar um, duplique-o. A cópia recebe o sufixo "(Copy)" e pode ser editada livremente.
{% endhint %}

## O editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-pt.png" alt="Editor de regras com os campos Name e Description, uma linha Add Rule com uma lista Section, a tabela de regras com as colunas Active, Name e Section e o ficheiro TOML à direita"><figcaption><p>Editor de regras: as regras à esquerda, o ficheiro TOML subjacente à direita.</p></figcaption></figure>

* **Name** e **Description** identificam o conjunto de regras na lista.
* **Add Rule**: introduza um nome de regra, escolha a **Section** a que se aplica (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** ou **Header Charges**) e clique em **Add Rule**.
* A tabela de regras lista cada regra com o seu interruptor **Active**, **Name** e **Section**. As regras que não estão ativas não são aplicadas.
* O painel **TOML-File** mostra a configuração completa do conjunto de regras em texto. As regras que adiciona são escritas nele; os usuários avançados podem editá-lo diretamente.
* **Save** guarda o conjunto de regras.
* **Test Export Json** abre um painel de teste: introduza um **Document id** e clique em **Test** para ver o resultado da exportação desse documento com o conjunto de regras atual.

Teste com um documento que represente o desvio que está a configurar antes de confiar num conjunto de regras alterado em produção.

## Como as regras são construídas

Cada regra é composta por condições e ações.

* As **condições** comparam o valor da fatura com o valor esperado do PO através de um operador (igual a, maior que, maior ou igual a, menor que, menor ou igual a, dentro da tolerância, fora da tolerância) e de um estado de aprovação (**approved**, **rejected** ou **any**).
* As **ações** dizem o que fazer quando as condições se verificam: usar a linha de receção, a linha de custo, o encargo de cabeçalho, o encargo de linha ou a linha de imposto, ou criar a entrada correspondente de nota de débito ou de crédito (linha de receção, linha de custo, encargo de cabeçalho, encargo de linha; na nota de crédito também a linha de imposto).

O ficheiro TOML contém ainda um bloco de metadados (versão, revisão, autor, descrição, data de criação e de atualização) e uma configuração de exportação que mapeia os campos do DocBits para os campos da exportação (cabeçalho, linhas de imposto, encargos de cabeçalho do pedido, linhas de receção, encargos de linha do pedido, linhas de custo, nota de débito e nota de crédito). Altere a configuração de exportação apenas em conjunto com as pessoas responsáveis pela exportação para o ERP.

## Exemplos

O [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) percorre 18 casos ilustrativos (quantidade, preço unitário, encargos e imposto, cada um dentro ou fora da tolerância, aprovado ou rejeitado) com números de exemplo.

## Riscos

* Os conjuntos de regras influenciam os resultados do PO Matching e o que é exportado para o ERP. Uma regra errada pode levar a montantes ou documentos errados no sistema de destino.
* Se uma diferença se torna nota de débito, nota de crédito, encargo de linha ou nada, depende do conjunto de regras e do mapeamento da exportação. Confirme o tratamento contabilístico pretendido com a sua equipa financeira.
* Excluir um conjunto de regras remove a sua configuração. Duplique-o primeiro se puder precisar dele novamente.

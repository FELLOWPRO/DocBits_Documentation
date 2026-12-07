# Árvores de Decisão

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Como criar uma Árvore de Decisão no DocBits (Condições, Políticas, Testes e Exportação)
{% endembed %}

## Visão geral

Uma Árvore de Decisão é uma tabela de regras: descreve condições sobre campos do documento (por exemplo, *Total Amount <= 1000*) e o que deve ser devolvido quando as condições se verificam (por exemplo, um utilizador ou um grupo). O DocBits avalia as regras para um documento e devolve o resultado, pelo que pode automatizar decisões de encaminhamento e atribuição sem programar scripts. Uma utilização comum é escolher o grupo de aprovação de uma fatura com base no seu montante.

As Árvores de Decisão são usadas a partir de workflows: um cartão de workflow pode pedir a uma árvore de decisão um utilizador ou um grupo, por exemplo para atribuir uma tarefa. Consulte [Workflow](../../workflow/README.md).

Abra a página em **Settings → Document Processing → Decision Trees**. Apenas os administradores a podem ver.

#### Componentes principais

* **Lista de Árvores de Decisão**: Esta é a interface principal onde são listadas todas as árvores de decisão existentes. Cada árvore de decisão pode ser associada a um tipo de documento específico, como uma `INVOICE` ou `QUOTE`.
* **Editor de Árvores de Decisão**: Esta interface permite a criação e edição de árvores de decisão, onde pode definir regras, operadores e ações a executar quando determinadas condições são cumpridas.

## Interface da Árvore de Decisão

#### Lista de Árvores de Decisão

A lista de Árvores de Decisão apresenta todas as árvores de decisão configuradas.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-pt.png" alt="Lista de árvores de decisão com nomes e dados da organização ocultos. As linhas ocultas não representam uma lista vazia."><figcaption><p>Lista de árvores de decisão com nomes e dados da organização ocultos. As linhas ocultas não representam uma lista vazia.</p></figcaption></figure>

Cada entrada apresenta:

| Coluna | Descrição |
|--------|-------------|
| **Name** | O nome da árvore de decisão. Clique no nome para abrir o Editor. |
| **Document Type** | O tipo de documento ao qual a árvore se aplica (por exemplo, `INVOICE`, `QUOTE`). |
| **Last Modified By** | O utilizador que editou a árvore pela última vez. |
| **Last Modified At** | Data e hora da última alteração. |
| **Actions** | Menu de três pontos para editar, copiar, exportar ou eliminar a árvore. |

#### Criar uma Árvore de Decisão

1. Clique em **+ Add Decision Tree** no canto superior direito.
2. Introduza um **Name** e selecione o **Document Type**.
3. Utilize o Editor de Árvores de Decisão (abaixo) para definir condições, políticas e resultados.

#### Importar uma Árvore de Decisão

Clique em **Import Decision Tree** para carregar um ficheiro de árvore de decisão exportado anteriormente (formato JSON). Isto é útil para copiar uma árvore entre organizações ou ambientes.

## Editor de Árvores de Decisão

O Editor de Árvores de Decisão permite-lhe configurar regras que regem a forma como as decisões são tomadas.

### **Componentes do Editor de Árvores de Decisão**

* **Select Decision Tree Policy**: Escolhe como várias regras que correspondem são combinadas num único resultado. É obrigatório; uma árvore não pode ser guardada sem política. Consulte [Política da Árvore de Decisão](#politica-da-arvore-de-decisao).
* **Regras**: Cada regra é uma linha. É composta por condições e um resultado.
* **Select Source**: Esta lista pendente permite-lhe especificar o campo de origem a avaliar.
* **Select Operator**: Define o operador lógico (por exemplo, `<=`, `>=`, `=`, `!=`) a aplicar ao campo de origem.
* **Result**: Define o resultado que é devolvido quando todas as condições da linha são cumpridas. Para cada coluna de resultado, escolhe um **Return Type**:

| Return Type | O que a regra devolve |
| --- | --- |
| **Return Value** | Um valor fixo que introduz. |
| **Return User** | Um utilizador. Se forem devolvidos vários utilizadores, apenas o primeiro é atribuído. |
| **Return Group** | Um grupo. |
| **Priority** | Um número de prioridade, usado pela política Priority. |
| **Return Document Field** | O valor de um campo do documento selecionado. |
| **Set Document Field** | Escreve um valor num campo do documento selecionado. |

* **Add New Row**: Permite-lhe adicionar regras adicionais à árvore de decisão.

### Exemplo de configuração de uma Árvore de Decisão

Esta árvore de decisão avalia o campo **Total Amount** e atribui-o a diferentes grupos com base em condições predefinidas. Cada regra compara o montante total com um valor específico e, com base na condição que é verdadeira, é devolvido o **Group** correspondente.

| Regra | Condição | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Esta árvore de decisão avalia duas condições principais para determinar qual o grupo a atribuir: **Total Amount** e **Warehouse Status**. A árvore utiliza limiares baseados no montante total para definir qual o grupo devolvido, com a distinção adicional de saber se o armazém é designado como "Warehouse Main", "Warehouse Sub" ou "Not Warehouse Main".

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Exemplo de Árvore de Decisão Warehouse Status"><figcaption></figcaption></figure>

A forma como várias regras que correspondem são combinadas depende da política que escolher (ver abaixo). Note que, com o exemplo acima, um montante de 800 corresponde às três regras, por isso é a política que decide que grupo é devolvido.

## Política da Árvore de Decisão

A Política da Árvore de Decisão define como as várias regras de uma árvore de decisão são processadas. Escolha a política em **Select Decision Tree Policy**, no topo do editor.

| Se quiser... | Use |
| --- | --- |
| Garantir que no máximo uma regra pode corresponder e tratar qualquer outro caso como erro | [Exclusivo](decision-trees/unique-policy.md) |
| Usar a primeira regra que corresponde, a partir do topo | [Primeiro](decision-trees/first-policy.md) |
| Atribuir uma prioridade a cada regra e usar a melhor | [Prioridade](decision-trees/priority-policy.md) |
| Somar os valores de todas as regras que correspondem | [Coletar (Soma)](decision-trees/collect-sum-policy.md) |
| Obter o menor ou o maior valor, ou o número de regras que correspondem | [Coletar (Min/máx./Contar)](decision-trees/collect-min-max-count-policy.md) |
| Obter os resultados de todas as regras que correspondem, como lista, pela ordem das regras | [Ordem das Regras](decision-trees/rule-order-policy.md) |
| Aceitar várias regras que correspondem só se todas devolverem o mesmo resultado | [Qualquer](decision-trees/any-policy.md) |
| Encontrar uma cadeia de dois aprovadores através do requisitante | [Primeiro e Adjacente](decision-trees/first-and-adjacent-policy.md) |

Pode escolher entre estas políticas:

* [Exclusivo](decision-trees/unique-policy.md)
* [Primeiro](decision-trees/first-policy.md)
* [Prioridade](decision-trees/priority-policy.md)
* [Coletar (Soma)](decision-trees/collect-sum-policy.md)
* [Coletar (Min/máx./Contar)](decision-trees/collect-min-max-count-policy.md)
* [Ordem das Regras](decision-trees/rule-order-policy.md)
* [Qualquer](decision-trees/any-policy.md)
* [Primeiro e Adjacente](decision-trees/first-and-adjacent-policy.md)
* **First & Next**: devolve o resultado da primeira regra que corresponde e o resultado da regra imediatamente abaixo.

## **Testar a Árvore de Decisão**

**Visão geral:**
O editor de árvores de decisão inclui uma funcionalidade de teste para validar a lógica das regras configuradas. Esta funcionalidade permite aos utilizadores testar a árvore de decisão fornecendo valores de entrada específicos para os campos selecionados.

**Passos para utilizar a funcionalidade de teste:**

1.  **Localizar o botão Test:**

    * No editor de árvores de decisão, encontre o botão **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Botão Test da Árvore de Decisão" width="563"><figcaption></figcaption></figure>
2.  **Abrir o pop-up de teste:**

    * Clique no botão **Test**.
    * Será apresentada uma janela de pop-up, com campos de entrada correspondentes aos critérios utilizados na árvore de decisão.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Pop-up de Teste da Árvore de Decisão" width="421"><figcaption></figcaption></figure>
3. **Fornecer valores de entrada:**
   *   Introduza valores nos campos de entrada para simular um cenário real.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Entrada de Teste da Árvore de Decisão" width="428"><figcaption></figcaption></figure>
4.  **Avaliar os resultados:**

    * Após introduzir os dados, a árvore processa-os com base na política escolhida.
    * O sistema destaca a(s) regra(s) que corresponde(m) aos dados fornecidos.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Resultado de Teste da Árvore de Decisão" width="563"><figcaption></figcaption></figure>
5. **Rever o feedback quando não há correspondência:**
   * Se nenhuma regra for destacada, o sistema apresentará feedback a explicar por que motivo nenhuma regra correspondeu.
   * Utilize este feedback para ajustar os dados de entrada ou rever a configuração da árvore quanto a potenciais problemas.

## Exportar e guardar

* **Save**: Guarda a configuração atual da árvore de decisão.
* **Export**: Permite-lhe exportar a configuração da árvore de decisão, que pode depois ser importada para outro ambiente ou utilizada para fins de cópia de segurança.

## Casos de utilização

* **Fluxos de trabalho de aprovação** — encaminhe faturas para diferentes aprovadores com base em limiares de montante (por exemplo, montantes superiores a 10 000 requerem aprovação do gestor).
* **Regras de validação** — valide automaticamente os valores dos campos e assinale os documentos que não cumprem os critérios configurados.
* **Atribuição sequencial** — atribua documentos a utilizadores por uma ordem específica com base em condições.

# Atribuir ao grupo

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_group_assign_v2-pt-pt.png" alt="Atribuir ao grupo, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_group_assign_v3-pt-pt.png" alt="Atribuir ao grupo, Versão 3" width="634"><figcaption><p>Versão 3</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/pt.mp4" %}

**Vídeo:** Cartão: Atribuir o documento a um grupo · 0:46 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Atribuir o documento a um grupo** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/pt.mp4#t=0.25)

O cartão Atribuir ao grupo entrega o documento a um grupo, por exemplo Accounts payable. A versão três, escolhida com o rótulo de versão, acrescenta uma segunda configuração: se uma tabela de decisão pode escolher o grupo em vez disso.

**Árvore de decisão: primeiro o grupo da tabela** · [0:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/pt.mp4#t=21.683)

Com a árvore de decisão ativada, o cartão usa o grupo que um cartão de tabela de decisão anterior no Workflow retornou. Se a tabela não retornou nenhum grupo, o grupo do cartão recebe o documento. A versão dois sempre atribui o grupo do cartão.

**Exemplo: grupo da tabela, alternativa no cartão** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/pt.mp4#t=35.883)

Por exemplo, uma tabela de decisão retorna o grupo do fornecedor, e o cartão de atribuição o usa. Sem grupo da tabela, Accounts payable recebe a fatura.

</details>

## Propósito:

O cartão de fluxo de trabalho **"Assign to Group"** facilita a atribuição de documentos a um **grupo** específico dentro do sistema. Isto assegura que o documento é processado pela equipa adequada, simplificando o fluxo de trabalho. Melhorado em versões posteriores, introduz a funcionalidade de árvore de decisão para a atribuição dinâmica de grupos.

## Componentes do cartão:

1. **Grupos**
   * **Descrição:** Especifica o **grupo** ao qual o documento será atribuído.
   * **Detalhe:** Selecionado a partir de uma lista pendente de **grupos** disponíveis.

## **Componentes adicionais na Versão 3**

1. **Árvore de Decisão (apenas na Versão 3)**
   * **Descrição:** Permite a utilização de uma árvore de decisão para determinar dinamicamente o **grupo** ao qual o documento deve ser atribuído.
   * **Opções:**
     * **True:** Ativa o processamento da árvore de decisão.
     * **False:** Desativa o processamento da árvore de decisão.

## Funcionalidade:

* **Avaliação da condição:** O cartão só executa a sua ação se tanto a secção **"Quando"** como as **"E Seções"** forem avaliadas como verdadeiras.
* **Atribuição do documento:** Atribui o documento ao **grupo** selecionado. Na **Versão 3**, a **árvore de decisão** determina dinamicamente o grupo de destino, se ativada.

## Configuração:

* **Selecionar o Grupo:** Escolha o **grupo** a partir da lista pendente para atribuir o documento.
* **Use Árvore de Decisão (apenas na Versão 3):** Ative esta opção se a **árvore de decisão** deve ser utilizada para a atribuição dinâmica.

## Conclusão:

O cartão de fluxo de trabalho **"Assign to Group"** automatiza a atribuição de documentos a **grupos** predefinidos, melhorando a coordenação das equipas. A **Versão 3** introduz a capacidade de atribuir grupos de forma dinâmica com base na lógica da árvore de decisão.

<!-- workflow-card-practical-example-20261021 -->

## Exemplo prático

**Quando usar:** Coloque um documento em uma fila de revisão compartilhada.

**Configuração:** Selecione o grupo configurado `Demo Finance`.

**Resultado esperado e contra-exemplo:** O documento é atribuído ao grupo selecionado. Esta é uma atribuição de documento, não uma promessa de que uma tarefa ou e-mail adicional será criado.

Esta é uma configuração ilustrativa e resultado esperado. Utilize campos, usuários e grupos configurados em sua organização de teste; não é uma afirmação de que este exemplo foi executado.

**Guias relacionados** · [P1: distinguir atribuição, tarefa e aprovação sequencial](../../../workflow-learning-path/assignment-task-sequential.md) · [Registos do Fluxo de Trabalho](../../../workflow-logs.md)

# Assigned User Condition

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_user_is_isnot_in_list_v2-pt-pt.png" alt="Cartão de Workflow Assignee: Assigned user Operator one of Users, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

**Propósito**

Este cartão de Workflow gere a execução de operações com base no facto de uma tarefa ou documento estar atribuído a um determinado utilizador ou conjunto de utilizadores. Utiliza lógica condicional para acionar ou impedir ações específicas, sendo ideal para workflows que exijam tratamento específico por utilizador.

**Componentes do cartão**

1. **Operator**
   * **Descrição**: Define a condição lógica a aplicar à atribuição de utilizador.
   * **Opções**:
     * **IS**: Aciona a operação se o utilizador atribuído ao documento ou tarefa corresponder a algum utilizador da lista especificada.
     * **IS NOT**: Aciona a operação se o utilizador atribuído ao documento ou tarefa não corresponder a nenhum utilizador da lista especificada.
2. **User List**
   * **Descrição**: Uma lista ou seleção de utilizadores a comparar com o utilizador atribuído.
   * **Detalhe**: Esta lista pode incluir um ou vários utilizadores, permitindo que o cartão trate eficazmente tanto condições de utilizador único como de utilizadores múltiplos. A seleção pode ser feita através de caixas de verificação, de uma lista pendente de seleção múltipla ou de elementos de interface semelhantes.

**Funcionalidade**

* **Identificação da atribuição de utilizador**: Identifica automaticamente o utilizador ou utilizadores atribuídos a uma determinada tarefa ou documento dentro do sistema ERP.
* **Avaliação da condição**:
  * Com o operador **IS**, o cartão verifica se o utilizador atribuído está entre os indicados na User List.
  * Com o operador **IS NOT**, o cartão garante que o utilizador atribuído não está entre os indicados.
* **Execução da ação**:
  * **Condição verdadeira**: Se a atribuição de utilizador cumprir a condição (IS ou IS NOT), são acionadas as ações relevantes, como notificações, início de tarefas, aprovações ou outros passos do workflow.
  * **Condição falsa**: Se a condição não for cumprida, o workflow não continuará.

**Interações do utilizador**

* **Configuração**: Os utilizadores configuram o cartão selecionando um operador e especificando os utilizadores relevantes a partir da User List. A configuração deve ser simples e intuitiva, de modo a acomodar seleções a partir de bases de utilizadores potencialmente extensas.
* **Monitorização e relatórios**: O sistema ERP deve disponibilizar funcionalidades para monitorizar e gerar relatórios sobre as operações acionadas por este cartão, oferecendo informações sobre a precisão das atribuições e a eficiência do processo.
* **Tratamento de erros e notificações**: Os utilizadores devem ter a opção de receber alertas ou notificações caso existam problemas com as atribuições, como tarefas não atribuídas ou erros na seleção de utilizadores.

#### Conclusão

O cartão de Workflow "Assigned User Condition" é uma ferramenta crucial para gerir workflows de documentos e tarefas que dependem de atribuições de utilizador. Ao permitir condições baseadas no facto de uma tarefa ou documento estar atribuído a utilizadores específicos, garante que os workflows só são acionados por interações de utilizador apropriadas, reforçando tanto a responsabilização como o alinhamento de tarefas dentro das equipas. Documentar este cartão com clareza ajudará os utilizadores a compreender a sua importância e a integrá-lo eficazmente nos seus workflows, assegurando operações fluidas e eficientes adaptadas aos papéis e responsabilidades dos utilizadores.

<!-- workflow-card-practical-example-20261021 -->

## Exemplo prático

**Quando usar:** Continuar apenas quando um documento for atribuído a um revisor aprovado.

**Configuração:** Selecione o operador **IS** e os utilizadores de demonstração configurados `Demo Reviewer A` e `Demo Reviewer B`.

**Resultado esperado e contraexemplo:** Um documento atribuído a `Demo Reviewer B` passa; um atribuído a um utilizador diferente falha.

Esta é uma configuração ilustrativa e um resultado esperado. Utilize campos, utilizadores e grupos configurados na sua organização de teste; não é uma afirmação de que este exemplo foi executado.

**Guias relacionados** · [P1: Distinguir atribuição, tarefas e aprovação sequencial](../../../workflow-learning-path/assignment-task-sequential.md) · [Registos de Workflow](../../../workflow-logs.md)

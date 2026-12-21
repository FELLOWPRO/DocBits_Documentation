# Single Assigned User Condition

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_user_is_isnot_v2-pt-pt.png" alt="Cartão de Workflow Assignee: Assigned user Operator User, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

**Propósito**

Este cartão de Workflow facilita operações com base na atribuição de uma tarefa ou documento a um único utilizador específico. Utilizando uma abordagem de lógica condicional direta, gere workflows que exigem o envolvimento direcionado de um utilizador, assegurando precisão no tratamento de tarefas baseadas em utilizadores.

**Componentes do cartão**

1. **Operator**
   * **Descrição**: Especifica a lógica a aplicar à atribuição de utilizador.
   * **Opções**:
     * **IS**: Aciona a operação se o utilizador atribuído ao documento ou tarefa corresponder ao utilizador especificado.
     * **IS NOT**: Aciona a operação se o utilizador atribuído não corresponder ao utilizador especificado.
2. **User**
   * **Descrição**: Permite selecionar um único utilizador com o qual o utilizador atribuído será comparado.
   * **Detalhe**: Envolve uma simples lista pendente ou campo de preenchimento automático onde se pode selecionar um utilizador de cada vez.

**Funcionalidade**

* **Identificação da atribuição de utilizador**: Identifica o utilizador atualmente atribuído a uma determinada tarefa ou documento.
* **Avaliação da condição**:
  * Para o operador **IS**, o cartão verifica se o utilizador atribuído é o mesmo que o utilizador selecionado.
  * Para o operador **IS NOT**, verifica que o utilizador atribuído é diferente do utilizador selecionado.
* **Execução da ação**:
  * **Condição verdadeira**: Se a atribuição cumprir a condição definida (IS ou IS NOT), aciona ações predefinidas, que podem incluir avançar com aprovações, iniciar novas tarefas, enviar notificações ou outros workflows relacionados.
  * **Condição falsa**: Se a condição não for cumprida, o workflow não continuará.

**Interações do utilizador**

* **Configuração**: Os utilizadores configuram o cartão escolhendo um operador e selecionando um utilizador no campo de utilizador. Esta configuração deve ser direta, assegurando uma seleção e configuração de utilizador simples.
* **Monitorização e relatórios**: Oferece ferramentas para monitorizar o desempenho do cartão, como acompanhar quais as tarefas acionadas por atribuições de utilizador específicas e os resultados desses acionamentos.
* **Tratamento de erros e notificações**: Disponibiliza mecanismos para alertar os utilizadores caso as tarefas sejam atribuídas incorretamente ou ocorram erros operacionais devido a problemas de atribuição.

#### Conclusão

O cartão de Workflow "Single Assigned User Condition" é essencial para uma gestão precisa de documentos e tarefas específica por utilizador dentro de um sistema ERP. Simplifica os workflows ao focar-se em atribuições individuais de utilizador, assegurando assim que as ações só são executadas quando apropriado, com base no papel e nas responsabilidades do utilizador. Documentar este cartão com clareza ajudará os utilizadores a compreender a sua aplicação, permitindo-lhes implementá-lo e geri-lo eficazmente nas suas operações diárias. Esta documentação garante que todos os potenciais utilizadores possam compreender facilmente o propósito do cartão e integrá-lo de forma transparente nos seus workflows.

<!-- workflow-card-practical-example-20261021 -->

## Exemplo prático

**Quando usar:** Tratar a fila de um revisor específico.

**Configuração:** Selecione o operador **IS** e `Demo Reviewer A`.

**Resultado esperado e contraexemplo:** Um documento atribuído a esse utilizador passa; outro utilizador atribuído falha.

Esta é uma configuração ilustrativa e um resultado esperado. Utilize campos, utilizadores e grupos configurados na sua organização de teste; não é uma afirmação de que este exemplo foi executado.

**Guias relacionados** · [P1: Distinguir atribuição, tarefas e aprovação sequencial](../../../workflow-learning-path/assignment-task-sequential.md) · [Registos de Workflow](../../../workflow-logs.md)

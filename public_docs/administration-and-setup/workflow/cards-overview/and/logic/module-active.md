# Módulo ativo

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_module_is_isnot_active_v2-pt-pt.png" alt="Módulo ativo, Versão 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

## **Propósito:**

Este cartão DocBits verifica se um módulo específico do sistema está ativo ou inativo. Permite que os fluxos de trabalho prossigam com base no estado de ativação de um módulo, assegurando que as ações só são realizadas se o módulo necessário estiver disponível.

## **Funcionalidade:**

* **Validação do estado do módulo:** Este cartão verifica o estado de ativação de um módulo especificado e avalia-o face a uma condição definida pelo utilizador.
* **Seleção do módulo:** Os utilizadores especificam o nome do módulo a verificar, assegurando uma validação precisa.
* **Operadores:** As seguintes condições podem ser aplicadas:
  * **Is:** O fluxo de trabalho continua se o módulo selecionado estiver ativo.
  * **Não é:** O fluxo de trabalho continua se o módulo selecionado estiver inativo.

## **Utilização:**

Este cartão é particularmente útil para administradores ou gestores de sistema que precisam de criar fluxos de trabalho dependentes da disponibilidade ou funcionalidade de módulos específicos. Ajuda a assegurar que os fluxos de trabalho só são executados quando todos os módulos necessários estão devidamente configurados.

## **Exemplo de cenário**

* Um utilizador configura o cartão para verificar se o módulo **"Processamento de Documentos"** **está ativo.** Se o módulo estiver ativo, o fluxo de trabalho prossegue, acionando tarefas automatizadas de processamento de documentos. Se o módulo estiver inativo, o fluxo de trabalho é interrompido, evitando ações desnecessárias.

Ao utilizar o cartão "Module Active Check", as organizações podem melhorar a fiabilidade do fluxo de trabalho, evitar erros devido a módulos inativos e assegurar que os processos estão alinhados com a configuração do sistema.

**Guias relacionados** · [Quando é executado o meu workflow?](../../../workflow-learning-path/workflow-execution-model.md) · [Escolher Field is, Docfield is ou Compare two Fields](../../../workflow-learning-path/field-conditions.md)

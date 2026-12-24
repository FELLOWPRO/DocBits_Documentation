# Atribuição e status — Exemplos práticos

Para manter uma visão geral, você pode atribuir títulos diferentes aos workflows, de modo a saber imediatamente sobre qual tarefa cada workflow trata.

Criar um novo fluxo de trabalho: clique em + ADD WORKFLOW

<figure><img src="../../../.gitbook/assets/workflow-create-action-current-pt.png" alt="Pormenor do botão Novo fluxo de trabalho na lista de fluxos." width="394"><figcaption><p>Pormenor do botão Novo fluxo de trabalho na lista de fluxos.</p></figcaption></figure>

Você pode usar esses workflows (Test 1,2,3) para atribuir automaticamente diversos documentos ao colaborador certo na empresa.

![Lista de fluxos de trabalho com três fluxos de exemplo](../../../.gitbook/assets/workflow_example_list.png)

Se uma fatura ou outro documento exceder um determinado valor total que exija revisão e aprovação prévias, esses documentos podem ser atribuídos imediatamente à pessoa correta.

<figure><img src="../../../.gitbook/assets/workflow_example_amount_check.png" alt="Fluxo de trabalho de exemplo: as faturas com um valor total superior a 1000 são atribuídas a um utilizador de teste"><figcaption></figcaption></figure>

**Teste 1: Cartão lógico**

When: **Assignee is:** Responsável pela receção

And: **Document type is:** Invoice

Then: **Assign document to:** Responsável pela verificação da fatura

![Linha de documento de uma fatura de exemplo com o estado «Ready for validation», atribuída a um utilizador de teste](../../../.gitbook/assets/workflow_example_invoice_assigned.png)

**Teste 2: Cartão lógico**

When: **Assignee is:** Responsável pela receção

And: **Document type is:** Delivery Note

Then: **Assign document to:** Responsável pela verificação da entrega

![Linha de documento de uma guia de remessa de exemplo com o estado «Ready for validation», atribuída a um utilizador de teste](../../../.gitbook/assets/workflow_example_delivery_note_assigned.png)

**Teste 3: Cartão lógico**

**When:** **Assignee is:** Responsável pela receção

**And:** **Document type is:** Order Confirmation

**Then:** **Assign document to:** Responsável pela verificação da encomenda

![Linha de documento de uma confirmação de encomenda de exemplo com o estado «Ready for validation», atribuída a um utilizador de teste](../../../.gitbook/assets/workflow_example_order_confirmation_assigned.png)

Também é possível, caso o documento não esteja atribuído a uma única pessoa, atribuí-lo a um colaborador específico desde o início.

<figure><img src="../../../.gitbook/assets/workflow_assign_to_employee_start.png" alt="Workflow Assign to Employee Start" width="375"><figcaption></figcaption></figure>

Para uma visão geral mais fácil do que deve acontecer com um documento, você pode definir o status dos documentos recebidos neste workflow. Este workflow torna possível ver imediatamente se há, por exemplo, uma aprovação pendente.

**Teste 4: Cartão lógico**

**When:** **Document type is:** Delivery Note

**And:** **Assignee is:** Responsável pela receção

**Then:** **Change Status to:** Pending Approval

<figure><img src="../../../.gitbook/assets/s150-workflow_test4_delivery_note_status-pt.png" alt="Rascunho de fluxo para alterar o estado, sem guardar."><figcaption><p>Rascunho de fluxo para alterar o estado, sem guardar.</p></figcaption></figure>

![Linha de documento de uma guia de remessa de exemplo com o estado «Pending Approval», atribuída a um utilizador de teste](../../../.gitbook/assets/workflow_example_delivery_note_pending_approval.png)

**Teste 5: Cartão lógico**

When: **Document type is:** Invoice

And: **Assignee is:** Responsável pela verificação da fatura

Then: **Change Status to:** Pending Second Approval

<figure><img src="../../../.gitbook/assets/workflow_test5_invoice_approval_status.png" alt="Workflow Test 5 Invoice Approval Status"><figcaption></figcaption></figure>

![Linha de documento de uma fatura de exemplo com o estado «Pending second approval», atribuída a um utilizador de teste](../../../.gitbook/assets/workflow_example_invoice_pending_second_approval.png)

Se uma fatura ou outro documento exceder um determinado valor total que exija revisão e aprovação prévias, esses documentos podem ser atribuídos imediatamente à pessoa certa.

![](<../../../.gitbook/assets/11 (1).png>)

**Teste 6: Cartão lógico**

When: **Assignee is:** Responsável pela receção

And: Docfield **total\_amount** is **Greater than 500**

Then: **Assign document to:** Responsável pela aprovação

<figure><img src="../../../.gitbook/assets/workflow_test6_total_amount_assign.png" alt="Workflow Test 6 Total Amount Assign"><figcaption></figcaption></figure>

![Lista de documentos: uma fatura de exemplo com o estado «Ready for validation», atribuída a um utilizador de teste, acima de uma segunda fatura com o estado «Pending Approval»](../../../.gitbook/assets/workflow_example_invoice_list_approval_owner.png)

Também é possível inserir o status no workflow, para que a pessoa atribuída possa ver imediatamente em qual status este documento se encontra e o que deve acontecer em seguida com ele.

**Teste 7: Cartão lógico**

**When:** **Assignee is:** Responsável pela receção

**And:** Docfield **total\_amount** is **Greater than 500**

**Then:** **Assign document to:** Responsável pela aprovação

**Change Status to:** Pending Approval

<figure><img src="../../../.gitbook/assets/s150-workflow_test7_status_update-pt.png" alt="Ação de alteração de estado num rascunho de fluxo."><figcaption><p>Ação de alteração de estado num rascunho de fluxo.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/workflow_example_invoice_pending_approval.png" alt="Linha de documento de uma fatura de exemplo com o estado «Pending Approval», atribuída a um utilizador de teste"><figcaption></figcaption></figure>

Por exemplo, se faltarem informações específicas ou importantes em um documento, mas que sejam essenciais e devam ser incluídas para o processamento posterior, você pode configurar o workflow para que esses documentos sejam encaminhados imediatamente ao comprador e a um substituto (suplente).

<figure><img src="../../../.gitbook/assets/workflow_test8_missing_info.png" alt="Workflow Test 8 Missing Info"><figcaption></figcaption></figure>

**Teste 9:**

O Workflow com esses logic cards foi projetado para verificar automaticamente se a quantidade, o preço unitário ou o desconto detalhados em uma confirmação de pedido correspondem aos valores correspondentes no pedido de compra. Essa verificação garante consistência e precisão entre o que foi pedido e o que o fornecedor confirma entregar.

Você pode atribuir a esses documentos um status específico ou atribuí-los a um colaborador específico.

<div align="center"><figure><img src="../../../.gitbook/assets/s150-workflow_test9_match_check_overview-pt.png" alt="Rascunho de fluxo com condição de comparação com uma ordem de compra."><figcaption><p>Rascunho de fluxo com condição de comparação com uma ordem de compra.</p></figcaption></figure></div>

<figure><img src="../../../.gitbook/assets/s150-workflow_test9_match_check_detail-pt.png" alt="Seleção de condições de comparação com uma ordem de compra. Mesa significa tabela de dados e Cessionário indica a atribuição a um responsável."><figcaption><p>Seleção de condições de comparação com uma ordem de compra. Mesa significa tabela de dados e Cessionário indica a atribuição a um responsável.</p></figcaption></figure>

**Cartão lógico: correspondência da quantidade, do preço unitário ou do desconto**

Este logic card foi projetado para verificar automaticamente se a quantidade, o preço unitário ou o desconto detalhados em uma confirmação de pedido correspondem aos valores correspondentes no pedido de compra. Essa verificação garante consistência e precisão entre o que foi pedido e o que o fornecedor confirma entregar.

**Trigger Condition**

A lógica é ativada quando qualquer uma das seguintes condições é atendida em uma confirmação de pedido em relação ao pedido de compra original:

* **Quantidade**: A quantidade de itens pedidos corresponde à quantidade confirmada pelo fornecedor.
* **Preço unitário**: O preço por item acordado corresponde à confirmação do fornecedor.
* **Desconto**: Quaisquer descontos aplicados são consistentes entre o pedido de compra e a confirmação de pedido.
* **Define Comparison Parameters**: Configure os campos específicos (quantidade, preço unitário, desconto) que o logic card verificará para uma correspondência.
* **Automate Verification**: Configure o sistema para comparar automaticamente esses detalhes ao receber uma confirmação de pedido.
* **Customize Alerts**: Decida sobre o fluxo de trabalho para lidar com discrepâncias, incluindo a personalização de alertas para revisão manual.

Este logic card é vital para garantir que os detalhes de uma confirmação de pedido estejam alinhados com o pedido de compra original, protegendo a integridade do ciclo de compras.

**Teste 10:**

Se você tiver um cálculo diferente para sobretaxas, ou tiver sobretaxas apenas em alguns itens, você pode usar os generic table calculation cards; alguns deles também permitem filtrar por expressões regulares.

<figure><img src="../../../.gitbook/assets/19 (1).png" alt=""><figcaption></figcaption></figure>

Acima está um exemplo de cálculo para MTZ com um filtro para números de item que começam com 01, 06, 9, 001 ou 000.

Com uma configuração manual, é recomendável dividir os cálculos que dependem de novas colunas em um workflow separado. Para continuar com o cálculo, você pode usar o card Run Workflow.

**Executar o fluxo**

<figure><img src="../../../.gitbook/assets/20 (1).png" alt=""><figcaption></figcaption></figure>

Com este card você pode especificar o nome de um workflow que deve ser executado após o workflow atual, caso suas condições sejam atendidas, e após os then cards anteriores do workflow atual. Embora ele priorize workflows executáveis e ativos, também permite executar workflows desativados se o documento atender às condições do workflow.

### **Adicionar encargos calculados a uma coluna existente** <a href="#pekg4i18rshn" id="pekg4i18rshn"></a>



Se você quiser adicionar todas as sobretaxas como um desconto negativo na coluna de desconto, você pode usar o calculation card. Pode haver entradas nesta coluna; você pode defini-la como uma das variáveis no card, ter o MTZ subtraído dela e adicionar o resultado de volta a esta coluna. Caso existam campos vazios (sobretaxas apenas para alguns itens), ele assumirá 0 para o seu cálculo.

**Notificar o utilizador para autorizar a confirmação da encomenda no DocBits**

Após calcular as sobretaxas, você pode querer notificar um usuário específico para autorizar a confirmação de pedido. Para isso, você pode usar o notification card.

<figure><img src="../../../.gitbook/assets/workflow-notification-card-20261207-pt.png" alt="Cartão Tarefa na seção Então… de um rascunho de Workflow não guardado"><figcaption></figcaption></figure>

Dependendo das configurações, o usuário recebe uma nova tarefa atribuída no DocBits e, opcionalmente, um e-mail para notificá-lo sobre sua nova tarefa.

As imagens atualizadas mostram rascunhos de condições e ações sem guardar. Adapte os perfis e as condições à sua organização.

**Guias relacionados** · [Quando é executado o meu workflow?](../workflow-learning-path/workflow-execution-model.md) · [Diagnosticar problemas de workflow sistematicamente](../workflow-learning-path/workflow-troubleshooting.md)

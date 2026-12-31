---
description: >-
  Use o cartão Change Status to para que uma alteração de status não volte a
  iniciar o mesmo Workflow.
---

# Alterar o status sem reiniciar o seu Workflow

Quando um documento recebe um novo status, o DocBits inicia os Workflows previstos para esse status. Entre eles pode estar o Workflow que acabou de alterar o status. Se as condições dele continuarem a corresponder, volta a ser executado e cria uma segunda tarefa ou exportação.

Esta página mostra como configurar o seu Workflow para que cada documento passe por ele apenas uma vez.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4" %}

**Vídeo:** Cartão Change status e prevenção de loops · 0:44 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=0.25)

O cartão Change status define o documento com um novo status, por exemplo Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=10.116)

Trigger workflows decide o que acontece a seguir. Quando está ativado e o novo status é um que inicia Workflows, como Ready for validation, os Workflows são executados novamente para este documento.

**Desativado: sem loop** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=23.05)

Se um Workflow define um status que inicia novamente o mesmo Workflow, pode entrar em loop. Desative trigger workflows quando a alteração de status não deve iniciar nenhum Workflow.

**Exemplo: rejeitar, sem novo início** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=35.416)

Por exemplo: uma verificação falha, este cartão define o status como Rejected com trigger workflows desativado, então nada volta a iniciar.

</details>

## A definição que importa

O cartão [Change Status to](../cards-overview/then/status/change-status-to.md) define o novo status. A sua definição **Trigger Workflows** decide se esta alteração de status pode iniciar Workflows:

* **false:** nenhum Workflow é iniciado. Use este valor, a menos que outro Workflow deva continuar com o documento.
* **true:** o DocBits inicia os Workflows cujas condições correspondem ao documento no seu novo status. Entre eles pode estar o Workflow que fez a alteração.

A página do cartão descreve todos os status e as versões do cartão.

## Que Workflows são iniciados após uma alteração de status

Com **Trigger Workflows** definido como **true**, o DocBits analisa todos os Workflows ativados e verifica as condições de cada um sobre o tipo e o status do documento, por exemplo um cartão **Document status**. Um Workflow é iniciado se o documento, com o seu novo status, corresponder.

Um Workflow que não verifica o status corresponde a **qualquer** status. Por isso, quando é ele próprio que altera o status, o novo status volta a iniciá-lo.

Alterar um documento para o status que já tem não faz nada: o status mantém-se e nenhum Workflow é iniciado.

## Exemplo: uma execução vs. duas execuções

A regra: depois de o seu Workflow ter feito o seu trabalho, as suas próprias condições já não devem corresponder.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-pt.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>O mesmo Workflow com e sem condição de status</p></figcaption></figure>

À direita, o Workflow é executado uma segunda vez e cria uma tarefa duplicada. Só para aí porque a segunda alteração de status define um status que o documento já tem.

**Dois Workflows podem iniciar-se um ao outro.** Se um Workflow define **Pending Approval** e outro volta a colocar o documento em **Ready for validation**, ambos com **true**, continuam a iniciar-se um ao outro. Dê a cada Workflow uma condição sobre o status de onde parte e use **true** apenas onde é necessário.

## Configure passo a passo

1. **Use a versão 3 de Change Status to.** As versões anteriores não têm a definição **Trigger Workflows** (consulte [Card versions](../cards-overview/then/status/change-status-to.md#versões-do-cartão)).
2. **Verifique o status de partida.** Adicione o cartão **And** **Document status** (em **And → Status**) e defina-o como **Is** **Ready for validation**. Consulte [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Se o status, por si só, não indicar se o passo está concluído, verifique também um campo que o seu Workflow preenche quando termina.
3. **Adicione a ação**, por exemplo criar uma tarefa ou exportar o documento.
4. **Adicione Change Status to** e escolha o status seguinte, por exemplo **Pending Approval**.
5. **Escolha Trigger Workflows.** Comece com **false**. Escolha **true** apenas se outro Workflow deve continuar com o novo status.
6. **Experimente com um documento real.** Verifique que foi criada exatamente uma tarefa ou exportação e que o documento tem o novo status.

{% hint style="info" %}
Os testes no designer de Workflows apenas simulam a alteração de status. O status não é guardado e nenhum outro Workflow é iniciado. Para ver o comportamento real, use um documento real.
{% endhint %}

## Proteção integrada

O DocBits limita os danos quando os Workflows se iniciam uns aos outros repetidamente:

* **Uma execução de Workflow de cada vez por documento.** As execuções para o mesmo documento esperam umas pelas outras, e cada execução vê o documento tal como a anterior o deixou.
* **Limite de execuções.** Por predefinição, o mesmo Workflow é executado no máximo 50 vezes num documento. A partir daí, o DocBits deixa de o iniciar para esse documento.

Estes limites acabam por travar a repetição, mas até lá podem já existir muitas tarefas ou exportações. O que a evita é uma condição sobre o status. Se um duplicado for um problema real, verifique-o também antes de agir, por exemplo se já existe uma tarefa aberta para o documento.

## Relacionado

* [Change Status to](../cards-overview/then/status/change-status-to.md): o cartão, os seus status e as suas versões
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md): verificar o status do documento numa condição
* [Quando é executado o meu workflow?](workflow-execution-model.md)
* [Visão geral do percurso de aprendizagem](./)

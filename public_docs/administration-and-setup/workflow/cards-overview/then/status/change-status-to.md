# Alterar status para

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Versão 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Versão 3</p></figcaption></figure>

## Finalidade

O cartão **Change Status to** coloca o documento num novo status, por exemplo para o enviar para aprovação ou para o marcar como rejeitado. Encontra-o no workflow designer em **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4" %}

**Vídeo:** Cartão de alteração de status e prevenção de ciclos · 0:44 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=0.25)

O cartão Change status coloca o documento num novo status, por exemplo Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=10.116)

Trigger workflows decide o que acontece a seguir. Quando está ativado e o novo status é um que inicia Workflows, como Ready for validation, os Workflows voltam a ser executados para este documento.

**Desativado: sem ciclo** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=23.05)

Se um Workflow definir um status que volta a iniciar o mesmo Workflow, pode ser executado em ciclo. Desative Trigger workflows quando a alteração de status não deve iniciar nenhum Workflow.

**Exemplo: rejeitar, sem novo início** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/pt.mp4#t=35.416)

Por exemplo: uma verificação falha, este cartão define o status como Rejected com Trigger workflows desativado, para que nada volte a iniciar.

</details>

## Definições

### Status

O status que o documento recebe. Pode escolher:

| Status | Significado |
| --- | --- |
| **Error** | O documento é marcado como tendo um erro. |
| **Rejected** | O documento é rejeitado. |
| **Ready for validation** | O documento aguarda que um utilizador o verifique na validação. |
| **Pending Approval** | O documento aguarda aprovação. |
| **Pending second approval** | O documento aguarda a segunda aprovação. |
| **Archived** | O documento é movido para o arquivo. Quando é restaurado, recupera o status anterior. |
| **Finished** | O processamento do documento está concluído. |
| **Exported** | O documento foi exportado, mas continua aberto, por exemplo para que ainda possa ser enviado de volta para aprovação. |

Definir um status não executa o passo que lhe está associado. Por exemplo, **Pending second approval** não significa que alguém deu a primeira aprovação.

### Trigger Workflows (apenas versão 3)

Decide se a alteração de status pode iniciar Workflows.

* **false:** nenhum Workflow é iniciado por esta alteração de status. Use este valor, a menos que outro Workflow deva continuar com o documento no novo status.
* **true:** o DocBits inicia os Workflows cujas condições correspondem ao documento no novo status. São iniciados depois de o Workflow atual ter terminado. O cartão não espera por eles nem mostra se foram bem-sucedidos; consulte o Workflow log.

Escolha sempre um valor. Com **true**, certifique-se de que o Workflow que contém este cartão não corresponde ele próprio ao novo status; caso contrário, é executado uma segunda vez. Consulte [Alterar o status sem reiniciar o seu Workflow](../../../workflow-learning-path/status-and-reentry.md).

## Versões do cartão

| Versão | Definições | Inicia Workflows após a alteração |
| --- | --- | --- |
| **1** | Status | Sim, sempre |
| **2** | Status | Sim, sempre |
| **3** | Status, Trigger Workflows | Apenas com **Trigger Workflows** = **true** |

As versões 1 e 2 funcionam da mesma forma. A versão 3 acrescenta **Trigger Workflows**, para que possa decidir se o novo status inicia outros Workflows. Use a versão 3 nos novos Workflows. Se mudar um cartão existente da versão 3 para uma versão anterior, **Trigger Workflows** deixa de se aplicar e qualquer alteração de status pode voltar a iniciar Workflows.

## Bom saber

* **Mesmo status, sem efeito.** Se o documento já tiver o status escolhido, nada muda e nenhum Workflow é iniciado.
* **Archived nunca inicia Workflows**, em nenhuma versão.
* **Os Webhooks não são afetados.** Os Webhooks de alterações de status são enviados independentemente do que escolher em **Trigger Workflows**.
* **Uma alteração pode ser recusada.** Se a sua organização bloquear documentos Finished, um documento **Finished** só pode passar para **Archived** ou **Error**. Qualquer outra alteração é recusada, o status mantém-se e o Workflow log mostra um erro.
* **Os testes apenas simulam.** Num teste de cartão ou num Advanced Test no workflow designer, os cartões seguintes veem o novo status, mas o status não é guardado e nenhum Workflow é iniciado.

## Exemplo

**Objetivo:** depois das verificações, enviar uma fatura para aprovação.

1. Condições: **Document type** é _Invoice_ e **Document status** **Is** **Ready for validation**.
2. **Change Status to** (versão 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Resultado:** a fatura passa para **Pending Approval** e aguarda aprovação. Nenhum outro Workflow é iniciado pela alteração, e este Workflow não volta a ser executado porque o documento já não está em **Ready for validation**.

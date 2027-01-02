# Gerenciamento de Tarefas

O **Gerenciamento de Tarefas** lista as tarefas de fundo agendadas que o DocBits executa automaticamente, por exemplo importações recorrentes, limpezas e sincronizações. Para cada tarefa, vê quando foi executada pela última vez, com que frequência é executada e quando será executada novamente. Também pode iniciar uma tarefa imediatamente. Use a página quando precisar de verificar se uma tarefa recorrente está a ser executada dentro do prazo, ou de a executar novamente fora do seu agendamento normal.

A página está disponível para administradores em `/settings/log-settings`. Não consta do menu Configurações, por isso abra-a através desse endereço ou de uma ligação fornecida pelo suporte do DocBits.

<figure><img src="../../../.gitbook/assets/admin-task-list-0102-pt.png" alt="Campo de pesquisa e cinco colunas da lista de tarefas com setas de ordenação"><figcaption><p>Compare a hora da última execução com a da próxima. O intervalo indica a frequência de execução da tarefa.</p></figcaption></figure>

## A lista de tarefas

| Coluna | Significado |
| --- | --- |
| **Tarefa** | O nome da tarefa de fundo. |
| **Última hora de execução** | Data e hora da execução mais recente, mostradas no formato de data configurado. |
| **Intervalo** | Com que frequência a tarefa é executada, por exemplo todos os dias a uma hora fixa. |
| **Próxima hora de execução** | Quando a tarefa está agendada para ser executada novamente. |
| **Executar** | O botão de atualização executa a tarefa novamente de imediato. |

* **Pesquisa**: escreva no campo **Procurar** para encontrar uma tarefa pelo nome.
* **Ordenação**: use as pequenas setas junto ao cabeçalho de uma coluna para ordenar a lista.
* **Reorganização**: arraste o cabeçalho de uma coluna para a mover.
* **Paginação**: escolha **Tarefas por página** (10, 15, 20 ou 25) no fundo e use os controlos de página para percorrer a lista.

## Iniciar uma tarefa manualmente

Selecione o botão de atualização na coluna **Executar**. O DocBits confirma com a mensagem de que a tarefa foi reacionada, ou com uma mensagem de erro se não puder ser iniciada. O agendamento regular não é alterado.

{% hint style="warning" %}
Uma tarefa iniciada manualmente é executada para toda a sua organização, para além do seu agendamento normal. Inicie uma tarefa apenas se souber o que ela faz e não inicie a mesma tarefa repetidamente enquanto ainda estiver em execução. Se não tiver a certeza de que tarefa executar, pergunte primeiro ao suporte do DocBits.
{% endhint %}

**Guias relacionados** · [Registo de atividade](README.md)

---
description: 'P1: seguir a tabela de decisão até à atribuição'
---

# P1: seguir a tabela de decisão até à atribuição

Uma tabela de decisão decide **quem trata de um documento** num workflow. Compara os campos do documento com as suas regras e devolve utilizadores, grupos ou ambos. Os cartões de workflow utilizam depois esses retornos para atribuir o documento ou criar tarefas.

Funciona em **dois passos**:

1. Um cartão **AND** executa a tabela de decisão e guarda os seus retornos.
2. Os cartões **THEN** leem os retornos guardados e atribuem o documento ou criam tarefas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4" %}

**Vídeo:** Tabelas de decisão nos cartões de atribuição · 1:59 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Tabelas de decisão em dois passos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=0.25)

As tabelas de decisão decidem quem trata de um documento. Num workflow funcionam em dois passos. Um cartão And executa a tabela de decisão e guarda o que devolve. Os cartões Then utilizam esses retornos para atribuir o documento ou criar tarefas.

**Success, failed condition ou error** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=16.15)

O cartão And tem sucesso quando a tabela devolve pelo menos uma correspondência para o documento. Sem correspondência, termina como failed condition e segue o caminho laranja de failed condition. Sem tabela selecionada, ou quando a tabela não consegue executar, termina como error.

**Executar a tabela e guardar os retornos** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=31.25)

Adicione o cartão And Decision table has returns e escolha a tabela de decisão. Depois, defina-o para armazenar os dados devolvidos. Sem isso, os cartões seguintes não têm nada com que trabalhar.

**O primeiro utilizador recebe o documento, todos recebem uma tarefa** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=46.283)

No caminho de sucesso, o cartão Then Assign the document based on the first user return entrega o documento ao primeiro utilizador que a tabela devolve. Todos os utilizadores devolvidos, incluindo o primeiro, recebem uma tarefa ou uma notificação. Dê à tarefa um título, uma descrição e uma prioridade, e escolha se também deve enviar um email. Os grupos nos retornos são ignorados.

**Sem campos: tudo a partir da tabela** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=76.483)

Em alternativa, o cartão Assign the document sequentially to User or Group based on decision table não tem campos de todo. Recebe utilizadores e grupos da tabela, cada um com a prioridade que a tabela devolve, ou uma predefinição. No fim da execução, a entrada com o menor número de prioridade recebe o documento, a menos que outro cartão já o tenha atribuído diretamente.

**Que cartão para que tarefa** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=98.916)

Em resumo: para entregar o documento a uma pessoa e informar todas as outras, utilize o cartão do primeiro utilizador. Para deixar que a tabela decida tudo, incluindo as prioridades, utilize o cartão sequencial sem campos. Para criar apenas tarefas, utilize o cartão de tarefas para retornos da tabela de decisão.

</details>

---

## Exemplo utilizado nesta página

Os documentos Invoice são encaminhados por cost center e montante:

| Regra | Cost center | Total amount | Retornos           |
| ---- | ----------- | ------------ | ----------------- |
| 1    | 4711        | até 1,000.00 | Reviewer A (user) |
| 2    | 4711        | acima de 1,000.00 | Reviewer B (user) |

Certifique-se de que as regras **não se sobrepõem**, para que cada documento corresponda exatamente a uma regra. Utilize utilizadores que existam na sua organização.

---

## Passo 1: executar a tabela de decisão (cartão AND)

Adicione o cartão AND **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| Definição      | O que escolher                                           |
| -------------- | -------------------------------------------------------- |
| Decision table | A tabela que pretende executar, p. ex. *Approval by cost center* |
| Returned data  | **Store**                                                |

> ⚠️ **Importante:** se escolher *Do not store*, os cartões THEN seguintes não têm nada com que trabalhar e não atribuem a ninguém.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Construtor de workflow: uma condição When no tipo de documento Invoice leva ao cartão de lógica Decision table, com os dados devolvidos definidos como Store." width="800"><figcaption><p>O cartão AND executa a tabela e guarda os seus retornos</p></figcaption></figure>

### Os três caminhos de resultado

| Caminho                          | Quando acontece                                      | O que ligar                           |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Success**                   | A tabela devolve pelo menos uma correspondência para o documento | O seu cartão de atribuição ou de tarefa (Passo 2)     |
| **Failed condition** (laranja) | Nenhuma regra corresponde ao documento                         | Um fallback, p. ex. atribuir a um grupo predefinido |
| **Error** (vermelho)               | Nenhuma tabela de decisão está selecionada, ou a tabela não consegue executar | Um fallback e uma notificação para um administrador  |

> ℹ️ Ligue sempre os caminhos **Failed condition** e **Error**. Caso contrário, o documento fica sem atribuição e ninguém é notificado.

---

## Passo 2: escolher o que acontece com os retornos (cartão THEN)

Ligue um destes cartões ao caminho **Success**:

| O seu objetivo                                                   | Cartão                                                                                                | O que faz                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Uma pessoa é responsável pelo documento, todas as outras são informadas** | *Assign the document based on the first user return of the decision table and create a task for all* | Atribui o documento ao **primeiro** utilizador devolvido. **Todos** os utilizadores devolvidos recebem uma tarefa ou notificação, incluindo o primeiro. Os grupos nos retornos são ignorados.                                                                                        |
| **A tabela decide tudo, incluindo a prioridade**        | *Assign the document sequentially to User / Group based on decision table*                          | Não tem campos. Recebe utilizadores e grupos da tabela, cada um com a prioridade que a tabela devolve ou uma predefinição. No fim da execução, a entrada com o **menor número de prioridade** recebe o documento, a menos que outro cartão já o tenha atribuído diretamente. |
| **Criar apenas tarefas, sem atribuição**                        | *Assign task with title … to user/group return of decision table*                                   | Cria uma tarefa ou notificação para cada utilizador ou grupo devolvido. O documento em si não é atribuído.                                                                                                                                                        |
| **Atribuir a um utilizador ou grupo**                             | *Assign document to user/group based on decision table*                                             | Atribui o documento ao utilizador ou grupo devolvido. Se várias regras corresponderem, a **última** correspondência prevalece.                                                                                                                                                        |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Construtor de workflow com o cartão Decision table ligado no seu caminho Success ao cartão Assignee Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>O cartão do primeiro utilizador no caminho Success</p></figcaption></figure>

### Definições de tarefa

| Definição             | Significado                                          |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Uma tarefa exige ação; uma notificação apenas informa |
| Title / Description | Apresentados ao utilizador na sua lista de tarefas             |
| Priority            | Low / Medium / High                              |
| Notify via email    | Notificar também o utilizador por email                    |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Construtor de workflow: o cartão do primeiro utilizador preenchido com o título Check invoice, a descrição Check the invoice and approve it, a prioridade High e a notificação por email ativada, mais um segundo cartão Assignee Assign the document sequentially to User / Group based on decision table sem campos." width="800"><figcaption><p>O cartão do primeiro utilizador preenchido, mais o cartão sequencial sem campos</p></figcaption></figure>

### Outros cartões de tabela de decisão

| Cartão                                                                                                  | Utilização                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Como o cartão sequencial acima, mas define a prioridade no próprio cartão |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Atribuição sequencial mais uma tarefa num único cartão                                |
| *Assign the first returned user of the decision table to the supplier*                                 | Workflows de fornecedores: define o utilizador responsável do fornecedor                      |

---

## Quando várias regras correspondem

Que pessoa recebe o documento depende do cartão:

| Cartão                           | Quem recebe o documento                        |
| ------------------------------ | -------------------------------------------- |
| First user return + tasks      | O **primeiro** utilizador devolvido                  |
| Assign based on decision table | O **último** utilizador ou grupo devolvido          |
| Sequential (user and/or group) | A entrada com o **menor número de prioridade** |

> ⚠️ Várias correspondências **não** significam que todos esses utilizadores tenham de aprovar. Não confie na ordem das linhas da tabela. Se a ordem for importante, defina prioridades na tabela e utilize o cartão sequencial.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Três cartões then comparados: atribuir ao primeiro utilizador e criar tarefas, atribuir sequencialmente sem campos e criar tarefas a partir dos retornos, cada um com uma descrição de uma linha." width="800"><figcaption><p>Que cartão then para que tarefa</p></figcaption></figure>

---

## Testar a sua configuração

Teste apenas com utilizadores de teste e documentos de teste. O cartão AND executa realmente a tabela de decisão, mesmo em modo de teste.

| #   | Teste                                   | Resultado esperado                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Cost center 4711, montante 1,000.00       | Reviewer A                                          |
| 2   | Cost center 4711, montante 1,000.01       | Reviewer B                                          |
| 3   | Cost center 9999 (nenhuma regra corresponde)      | Caminho laranja → fallback                              |
| 4   | Ambas as regras correspondem (montantes sobrepostos)  | Depende do cartão (ver "Quando várias regras correspondem") |
| 5   | Returned data definido como *Do not store*     | Nada é atribuído                                 |
| 6   | O utilizador devolvido foi eliminado           | Error → fallback                                    |

Verifique o resultado no próprio documento (responsável e tarefas) e no registo do workflow.

[Continuar a aprender](./) · [Kit de formação](workflow-training-kit.md)

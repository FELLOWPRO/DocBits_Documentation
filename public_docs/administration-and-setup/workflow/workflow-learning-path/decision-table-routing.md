---
description: 'P1: seguir a tabela de decisão até à atribuição'
---

# P1: seguir a tabela de decisão até à atribuição

Quem deve verificar uma fatura de 1.000,01 se o limite de aprovação de outra pessoa é 1.000,00? A tabela de decisão compara os campos do documento com as regras e devolve uma lista de utilizadores ou grupos. O cartão do fluxo de trabalho determina quem recebe o documento e quem recebe uma tarefa.

Na interface em português, **AND** corresponde a **E** e **THEN** a **ENTÃO**. Configure o fluxo em dois passos.

1. O cartão **E** executa a tabela de decisão e guarda os resultados.
2. O cartão **ENTÃO** lê os resultados guardados e atribui o documento ou cria tarefas.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4" %}

**Vídeo:** Tabelas de decisão nos cartões de atribuição · 1:51 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Tabelas de decisão em dois passos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=0.25)

Tabelas de decisão decidem quem cuida de um documento. Em um workflow, elas funcionam em dois passos. Um cartão E executa a tabela de decisão e guarda o que ela retorna. Cartões ENTÃO usam esses retornos para atribuir o documento ou criar tarefas.

**Sucesso, condição não atendida ou erro** · [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=14.616)

O cartão E tem sucesso quando a tabela retorna pelo menos uma correspondência para o documento. Sem correspondência, termina como condição não atendida e segue o caminho laranja. Sem tabela selecionada ou quando a tabela não pode rodar, termina como erro.

**Executar a tabela e guardar os retornos** · [0:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=30.65)

Adicione o cartão E que verifica se a tabela de decisão tem retornos e escolha a tabela. Depois, configure-o para armazenar os dados retornados. Sem isso, os cartões seguintes não têm com o que trabalhar.

**O primeiro usuário recebe o documento** · [0:45](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=45.716)

No caminho de sucesso, o cartão ENTÃO que atribui com base no primeiro usuário retornado entrega o documento ao primeiro usuário da tabela. Cada usuário retornado, inclusive o primeiro, recebe uma tarefa ou uma notificação. Dê à tarefa um título, uma descrição e uma prioridade. Escolha se também envia um e-mail. Grupos nos retornos são ignorados.

**Sem campos: tudo vem da tabela** · [1:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=71.516)

Já o cartão que atribui o documento de forma sequencial a um usuário ou grupo com base na tabela de decisão não tem nenhum campo. Ele pega usuários e grupos da tabela, cada um com a prioridade que a tabela retorna ou a padrão. No fim da execução, a entrada com o menor número de prioridade recebe o documento, a menos que outro cartão já o tenha atribuído diretamente.

**Qual cartão para cada caso** · [1:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/pt.mp4#t=93.316)

Resumindo, para entregar o documento a uma pessoa e informar todos os outros, use o cartão do primeiro usuário. Para deixar a tabela decidir tudo, inclusive as prioridades, use o cartão sequencial sem campos. Para só criar tarefas, use o cartão de tarefas para retornos da tabela de decisão.

</details>

---

## Exemplo utilizado nesta página

Neste exemplo, o centro de custo e o montante total determinam quem verifica cada fatura.

| Regra | Centro de custo | Montante total | Resultado |
| ---- | ----------- | ------------ | ----------------- |
| 1 | 4711 | Até 1.000,00, inclusive | Revisor A |
| 2 | 4711 | Acima de 1.000,00 | Revisor B |

Defina intervalos que **não se sobreponham**, para que cada fatura corresponda a uma única regra. Escolha utilizadores que existam na sua organização.

---

## Passo 1: executar a tabela de decisão (cartão AND)

Adicione o cartão **E** que verifica se a tabela de decisão devolve resultados para o documento ou para a organização fornecedora. Escolha a tabela e ative o armazenamento dos dados.

| Definição      | O que escolher                                           |
| -------------- | -------------------------------------------------------- |
| Tabela de decisão | Neste exemplo, selecione *Approval by cost center*. |
| Armazenar Dados | **Armazenar** |

> ⚠️ Se escolher **Não armazenar**, os cartões **ENTÃO** seguintes não poderão utilizar os resultados para atribuir o documento.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-pt.png" alt="Cartão E com as opções Armazenar e Não armazenar no campo Armazenar Dados." width="370"><figcaption><p>Selecione Armazenar para que o cartão seguinte possa ler os resultados da tabela.</p></figcaption></figure>

### Os três caminhos de resultado

| Caminho                          | Quando acontece                                      | O que ligar                           |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Sucesso** | O documento corresponde a pelo menos uma regra. | Ligue o cartão de atribuição ou de criação de tarefas do passo 2. |
| **Condição não atendida** (laranja) | O documento não corresponde a nenhuma regra. | Defina uma ação alternativa, como a atribuição a um grupo predefinido. |
| **Erro** (vermelho) | Não foi selecionada nenhuma tabela ou não é possível executá-la. | Defina uma ação alternativa e avise o administrador. |

> ℹ️ Ligue sempre os caminhos **Condição não atendida** e **Erro**. Caso contrário, o documento pode ficar por atribuir sem que ninguém seja avisado.

---

## Passo 2: escolher o que acontece com os retornos (cartão THEN)

Ligue ao caminho **Sucesso** o cartão **ENTÃO** adequado ao seu objetivo.

| O seu objetivo                                                   | Cartão                                                                                                | O que faz                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Uma pessoa fica responsável e todas são avisadas** | Atribuir ao primeiro utilizador e criar tarefas para todos | O **primeiro** utilizador recebe o documento. Todos os utilizadores devolvidos, incluindo o primeiro, recebem uma tarefa ou notificação. O cartão ignora os grupos. |
| **A tabela define também a prioridade** | Atribuir em sequência a um utilizador ou grupo | O cartão não tem campos. Usa a prioridade da tabela ou a predefinida. No final, o utilizador ou grupo com o **menor número de prioridade** recebe o documento, salvo se outro cartão já o tiver atribuído diretamente. |
| **Criar apenas tarefas** | Criar tarefas a partir dos resultados | Cada utilizador ou grupo devolvido recebe uma tarefa ou notificação. A atribuição do documento mantém-se. |
| **Atribuir a um utilizador ou grupo** | Atribuir diretamente com base na tabela de decisão | O último utilizador ou grupo devolvido recebe o documento. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-pt.png" alt="Uma linha azul liga o cartão E ao cartão ENTÃO com o menu Tarefa/Notificação aberto." width="670"><figcaption><p>No caminho de sucesso, escolha Tarefa se cada utilizador tiver de agir ou Notificação se bastar um aviso.</p></figcaption></figure>

### Definições de tarefa

| Definição             | Significado                                          |
| ------------------- | ------------------------------------------------ |
| Tarefa / Notificação | Uma tarefa exige uma ação. Uma notificação apenas informa. |
| Título / Descrição | Ambos aparecem na lista de tarefas de quem as recebe. |
| Prioridade | No exemplo, a opção selecionada é **Alto**. |
| Notifique-os por e-mail | Selecione **Verdadeiro** para enviar também uma mensagem por e-mail. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-pt.png" alt="Tarefa Verificar a fatura com prioridade Alto e envio de e-mail ativo." width="326"><figcaption><p>Indique a ação na descrição. Neste exemplo, quem recebe a tarefa deve verificar e aprovar a fatura.</p></figcaption></figure>

### Outros cartões de tabela de decisão

| Cartão                                                                                                  | Utilização                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Atribuir em sequência com uma prioridade específica | Defina a prioridade no próprio cartão. |
| Atribuir e criar uma tarefa com prioridade de atribuição | Um único cartão combina a atribuição sequencial com a criação de uma tarefa. |
| Associar o primeiro utilizador ao fornecedor | O primeiro utilizador devolvido pela tabela fica responsável pelo fornecedor. |

---

## Quando várias regras correspondem

Quando há várias correspondências, o cartão determina quem recebe o documento.

| Cartão                           | Quem recebe o documento                        |
| ------------------------------ | -------------------------------------------- |
| Primeiro utilizador e tarefas para todos | O **primeiro** utilizador devolvido |
| Atribuição direta com base na tabela | O **último** utilizador ou grupo devolvido |
| Atribuição sequencial | O utilizador ou grupo com o **menor número de prioridade** |

> ⚠️ Várias correspondências **não** significam que todos esses utilizadores tenham de aprovar. Não confie na ordem das linhas da tabela. Se a ordem for importante, defina prioridades na tabela e utilize o cartão sequencial.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-pt.png" alt="Comparação entre atribuir ao primeiro utilizador, atribuir em sequência e criar apenas tarefas." width="800"><figcaption><p>Escolha o cartão em função de quem deve receber o documento e de quem precisa de uma tarefa.</p></figcaption></figure>

---

## Testar a sua configuração

Utilize apenas contas e documentos de teste. O cartão **E** executa a tabela de decisão mesmo em modo de teste.

| #   | Teste                                   | Resultado esperado                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Centro de custo 4711, montante de 1.000,00 | Revisor A |
| 2 | Centro de custo 4711, montante de 1.000,01 | Revisor B |
| 3 | Centro de custo 9999, sem correspondência | O caminho laranja executa a ação alternativa. |
| 4   | Ambas as regras correspondem (montantes sobrepostos)  | Depende do cartão (ver "Quando várias regras correspondem") |
| 5 | Escolheu **Não armazenar** em **Armazenar Dados**. | O cartão seguinte não consegue atribuir o documento com base nestes resultados. |
| 6 | O utilizador devolvido foi eliminado. | O caminho **Erro** executa a ação alternativa. |

No documento, verifique quem ficou responsável e que tarefas foram criadas. Consulte o registo do fluxo de trabalho para confirmar o caminho seguido.

[Continuar a aprender](./) · [Kit de formação](workflow-training-kit.md)

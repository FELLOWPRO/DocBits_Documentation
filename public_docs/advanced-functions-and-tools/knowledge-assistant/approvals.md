# Aprovações e níveis de acesso

O assistente DocBits pode fazer mais do que responder. Pode criar um agente, configurar uma automação ou preencher um formulário. Antes de alterar seja o que for, pergunta-lhe, a menos que tenha escolhido outra coisa. Esta página explica os três níveis de acesso e como aprovar ou rejeitar uma alteração.

O assistente age em seu nome. Vê e altera exatamente o que a sua função no espaço de trabalho permite. O nível de acesso apenas restringe isto ainda mais e nunca o alarga.

## Os três níveis de acesso

| Nível | O que o assistente faz |
| --- | --- |
| **Somente leitura** | Observa, nunca altera nada. |
| **Pergunte primeiro** | Pergunta-lhe antes de cada alteração ou eliminação. |
| **Auto** | Faz diretamente as alterações recuperáveis. Continua a perguntar antes de eliminar. |

## Escolher o seu nível

1. Abra **Company Brain** → **Configurações** e fique em **My settings**.
2. Abra o separador **Assistant**.
3. Em **Suas preferências**, escolha o **Nível de acesso**.

Também pode mudar o nível por baixo da caixa de introdução do assistente.

<figure><img src="../../.gitbook/assets/cb-access-level-pt.png" alt="Company Brain, Configurações, separador Assistant, My settings: a nota de que o assistente só pode fazer o que o utilizador pode e o nível de acesso com as opções Somente leitura, Pergunte primeiro e Auto"><figcaption><p>O nível de acesso em Configurações, Assistant. Neste exemplo, o administrador do espaço de trabalho limitou-o a «Pergunte primeiro», pelo que Auto não está disponível.</p></figcaption></figure>

A mesma página permite escolher de onde o assistente se abre (**Ponto de entrada**: **Borda da página** ou **Somente a paleta de comandos**) e o seu **Layout** (**Atracado** ou **Flutuante**). A paleta de comandos abre o assistente em qualquer altura.

### O limite definido pelo seu administrador

Um administrador do espaço de trabalho define o **Nível de acesso mais alto** que os membros podem escolher, em **Espaço de trabalho**, na mesma página. Se o administrador o limitou a «Pergunte primeiro», **Auto** não está disponível e a página di-lo. Com o limite **Somente leitura**, o assistente não altera nada no espaço de trabalho. Os administradores podem também dar ao assistente um nome que todos os membros veem (**Nome do assistente**).

## Aprovar ou rejeitar uma alteração

No nível **Pergunte primeiro**, uma alteração fica em pausa e o chat mostra um cartão de aprovação com o título **Approval** ou **Needs your review**. O cartão indica o que o assistente quer fazer e os respetivos argumentos.

* **Approve & run** executa a alteração.
* **Reject** descarta-a.
* **Allow this for the rest of the conversation** aprova o mesmo tipo de alteração para a conversa em curso.

Vários pedidos em aberto aparecem um a seguir ao outro numa barra com **Previous** e **Next**. Um pedido a que ninguém responde fica à espera em segundo plano. Pode responder mais tarde.

## Aprovações nas automações

Uma automação é executada sem a sua presença, por isso não pode fazer perguntas. No nível **Pergunte primeiro**, cada alteração interrompe a execução e notifica-o («Automation needs approval»). No nível **Auto**, as alterações reversíveis são executadas diretamente, e as eliminações e ações semelhantes continuam a interromper a execução. No nível **Somente leitura**, a automação só lê.

* O campo **Approval wait** limita o tempo que uma execução espera. Uma execução que ainda esteja à espera após este tempo falha.
* As **Standing approvals** listam as chamadas que permitiu para execuções futuras. Cada uma abrange recursos específicos. Caducam quando a configuração de agentes da automação, a sua função ou o limite de acesso mudam, quando expiram ou quando ficam muito tempo sem uso. As ferramentas que exigem sempre aprovação nunca aparecem aí.

Consulte [Automações](automations.md).

## O que as aprovações não abrangem

Uma aprovação controla as alterações que o assistente faz. Não verifica se uma resposta está certa. Abra a fonte de cada resposta antes de agir. Consulte [Chat com fontes](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->

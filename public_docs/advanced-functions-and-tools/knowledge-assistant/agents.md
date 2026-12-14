# Agentes

[12 casos práticos com vários agentes](multi-agent-use-cases.md)

[Como trabalhar com vários agentes](multi-agent.md)

Um agente é um especialista com instruções fixas e bases de conhecimento fixas. Escolhe-o no **Chat** e o mesmo agente pode ser executado numa automação. O Company Brain traz agentes integrados, os modelos setoriais acrescentam três cada um e pode criar os seus próprios.

## A lista de agentes

Abra **Company Brain** → **Agentes**. Os separadores **Todos**, **Estrelado**, **Recente** e **Espaço de trabalho** filtram a lista. Os cartões estão agrupados:

* **Embutido:** os agentes que acompanham o Company Brain: **Standard**, **Thorough**, **Wiki Questioner** e **DocBits Data Analyst**. [Escolher o agente certo](choose-the-right-agent.md) explica em que diferem.
* **Criado por mim:** os seus próprios agentes.
* **Espaço de trabalho · Outros membros:** agentes dos seus colegas e de modelos setoriais.

<figure><img src="../../.gitbook/assets/cb-agents-pt.png" alt="Separador Agentes com os botões Criar agente e Criar com o assistente, os filtros Todos, Estrelado, Recente e Espaço de trabalho, e cartões dos agentes integrados"><figcaption><p>A lista de agentes com os agentes integrados.</p></figcaption></figure>

Cada cartão mostra o nome, uma descrição curta, quem pode utilizar o agente (por exemplo **Organisation-wide**) e ícones do que ele pode usar, como bases de conhecimento.

## Descrever um agente numa frase

1. Escolha **Criar com o assistente**.
2. Escreva a quem o agente se destina e o que deve fazer. O campo aceita até 2000 carateres. A sugestão no ecrã dá um exemplo: um agente de suporte que responde a perguntas sobre o produto a partir da nossa base de conhecimento, cita as fontes e reconhece a falta de informações.
3. Escolha **Continue com o assistente**. O assistente escolhe os recursos e cria o agente. Escolha **Configurar manualmente** se preferir preencher tudo manualmente.

<figure><img src="../../.gitbook/assets/cb-agent-describe-pt.png" alt="Caixa de diálogo Descreva seu agente com o campo Descrição da tarefa e os botões Configurar manualmente e Continue com o assistente"><figcaption><p>A caixa de diálogo «Descreva seu agente».</p></figcaption></figure>

Verifique o resultado antes de contar com ele. Abra o novo agente e veja as bases de conhecimento e as instruções que o assistente escolheu. Altere o que não servir.

## Criar um agente manualmente

Escolha **Criar agente**. O editor tem estas secções:

| Secção | O que define |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** ou **Thorough**), **Agent Type** (uma predefinição que preenche as instruções, a lista de ferramentas e as bases de conhecimento recomendadas), **Name**, **Description** e **Long-term Memory**. |
| **Prompts** | As instruções do agente. |
| **Conversation** | Como o agente conduz uma conversa. |
| **Question suggestions** | Perguntas sugeridas para o início de um chat. |
| **Knowledge Base** | De que bases de conhecimento o agente lê. |
| **Tools** | Que ferramentas o agente pode usar. |

Escreva as instruções de modo que o agente indique a fonte de cada valor e responda «não consta dos documentos» quando um valor faltar. Os agentes dos modelos setoriais seguem estas regras e podem servir de modelo.

## Vários agentes numa só tarefa

Pode nomear vários agentes e as respetivas tarefas numa única tarefa. O assistente DocBits entrega cada parte ao agente indicado, e os agentes trabalham com os seus próprios modelos e bases de conhecimento. Por exemplo: «Peça ao agente Clause lookup o prazo de pré-aviso do contrato X e ao agente Contract parties todas as partes do contrato. Depois resuma as duas respostas numa só, com as fontes.»

Isto funciona num chat e numa automação. Numa automação não escolhe o agente num campo. Nomeia os agentes no texto da tarefa. Consulte [Automações](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Quem pode utilizar um agente

Com **Organisation-wide**, um agente é visível para todos na organização. Numa suborganização, vê os agentes dessa suborganização. Consulte [Administração](administration.md#suborganizacoes).

## Dicas

* Dê ao agente um nome claro e uma descrição que diga para que documentos serve. Os colegas escolhem pela descrição.
* Um agente, uma tarefa. Crie um segundo agente em vez de juntar uma segunda tarefa ao primeiro.
* Comece com **Standard**. Mude para **Thorough** quando as respostas exigirem comparações entre documentos.

# Agents

[12 business cases for multiple agents](multi-agent-use-cases.md)

[How to work with multiple agents](multi-agent.md)

An agent is a specialist with fixed instructions and fixed knowledge bases. You choose it in **Chat**, and the same agent can run in an automation. Company Brain brings built-in agents, the industry templates add three more each, and you can create your own.

## The agent list

Open **Company Brain** → **Agents**. The tabs **All**, **Starred**, **Recent** and **Workspace** filter the list. The cards are grouped:

* **Built-in:** the agents that come with Company Brain: **Standard**, **Thorough**, **Wiki Questioner** and **DocBits Data Analyst**. [Choose the right agent](choose-the-right-agent.md) explains how they differ.
* **Created by me:** your own agents.
* **Workspace · Other members:** agents of your colleagues and of industry templates.

<figure><img src="../../.gitbook/assets/cb-agents-en.png" alt="Agents tab with the buttons Create Agent and Create with assistant, the filters All, Starred, Recent and Workspace, and cards of the built-in agents"><figcaption><p>The agent list with the built-in agents.</p></figcaption></figure>

Each card shows the name, a short description, who may use the agent (for example **Organisation-wide**) and icons for what it can use, such as knowledge bases.

## Describe an agent in one sentence

1. Choose **Create with assistant**.
2. Write who the agent serves and what it should do. The field takes up to 2000 characters. The hint on the screen gives an example: a support agent that answers product questions from our knowledge base, cites sources and says when information is missing.
3. Choose **Continue with assistant**. The assistant chooses the resources and creates the agent. Choose **Configure manually** to fill in everything yourself instead.

<figure><img src="../../.gitbook/assets/cb-agent-describe-en.png" alt="Dialog Describe your agent with the field Task description and the buttons Configure manually and Continue with assistant"><figcaption><p>The dialog "Describe your agent".</p></figcaption></figure>

Check the result before you rely on it. Open the new agent and look at the knowledge bases and instructions the assistant chose. Change what does not fit.

## Create an agent by hand

Choose **Create Agent**. The editor has these sections:

| Section | What you set |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** or **Thorough**), **Agent Type** (a preset that fills in the instructions, the tool list and the recommended knowledge bases), **Name**, **Description** and **Long-term Memory**. |
| **Prompts** | The instructions of the agent. |
| **Conversation** | How the agent holds a conversation. |
| **Question suggestions** | Suggested questions for the start of a chat. |
| **Knowledge Base** | Which knowledge bases the agent reads from. |
| **Tools** | Which tools the agent may use. |

Write the instructions so that the agent states the source of every value and answers "not in the documents" when a value is missing. The agents of the industry templates follow these rules and can serve as a model.

## Let several agents share a task

You can name several agents and their assignments in one task. The DocBits assistant hands each part to the named agent, and the agents work with their own models and knowledge bases. For example: "Ask the agent Clause lookup for the notice period of contract X and the agent Contract parties for all parties of the contract. Then summarize both in one answer with the sources."

This works in a chat and in an automation. In an automation you cannot pick an agent in a field. You name the agents in the task text instead. See [Automations](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Who may use an agent

Under **Organisation-wide** an agent is visible to everyone in the organization. In a sub-organization you see the agents of that sub-organization. See [Administration](administration.md#sub-organizations).

## Tips

* Give the agent a clear name and a description that says which documents it is for. Colleagues choose by the description.
* One agent, one task. Create a second agent instead of adding a second task to the first one.
* Start with **Standard**. Switch to **Thorough** when answers need comparisons across documents.

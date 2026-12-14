# Chat with sources

[Which agent suits my question?](choose-the-right-agent.md)

In **Chat** you ask a question in your own words and Company Brain answers from the documents of your knowledge bases. Every answer that comes from a document shows a source reference. One click opens the document next to the answer.

{% hint style="info" %}
All examples on this page use **invented demo data**: fictitious companies, document numbers and values.
{% endhint %}

## Ask a question

1. Open **Company Brain** → **Chat**.
2. Choose an agent with the button below the input field. **Standard** is the default.
3. Type the question into **Ask a question or describe a task...** and send it.

<figure><img src="../../.gitbook/assets/cb-agent-picker-en.png" alt="Chat input with the open agent selection: built-in agents Standard, Thorough, Wiki Questioner and DocBits Data Analyst, then the custom agents"><figcaption><p>The agent selection below the input field. Built-in agents come first, then your custom agents.</p></figcaption></figure>

Below the input field you also find:

* **Paperclip:** attach a file to the question.
* **@:** pick one or more knowledge bases for this question. They appear as chips above the input field. Without a choice, the settings of the selected agent apply.
* **Model:** shows the model the agent uses, for example **DocBits Fast**.

Be precise. Use the document number if you have it. If you ask about a number that does not exist, the assistant answers "not in the documents" instead of giving the value of a similar number.

## Standard or Thorough

| Mode | What it does | Use it for |
| --- | --- | --- |
| **Standard** | A fast answer from your documents. | Single values and clear questions. |
| **Thorough** | Searches in several steps and checks the sources. | Comparisons, contradictions and questions that need several documents. |

The other built-in agents and the agents of your industry templates are described in [Choose the right agent](choose-the-right-agent.md) and [Agents](agents.md).

## Read the answer and open the source

An answer shows how many tool calls the agent needed and how long it took, for example "2 tool call(s) · 5s". The text names the document and the place where the value stands. Below it, a source chip carries the file name.

<figure><img src="../../.gitbook/assets/cb-chat-answer-en.png" alt="Chat answer about the gross weight of a consignment with a source chip below the text and the chosen knowledge base above the question"><figcaption><p>An answer with its source chip. The knowledge base of the question is shown above it.</p></figcaption></figure>

Click the source chip. The preview opens on the right and shows the document with the page where the answer was found. See [Tasks and where to find them](tasks-and-where-to-find-them.md#ask-a-question-and-open-the-source) for how each file type behaves in the preview.

* If a value is missing in your documents, the answer says "not in the documents". The source references next to it list documents the agent checked. They are not proof of a value.
* If a document exists in two versions, the answer gives the newer value and names the version it replaced.
* If two documents contradict each other, the answer names both values with their sources.

## Chat history

The list on the left keeps your conversations. Use **New chat** for an empty conversation and **Search chats** to find an earlier one. Open a conversation to read the answers and sources again. The settings **Chat history** and **Memory** under **Settings** control what is kept.

## Ask the assistant to change something

The assistant can also do things, not only answer: create an agent, set up an automation, fill in a form. Before it changes anything, it asks you, unless you chose a different access level. See [Approvals and access levels](approvals.md).

## Limits

* The answer is a research aid. Open the source before you act on a value.
* An agent answers only from the knowledge bases it may use. A question about a topic that is not in them gets "not in the documents".
* Totals and filters across many documents ("all open invoices above EUR 10,000") come from the DocBits dashboard, not from Chat.

See [What it can and cannot do](what-it-can-and-cannot-do.md) and [Troubleshooting](troubleshooting.md).

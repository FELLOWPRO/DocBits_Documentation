# Knowledge graph: what it does and when to switch it on

[Enable the knowledge graph](choose-the-right-agent/knowledge-graph-expert.md)

A **knowledge graph** is a map of the things in your documents and how they are connected. While Company Brain reads a document, it can pick out **entities** (companies, people, contracts, orders, products) and the **connections** between them, for example "supplier issues invoice" or "company is surety for contract". When you ask a question, the assistant can follow these connections to find related passages in other documents that a plain text search would not reach.

The switch is called **Enable Entity-Relationship Extraction** in the settings of a knowledge base. This page explains what it does, what it costs, and how to use the result.

{% hint style="info" %}
All examples on this page use **invented demo data**: fictitious companies, contract numbers and persons. They are not customer data.
{% endhint %}

## When it helps

The graph is worth switching on when your questions are about **relationships across documents**:

* Which contracts does a party have, and who is surety for them?
* Which subsidiaries are involved in an agreement?
* Which reports refer to this consignment note?

It does little for questions that ask for one value in one document ("What is the notice period in contract LV-2607-9239?"). The normal search answers these without a graph, faster and with less effort. It is also not a report: totals and filters across many documents ("all open invoices above EUR 10,000") still come from the DocBits dashboard.

{% hint style="warning" %}
**The graph costs time and model capacity.** Switched on, Company Brain makes one additional model call for every text passage it reads. Importing documents takes longer and uses more of your model quota. Switch it on for knowledge bases where connections matter, not for every knowledge base.
{% endhint %}

## Two switches, two people

Two settings have to be on before a knowledge base builds a graph:

| Setting | Who | Where |
| --- | --- | --- |
| **Knowledge graph** (function for the whole organization) | Administrator | **Company Brain** → **Settings** → **Organisation** → **Functions**. Off by default. See [Tasks and where to find them](tasks-and-where-to-find-them.md#switch-on-company-brain-administrator). |
| **Enable Entity-Relationship Extraction** (per knowledge base) | Anyone who may edit the knowledge base | Knowledge base > **settings** (gear symbol) > **Knowledge Graph** |

If the **Knowledge Graph** section is missing in the settings of a knowledge base, the function is off for your organization, or no graph storage is available. Ask your administrator.

## Switch it on for a knowledge base

1. Open the knowledge base and choose its **settings** (gear symbol next to the **Documents** and **Graph** tabs).
2. Open **Knowledge Graph**.
3. Switch on **Enable Entity-Relationship Extraction**.
4. Save.

Further settings appear once it is on:

| Setting | What it does |
| --- | --- |
| **Find new connection types automatically** | The assistant also proposes connection types that nobody listed beforehand. Proposals stay hidden until you approve them. See [Review connection types](review-connection-types.md). |
| **Additional Extraction Instructions** | Tell the assistant what to look for, in your own words, up to 4000 characters. For example: "Focus on contract parties, amounts, performance dates and liabilities." The assistant still returns its result in the fixed format, so your text cannot break the extraction. |
| **Relationship Types** | The kinds of connections to look for, for example `works_at` or `issues`. Enter them yourself or let the assistant suggest some. |
| **Sample Text** | A short text of your own to try the settings on. **Start Extraction** shows the entities and connections the assistant finds in it. Use it to check your instructions before you read many documents. |

Switching the extraction **off** clears the sample text and the list of relationship types. Your additional instructions are kept for the next time.

## What happens to documents that are already there

The setting applies to documents that are read **from now on**. When you change it in a knowledge base that already contains documents, DocBits asks whether to **rebuild the index**: it reads all existing documents again with the new setting. Choose **Confirm** to start, or **Cancel** to keep the documents as they are. If you cancel, you can start the rebuild later from **Data Sources**.

A rebuild reads every document again. With many documents it takes a while and uses model capacity in the same way as the first import.

{% hint style="info" %}
The **Indexing Strategy** with its options **RAG Search** and **Wiki Knowledge Base** cannot be changed once a knowledge base contains documents, because all documents would have to be indexed again. The knowledge graph is a separate setting and offers the rebuild shown above.
{% endhint %}

## Use the result

* **Graph tab.** Open the **Graph** tab of the knowledge base to see the entities and their connections as a picture.
* **Chat.** Search follows connections automatically. For questions about relationships, choose the agent **Knowledge Graph Expert**. It looks up the entity in the graph and then checks every name, number and date against the original passages. See [Choose the right agent](choose-the-right-agent.md).
* **Review.** Check proposed connection types and the sources of connections as described in [Review connection types](review-connection-types.md) and [Choose where a connection comes from](set-connection-source.md).

## Do not confuse it with the Wiki graph

The **Wiki** of a knowledge base has its own picture that shows which Wiki pages refer to each other. That is a link map between pages. The knowledge graph on this page shows entities and connections that the assistant **found in your documents**. The two do not depend on each other.

## Limits

* The graph is only as good as the extraction. The assistant can miss a connection or name an entity differently in two documents. Always check the source passage before you rely on a connection.
* Without a graph, **Knowledge Graph Expert** falls back to a text search and says so.
* The graph gives no legal advice and makes no approval, payment or compliance decision.

## Typical questions

| Question | Answer |
| --- | --- |
| I do not see **Knowledge Graph** in the settings. | The function **Knowledge graph** is off for your organization, or no graph storage is available. Ask your administrator. |
| I switched it on, but the Graph tab is empty. | The setting applies to documents read from now on. Upload new documents, or accept the rebuild for the existing ones. Wait until the status of the documents is **Completed**. |
| Why is importing slower now? | The assistant makes an additional model call for every text passage. Switch the extraction off for knowledge bases where you do not need connections. |
| Can I change **RAG Search** or **Wiki Knowledge Base** later? | Not once the knowledge base contains documents. Create a new knowledge base, or empty the existing one first. |
| Does the graph replace the dashboard? | No. Totals and filters across many documents come from the DocBits dashboard. |

See also [Tasks and where to find them](tasks-and-where-to-find-them.md) and [Models, limits and glossary](models-limits-glossary.md).

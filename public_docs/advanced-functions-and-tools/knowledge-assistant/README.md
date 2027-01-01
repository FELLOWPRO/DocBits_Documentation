# Company Brain

[Install Company Brain on macOS and Windows](install-company-brain.md)

[12 business cases for multiple agents](multi-agent-use-cases.md)

[How to work with multiple agents](multi-agent.md)

**When the Most Experienced Colleague Leaves**

On Friday, the service manager retires. On Monday, a customer asks when they can expect a reply about the "Blue Seven". The new colleague knows neither the nickname nor the exception in the service contract.

[Learning Path · Passing On Knowledge](knowledge-transfer.md) · [Law firm and contract review](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-en.zip" %}
Download exercise package · twelve fictitious PDFs in four folders
{% endfile %}

**Will we have both certificates for Pump 7 in May?**

Purchasing finds a certificate that expires on April 30. Searching only for expiry dates would miss a second requirement. The product sheet also lists a material certificate, and that certificate has no end date. The buyer needs to **request one renewal and clarify one missing date**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en.mp4" %}

[Watch with English captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en.html) · [Explore nine industry videos](industry-templates/README.md)

## Try it with three documents

Use **April 1, 2027** as the test date. Download these fictional documents and put all three into the same knowledge base.

* [Product sheet P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) names Demo Nord as the supplier and lists both required certificates.
* [Inspection certificate Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) includes an expiry date.
* [Material certificate Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) lists the material and gives no expiry date.

### How the knowledge base helps you answer the question

Under **Knowledge Base**, [create a document-based knowledge base](set-up-a-knowledge-base.md) called “Suppliers”. Under **Advanced**, choose **RAG Search** and **Wiki** together while the knowledge base is still empty. For this example, also enable the [knowledge graph](knowledge-graph.md) for your organization and relationship extraction for this knowledge base. Upload the files and wait for processing.

| Team question | How Company Brain helps | What to check |
| --- | --- | --- |
| “When does Z17 expire?” | **RAG** means *retrieval-augmented generation*. Search retrieves relevant passages and gives them to the language model to answer your question in [chat](chat-with-sources.md). | Open Z17 on page 1 and read “Valid through”. |
| “What does Demo Nord supply?” | The **wiki** creates linked topic pages. A new colleague can learn about the supplier and product and follow links to the documents. | Confirm details in the original sources. |
| “What else do we need for this pump?” | The **graph** can link Demo Nord to P7 and P7 to Z17 and Z18. You can discover the second certificate even if you only knew about Z17. | Compare the connections with the product sheet. The graph may miss a link. |

### Save the check so the whole team can repeat it

Chat handles a single question. To make sure everyone checks for missing dates on the next pump, select **Agents → Create Agent**. Name the [agent](agents.md) “Certificate reviewer”, select the Suppliers knowledge base and save this instruction under **Prompts**.

> Use only the Suppliers knowledge base. Find every certificate the product sheet requires for the requested product. Check each certificate as of the date provided. List expiries in the next 30 days separately from missing dates. Include product, certificate ID, finding, source file and page. Flag missing documents. Never invent a date.

Choose **Certificate reviewer** in chat and ask “Check P7 as of April 1, 2027.” Compare the response with this **expected checklist**.

| Finding | Evidence | Next step |
| --- | --- | --- |
| Z17 expires within 30 days | Z17.pdf, page 1, valid through April 30, 2027 | Request a renewal for May |
| Z18 has no end date | Z18.pdf, page 1, no validity period | Confirm validity with the supplier. A missing date does not establish expiry. |

### Run the same review every Monday

Select **Automations → New automation**. Enter “Every Monday at 7 AM, ask the Certificate reviewer to check P7 as of the run date. Show outstanding issues with sources.” Choose the team's time zone and **Read only**. Use **Run now** to test and review the result in the history before enabling the [schedule](automations.md).

Purchasing can start each week with the outstanding issues. When a new certificate arrives, the team updates the knowledge base. The agent keeps the same review rules. The team decides who contacts the supplier and whether the pump can be approved.

## More introductory videos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo with invented data · English · 1:23 min · FullHD_

[Video with captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Download video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4" %}

_Company Brain: from shared knowledge to agent automation · English · 2:22 min_

[Download Company Brain video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain in 78 seconds: from scattered documents to answers with sources · Demo with invented data · English · 1:18 min · FullHD_

[Download video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-en.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain in the DocBits client: the tabs at the top, an empty chat below.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>An answer with its source: the document opens next to the chat.</p></figcaption></figure>

{% hint style="info" %}
All examples in this section use **invented demo data**: fictitious companies, document numbers, amounts and values. They only show how the assistant works. They are not customer data and not a promise of results with your documents.
{% endhint %}

## The building blocks

| Building block | What it is | Where you find it |
| --- | --- | --- |
| **Knowledge base** | A shelf for your documents. DocBits reads them, also scans and photos, and makes them searchable. | **Knowledge Base** tab, see [Set up a knowledge base](set-up-a-knowledge-base.md) |
| **Chat** | The conversation. You ask, the agent looks things up and shows the source of each answer. | **Chat** tab, see [Chat with sources](chat-with-sources.md) |
| **Agent** | A specialist with fixed instructions and fixed knowledge bases. Built-in agents exist, and you can create your own, even from one sentence. | **Agents** tab, see [Agents](agents.md) |
| **Automation** | A task that comes back on its own, for example a report every Monday at 07:00. | **Automations** tab, see [Automations](automations.md) |
| **Approval** | The assistant asks before it changes anything. You choose how far it may act. | **Settings** → **Assistant**, see [Approvals and access levels](approvals.md) |
| **Knowledge graph** | A map of the parties, contracts and dates that belong together across documents. Optional. | **Graph** tab of a knowledge base, see [Knowledge graph](knowledge-graph.md) |
| **Industry template** | Three ready-made knowledge bases and three agents for your industry. Nine industries are available. | **Settings** → **Organisation**, see [Industry templates](industry-templates/README.md) |

## What you can do with it

* **Ask in plain sentences.** For example: "Which payment term and notice period apply to supply contract LV-2607-9239?" You get the value and the document it was read from.
* **Work with the valid version.** If a document exists in two versions, the assistant gives the value of the newer one and tells you which version it replaced. If two documents contradict each other, it names both values with their sources instead of choosing one.
* **Get "not in the documents" instead of an invented number.** If the information is not in your uploaded documents, the assistant says so. That is an answer you can act on: the document is missing.
* **Read scans and photos of documents.** Scanned PDFs are read by text recognition and can then be searched and queried.
* **Ask in your language.** In our tests the answer followed the language of the question (German, English and French were tested), even when the document was written in another language.
* **Describe an agent in one sentence.** Company Brain proposes the knowledge bases and the instructions. See [Agents](agents.md).
* **Let a question run on a schedule.** See [Automations](automations.md).
* **Start from an industry template.** An administrator switches on a template for one of nine industries and gets ready-made knowledge bases and agents. See [Industry templates](industry-templates/README.md).

## How it works in four steps

1. **An administrator switches Company Brain on** for your organization and, if wanted, an industry template. See [Administration](administration.md).
2. **You upload documents** into a knowledge base (PDF, scanned PDF, Word, Excel, Markdown, text, photos).
3. **You ask a question in Chat** and choose an agent. See [Chat with sources](chat-with-sources.md).
4. **You open the source** below the answer and confirm the value in the document.

Once a question is worth repeating, create an agent for it and an automation that runs it on a schedule.

## What it is not

Company Brain is a **research aid with sources**. It does not replace checking the original, and it does not decide for you.

* It gives **no legal advice** and makes no approval, payment or compliance decision.
* It is **not an archive**. Your archive or document management system stays the place for originals.
* It does **not replace reports and dashboards in DocBits**. Totals, lists and filters across many documents ("all open invoices above EUR 10,000") come from the DocBits dashboard and the extracted fields.
* It is **not a validated system**. In regulated areas such as life sciences, use it as a lookup aid only.

Read [What it can and cannot do](what-it-can-and-cannot-do.md) before you rely on it for important decisions.

## In this section

| Page | Use it to |
| --- | --- |
| [What is the DocBits Knowledge Base?](what-is-the-knowledge-base.md) | Understand the knowledge base as a shelf for your documents |
| [Set up a knowledge base](set-up-a-knowledge-base.md) | Choose type, indexing, description and document kind when you create a knowledge base |
| [Chat with sources](chat-with-sources.md) | Ask a question, choose an agent, open the source and read what each answer shows |
| [Agents](agents.md) | Pick a built-in agent, describe a new agent in one sentence, or let several agents share a task |
| [Automations](automations.md) | Run a question on a schedule and read the result |
| [Approvals and access levels](approvals.md) | Decide how far the assistant may act and approve or reject its changes |
| [Knowledge graph](knowledge-graph.md) | Switch on the map of parties, contracts and dates, and ask questions across documents |
| [Industry templates](industry-templates/README.md) | See what the template for your industry provides, with example questions |
| [Credits and billing](credits-and-billing.md) | See how importing documents uses credits |
| [Administration](administration.md) | Administrators: switch on Company Brain, templates, functions and sub-organizations |
| [Tasks and where to find them](tasks-and-where-to-find-them.md) | Find where to click for each task |
| [Choose the right agent](choose-the-right-agent.md) | Understand the built-in agents and pick the right one for your question |
| [Review connection types](review-connection-types.md) | Approve, change or reject the connection types the assistant proposes for the knowledge graph, and undo each decision |
| [Choose where a connection comes from](set-connection-source.md) | Allow a connection type or a kind of entry only from certain sources |
| [Have unit of measure differences explained in the chat](uom-reconcile.md) | Ask why quantity, unit or price of an invoice differ from order, receipt and bill of lading |
| [Have invoice processing times explained in the chat](invoice-processing-times.md) | Ask why an invoice was paid late and read the answer with days per step |
| [Set up invoice processing times](invoice-processing-times-setup.md) | Administrators: switch on the function per organization and check it |
| [Set up unit of measure reconcile](uom-reconcile-setup.md) | Administrators: switch on the function per organization, check master data and tolerances |
| [Knowledge bases: what is read and how to ask](knowledge-bases-and-search.md) | Learn what DocBits reads from a document and how to ask for an exact number |
| [Troubleshooting](troubleshooting.md) | Look up a symptom and the action that helps |
| [What it can and cannot do](what-it-can-and-cannot-do.md) | Understand the limits and what has been tested |
| [Models, limits and glossary](models-limits-glossary.md) | See which kinds of models are used, where the knowledge graph is kept, its limits and the terms used |
| [Use web search in the assistant](web-search-use.md) | Users: ask questions that need public information and know the limits |
| [Switch on and control web search](web-search-admin.md) | Administrators: switch on the optional web search and understand data protection and limits |

{% hint style="warning" %}
The demo documents we tested with are short and clean. Try a pilot with a few of your own documents, especially long contracts, handwritten notes or poor copies. Check the answers against the originals.
{% endhint %}

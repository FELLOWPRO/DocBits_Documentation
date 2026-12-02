# DocBits Company Brain

DocBits Company Brain answers questions from **your own documents**, inside the DocBits client. Every answer names the document it comes from, and one click opens that document next to the answer at the place where the information was found. You do not have to trust the answer: you open the source and check it.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demo with invented data · English · 1:23 min · FullHD_

[Video with captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Download video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4" %}

_Company Brain: from shared knowledge to agent automation · English · 2:22 min_

[Download Company Brain video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/en.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-en.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>An answer with its source: the document opens next to the chat.</p></figcaption></figure>

{% hint style="info" %}
All examples in this section use **invented demo data**: fictitious companies, document numbers, amounts and values. They only show how the assistant works. They are not customer data and not a promise of results with your documents.
{% endhint %}

## What you can do with it

* **Ask in plain sentences.** For example: "Which payment term and notice period apply to supply contract LV-2607-9239?" You get the value and the document it was read from.
* **Work with the valid version.** If a document exists in two versions, the assistant gives the value of the newer one and tells you which version it replaced. If two documents contradict each other, it names both values with their sources instead of choosing one.
* **Get "not in the documents" instead of an invented number.** If the information is not in your uploaded documents, the assistant says so. That is an answer you can act on: the document is missing.
* **Read scans and photos of documents.** Scanned PDFs are read by text recognition and can then be searched and queried.
* **Ask in your language.** In our tests the answer followed the language of the question (German, English and French were tested), even when the document was written in another language.
* **Start from an industry template.** An administrator switches on a template for eight industries and gets ready-made knowledge bases and assistants. See [Industry templates](industry-templates/README.md).

## How it works in four steps

1. **An administrator switches Company Brain on** for your organization and, if wanted, an industry template. See [Tasks and where to find them](tasks-and-where-to-find-them.md#switch-on-company-brain-administrator).
2. **You upload documents** into a knowledge base (PDF, scanned PDF, Word, Excel, Markdown, text, photos).
3. **You ask a question in Chat** and choose an agent. See [Choose the right agent](choose-the-right-agent.md).
4. **You open the source** below the answer and confirm the value in the document.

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
| [Tasks and where to find them](tasks-and-where-to-find-them.md) | Find where to click for each task: set up, upload, ask, check sources, manage knowledge bases |
| [Choose the right agent](choose-the-right-agent.md) | Understand the built-in agents and pick the right one for your question |
| [Review connection types](review-connection-types.md) | Approve, change or reject the connection types the assistant proposes for the knowledge graph, and undo each decision |
| [Choose where a connection comes from](set-connection-source.md) | Allow a connection type or a kind of entry only from certain sources, for example orders only from the table |
| [Ask about a supplier and get the document as proof](ask-about-a-supplier.md) | Ask what was agreed with a supplier and get the value with the clause and the contract as a source |
| [Check an invoice against the contract](check-invoice-against-contract.md) | Compare an invoice with the framework agreement and the delivery note and get every deviation with its source |
| [Have unit of measure differences explained in the chat](uom-reconcile.md) | Ask why quantity, unit or price of an invoice differ from order, receipt and bill of lading, and read the answer |
| [Have invoice processing times explained in the chat](invoice-processing-times.md) | Ask why an invoice was paid late and read the answer with days per step |
| [Set up invoice processing times](invoice-processing-times-setup.md) | Administrators: switch on the function per organization and check it |
| [Set up unit of measure reconcile](uom-reconcile-setup.md) | Administrators: switch on the function per organization, check master data and tolerances |
| [Troubleshooting](troubleshooting.md) | Look up a symptom and the action that helps |
| [What it can and cannot do](what-it-can-and-cannot-do.md) | Understand the limits and what has been tested |
| [Models, limits and glossary](models-limits-glossary.md) | See which kinds of models are used, where the knowledge graph is kept, its limits and the terms used |
| [Use web search in the assistant](web-search-use.md) | Users: ask questions that need public information, read the sources and know the limits |
| [Switch on and control web search](web-search-admin.md) | Administrators: switch on the optional web search, set confirmation, and understand data protection and limits |
| [Investigate supply chain cases in the chat (preview)](supply-chain-investigation-preview.md) | See what the investigation functions answer for order changes, receipts, overdue invoices, unvouchered receipts and quality cases, with sample data |
| [Industry templates](industry-templates/README.md) | See what the template for your industry provides, with example questions |

{% hint style="warning" %}
The demo documents we tested with are short and clean. How well the assistant works with your documents, for example long contracts, handwriting or poor copies, only a pilot with your own documents can show.
{% endhint %}

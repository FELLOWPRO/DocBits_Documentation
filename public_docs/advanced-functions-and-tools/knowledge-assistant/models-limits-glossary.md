# Models, limits and glossary

This page explains what the Knowledge Assistant uses to read, search and answer, what the knowledge graph cannot do, and the words used in this section.

## What it uses

The Knowledge Assistant works with models of different roles. The platform provides them.

| Role | What it does |
| --- | --- |
| **Embedding model** | Turns text into numbers so that similar passages can be found. It is used when documents are read and when you ask a question |
| **Reranking model** | Sorts the passages that were found by how well they answer the question |
| **Chat model** | Writes the answer. It also reads documents to propose the connection types of the knowledge graph |
| **Vision model** | Reads photos and images in documents |

Questions about the processing location, the language model used and data processing agreements are answered for your environment, bindingly, in your quotation. This documentation makes no statement about them.

## Where the knowledge graph is kept

The connections of the knowledge graph are stored in the same search system as your documents (OpenSearch). The review of connection types ([Review connection types](review-connection-types.md)) and the sources ([Choose where a connection comes from](set-connection-source.md)) work with this storage. If a knowledge base uses another graph storage, the review is not offered.

## Limits

* **Hidden until approved.** With **Find new connection types automatically** switched on, new connection types do not appear in search and chat until someone approves them.
* **New documents only.** Switching the setting on and saving a source rule apply to documents read afterwards. Existing connections are not changed.
* **One source per document.** A document counts as a document, a DocBits document, a table or a wiki page, never two at once.
* **Proposals depend on the model.** Which connection types are proposed depends on the language model and on your documents. Names can differ from document to document ("issues", "issued"). Use **It is the same as …** to merge them.
* **Rules by kind of entry** depend on the kind that the model names. They are less exact than rules on connection types.
* **Size.** The review lists at most the 100 most frequent types per list. The list of approved types holds at most 50 types.
* **Who can decide.** Only people who may edit the knowledge base can review and decide.

## Glossary

| Term | Meaning |
| --- | --- |
| **Knowledge base** | A collection of documents that you can ask questions about |
| **Knowledge graph** | The things found in the documents (entries) and the connections between them |
| **Entry** | One thing in the graph, for example a company, an invoice or an order |
| **Kind of entry** | What an entry is, for example "Order" or "Supplier". It can be used for a source rule |
| **Connection** | A link between two entries, for example "Mueller GmbH issues invoice RE-2291" |
| **Connection type** | The kind of a connection, for example "issues" |
| **Approved, rejected** | Your decision on a proposed connection type. Rejected types are hidden and not proposed again |
| **Source** | Where a connection was found: document, DocBits document, table or wiki |
| **Sub-organization** | A part of your organization in DocBits. Knowledge bases and documents belong to sub-organizations. See [What it can and cannot do](what-it-can-and-cannot-do.md) |
| **CROSS** | The view over all sub-organizations. It is read-only and chats stay private. To create a knowledge base or upload documents, choose a sub-organization first |

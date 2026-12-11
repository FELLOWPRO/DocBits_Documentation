# Set up a knowledge base

When you create a knowledge base, you decide how DocBits reads your documents. This page explains each choice with an example, so you pick the right one the first time. Some choices cannot be changed once the knowledge base contains documents.

{% hint style="info" %}
In the **Create Knowledge Base** dialog you first see only the name. Open the **Advanced** row to see the type, indexing, description, chunking and the other settings below. The settings of an existing knowledge base open with the gear symbol next to the **Documents** tab.
{% endhint %}

## Step 1: Choose the type

| Type | Choose it when | Example |
| --- | --- | --- |
| **Document-based** | You have files that people read: contracts, policies, manuals, delivery notes. | A folder of supplier contracts. You ask "What is the notice period in the contract with supplier X?" and the answer names the contract. |
| **FAQ Q&A** | You already have a list of questions with fixed answers. | Your support team's list "How do I reset my password?" with the approved answer. |

* **Document-based** reads whole files and splits them into passages. It is the right choice for most knowledge bases.
* **FAQ Q&A** is for structured question-and-answer lists, not for ordinary documents. A FAQ knowledge base has its own **FAQ Settings** and does not offer the indexing, chunking, advanced and graph settings below.

{% hint style="warning" %}
The type cannot be changed once the knowledge base contains content.
{% endhint %}

## Step 2: Choose how documents are indexed

| Indexing | What it does | Choose it when |
| --- | --- | --- |
| **RAG Search** | Cuts each document into passages and makes them searchable by meaning and by keyword. | You want precise answers from specific passages: "What does clause 7 say?" |
| **Wiki Knowledge Base** | Builds linked summary pages from your documents with the help of the language model. | You want an overview and connections between topics: "Which products does this supplier deliver?" |

You can switch on both.

{% hint style="warning" %}
You can change the indexing only while the knowledge base is empty. If you add documents first, you must empty the knowledge base to change it.
{% endhint %}

## Step 3: Describe the knowledge base

The **Knowledge Base Description** (up to 200 characters) tells people and agents what is inside. Agents read it to decide whether a question belongs to this knowledge base, so a good description sends the right questions to the right place.

A good description names:

* the subject ("Supplier contracts 2023 to 2026"),
* the kind of documents ("signed PDF contracts and amendments"),
* what it is not for ("no invoices, those are in the Invoices knowledge base").

**AI-generated description:** Upload documents, wait until their summaries are finished, then use **Generate AI description**. DocBits writes the description from the documents. It never overwrites your own text; use **Use as description** to copy it into the description field (it is cut to 200 characters), then save. The card also lists topics and typical questions, and shows when it was generated and from how many documents.

{% hint style="info" %}
Generating needs a sub-organisation. If you work in the parent organisation, choose a sub-organisation first. Nothing can be created or uploaded in the parent organisation.
{% endhint %}

## Step 4: Choose the document kind (chunking)

DocBits cuts every document into passages (chunks). Chunks that are too small lose context; chunks that are too large make answers vague. The **Document kind** buttons fill in sensible values for the most common cases. You can still change every value afterwards.

| Document kind | How it splits | Choose it for |
| --- | --- | --- |
| **Standard** | Picks a strategy per document. Small passages return their surrounding section. | Mixed documents. Start here if unsure. |
| **Scans** | Splits by sentences with more overlap, because text read from scans has no headings. | Scanned letters, faxes, photographed pages. |
| **Long reports** | Splits at headings into larger passages and returns the surrounding section. | Annual reports, audit reports, manuals with chapters. |
| **Tables / Excel** | Keeps tables together without overlap. Summaries name the sheet and every column. | Price lists, stock lists, spreadsheets. |
| **Contracts** | Splits at clauses and headings with overlap, so a clause keeps its context. German and English. | Contracts, terms and conditions, framework agreements. |
| **Custom** | Shown automatically when your values match no preset. DocBits names the closest preset. | Anything you tuned yourself. |

Under **Chunking Settings** you can also set the chunk size, the overlap between chunks, parent-child chunking and language hints. **Preview chunking** lets you paste a sample text and see how it would be split, without uploading a document.

{% hint style="warning" %}
Check your values after saving the chunking settings. In earlier tests, saving the section size did not always take effect.
{% endhint %}

## Step 5: Advanced settings

All of these are optional. They change how long a document takes to process.

| Setting | What it does | Example |
| --- | --- | --- |
| **AI Question Generation** | Writes related questions for every passage while the document is read. This helps the search find a passage when someone asks in different words. Processing takes longer. You can set the model, the number of questions (1 to 10) and instructions. | Instruction: "Write questions as a buyer in purchasing would ask them." |
| **Automatic Tagging** | After reading, picks fitting tags from the tags you already created. It never creates or deletes tags and costs one extra model call. You can limit the tags per document and skip documents that already have tags. | Tags "Contract", "Invoice", "Offer" are assigned automatically. |
| **Auto-generate knowledge base description** | Keeps the description up to date after documents are added, removed or summarised again. | A knowledge base that grows every week. |
| **Table Metadata Instructions** | Adds business context to the summaries of CSV and Excel files. | "This is a price list. Amounts are in EUR and per 100 pieces." |

## Step 6: Knowledge Graph

The **Knowledge Graph** is a separate setting. It appears under **Indexing & Parsing** only when your administrator has switched on the function **Knowledge graph** for the organisation and you work in a sub-organisation. Switch on **Enable Entity-Relationship Extraction** and DocBits reads the text and finds the things in it (entities, such as companies, people or products) and how they are connected (relationships).

Example: from the sentence "Müller GmbH delivers the pump P-200 to the plant in Hamburg" the graph keeps *Müller GmbH*, *pump P-200* and *Hamburg* as entities, with the relationships "delivers" and "located in".

You can enter the relationship types to look for, add instructions such as "focus on contract parties, amounts and dates", and test the extraction with a sample text before you use it.

{% hint style="info" %}
This is not the same as the link graph inside a Wiki. The Wiki graph shows references between Wiki pages. The Knowledge Graph shows entities and relationships extracted from your text. The result is shown in the [Knowledge Graph Explorer](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-en.png" alt="Knowledge Base tab with the button Create Knowledge Base, a note about organisation-wide knowledge bases and cards of knowledge bases with their document counts"><figcaption><p>The Knowledge Base tab.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-en.png" alt="Dialog Create Knowledge Base, Basic Information, with name, type Document-based or FAQ Q&A, indexing strategy RAG Search or Wiki Knowledge Base and description"><figcaption><p>The dialog "Create Knowledge Base".</p></figcaption></figure>

## Next steps

* [What is the DocBits Knowledge Base?](what-is-the-knowledge-base.md)
* [Tasks and where to find them](tasks-and-where-to-find-them.md)
* [Choose the right agent](choose-the-right-agent.md)

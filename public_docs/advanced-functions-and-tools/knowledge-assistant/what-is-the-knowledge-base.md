# What is the DocBits Knowledge Base?

The **DocBits Knowledge Base** is your own library inside the Knowledge Assistant. You put documents in, and the assistant answers questions from exactly these documents. Every answer names the document it comes from, and one click opens that document next to the answer at the place where the information was found.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-en.png" alt="Overview in three columns: add documents, ask questions, check the source. Each column shows three steps."><figcaption><p>The Knowledge Base in three steps: documents go in, you ask in plain language, every answer shows its source.</p></figcaption></figure>

## In short

* **What it is:** a collection of your own documents that the assistant can search. You can create several knowledge bases, for example one per topic or department.
* **What it is for:** finding information in contracts, policies, delivery notes and other documents by asking a question instead of searching through files.
* **How it works:** DocBits reads each document, makes it searchable and answers with the document as the source.
* **What it is not:** an archive, a reporting tool or a decision-maker (see below).

## What you can put in

* **Files:** PDF, scanned PDF, Word, Excel, Markdown, text and photos. The screen states a maximum of 50 MB per file.
* **Whole folders:** the folder structure is kept.
* **Text you write yourself:** with **Online Edit** you write a Markdown document directly in the knowledge base.
* **Documents that DocBits already holds,** such as invoices: use **From DocBits** instead of uploading them again.

{% hint style="warning" %}
Everyone who can open a knowledge base can read the content of the documents you add, even if they cannot open them in DocBits. Add only documents that all readers of the knowledge base may see.
{% endhint %}

## What happens to a document

1. DocBits **reads** it. Scanned PDFs are read by text recognition.
2. The text is **split into sections**. You can look at the sections and correct them (**View Chunks**).
3. The document becomes **searchable**. The status column shows Completed, Failed or May be stuck.

You sort documents with folders and tags, and you can add up to 20 custom fields per document.

## How you use it

1. Open **Knowledge Assistant** → **Chat**, choose an agent and ask your question in your own words.
2. Read the answer and click the source reference below it. The document opens next to the answer at the place where the information was found.
3. If the information is not in your documents, the assistant says so (“not in the documents”) instead of inventing a value.

The answer follows the language of your question, even when the document is written in another language.

## What it is not

* It is **not an archive.** Your archive or document management system stays the place for originals.
* It does **not replace reports and dashboards** in DocBits. Totals, lists and filters across many documents come from the DocBits dashboard and the extracted fields.
* It gives **no legal advice** and makes no approval, payment or compliance decision.
* It is **not a validated system.** Open the source and check the value before you decide.

## Technical background

Technically, the Knowledge Base works by retrieval-augmented generation (RAG): documents are split into sections and indexed; for each question the best matching sections are retrieved and handed to the language model as the basis for its answer.

## Next steps

[Knowledge Assistant](README.md) · [Tasks and where to find them](tasks-and-where-to-find-them.md) · [What it can and cannot do](what-it-can-and-cannot-do.md)

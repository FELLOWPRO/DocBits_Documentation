# Knowledge bases: what is read and how to ask

When you create a knowledge base you do **not** define what the assistant should extract. There is no field list and no extraction template per knowledge base. The assistant reads the **whole text** of every document you upload and answers from it. This page explains what that means for creating a knowledge base and for asking questions.

## What is read automatically

| Content | How it is read |
| --- | --- |
| Text in PDF, Word, Markdown and text files | Read completely and split into passages. |
| Tables in PDF and Excel | Read **row by row**. |
| Scanned PDFs and photos | Read by text recognition, then searchable like any other text. |
| A short summary per document | Written automatically after the text is read. |

Everything in the document can be asked about, for example a delivery note number, a production order or a delivery address. You do not have to name these values beforehand.

{% hint style="info" %}
Extracting **fields** such as invoice number, amount or supplier is a different function: document processing in DocBits. Totals, lists and filters across many documents come from the DocBits dashboard, not from the Knowledge Assistant.
{% endhint %}

## Name and description when you create a knowledge base

| Field | What it does |
| --- | --- |
| **Name** | Shown in the list and in the question field when you select the knowledge base. |
| **Description** | Optional. The assistant sees the first 240 characters when it has to choose between several knowledge bases. It does **not** change what is read or found. |

An empty description is fine as long as you select the knowledge base yourself (see below). If your organization has several knowledge bases, write one line that says what the documents are, for example "Delivery notes and order confirmations from Pfaudler, 2025".

## Asking about a specific number or name

1. **Select the knowledge base** in the question field (the **@** button) so that the assistant searches only there.
2. **Write the value exactly as it appears in the document**, together with the kind of document and, if you know it, the label. For example: "In the Pfaudler delivery note, which production order and which delivery number are listed? Is 9353939 the delivery number?"
3. **Open the source** below the answer and confirm the value in the document.

Labels in the question and in the document do not have to match. A delivery note may print "Lieferungsnr." where you write "delivery number" or "Belegnummer"; naming the number itself helps most.

## If the assistant cannot find a value that is in the document

* Check that the document shows **Completed** in the knowledge base. A document that is still processing is not searched yet.
* Select the document's knowledge base with **@** instead of searching all knowledge bases.
* Choose **Rebuild Document** for the document, wait until it shows **Completed** and ask again. This reads and indexes the document anew.
* If the answer still says that it cannot verify the value, report the **document name and the value** to support.

See also [Troubleshooting](troubleshooting.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

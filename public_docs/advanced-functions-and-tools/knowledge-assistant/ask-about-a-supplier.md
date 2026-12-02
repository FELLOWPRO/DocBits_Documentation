# Ask about a supplier and get the document as proof

Before you pay an invoice, negotiate a price or answer a supplier, you want to know what was agreed. In **Company Brain** you ask in plain words, for example "Which payment term and which cash discount apply to supplier X?". You get the value **and** the document and clause it was read from. If your documents do not contain the answer, the assistant says so instead of guessing.

{% hint style="info" %}
The examples on this page use **invented demo documents**: fictitious suppliers, contract numbers and values. We measured the behavior described here on our DocBits Local test installation on 2 December 2026. How the assistant behaves with your documents is not covered by this page. See [What it can and cannot do](what-it-can-and-cannot-do.md).
{% endhint %}

## What you get

* **The value you asked for**, for example the payment term, the cash discount, the volume discount, the annual bonus, the price adjustment clause or the notice period.
* **The place it comes from.** The answer names the clause (for example "§ 3 Payment terms") and shows the document as a small chip. Click the chip: the document opens next to the chat, so you can read the passage yourself.
* **An honest "not found".** If there is no contract for the supplier in your knowledge base, the answer says so and does not make up a term.

<figure><img src="../../.gitbook/assets/ka-supplier-answer-en.png" alt="Chat answer about the payment term of a supplier: net within 30 days, 3 percent cash discount within 14 days, with the clause named and the contract document as a source chip"><figcaption><p>The value, the clause and the contract as a source: click the chip to open the document.</p></figcaption></figure>

## What you need first

1. **The contracts are uploaded.** Upload the framework agreements, supply contracts, price schedules and amendments into a knowledge base (PDF, scanned PDF, Word, Excel, text). Scans are read by text recognition. See [Tasks and where to find them](tasks-and-where-to-find-them.md).
2. **Name the supplier and the contract number** in the file name or in the first line of the document. The assistant finds the right contract faster.
3. **Optional:** an administrator can switch on the [industry template for trade and wholesale](industry-templates/trade.md). It creates a knowledge base "Lieferantenverträge und Konditionen" and the assistant **Konditionen-Prüfer** that is set up for exactly these questions.

## How to ask

1. Open **Company Brain** → **Chat**.
2. Choose an agent below the input field. For a single value, **Quick Answer** (shown as **Standard**) is enough. For a question that needs several steps, choose **Smart Reasoning** (shown as **Thorough**), or the assistant of your industry template. See [Choose the right agent](choose-the-right-agent.md).
3. Tell the assistant **which knowledge base to use**: type **@** in the input field and pick the knowledge base. An assistant of an industry template already uses its own knowledge bases.
4. Ask about **one supplier** and name it as it appears in the contract.

Examples of questions:

* "What payment term and what cash discount does the framework agreement with supplier X set? Name the clause."
* "Which annual bonus does supplier X grant above 500,000 euros of annual turnover?"
* "Under which condition may supplier X adjust its prices?"
* "What is the notice period of the supply contract with supplier X?"

## When the answer is "not found"

If your documents contain no contract for the supplier, the assistant tells you so. That is a useful result: it shows that the document is missing, not that no term exists.

<figure><img src="../../.gitbook/assets/ka-supplier-not-in-documents-en.png" alt="Chat answer saying that no contract was found for the supplier in the knowledge base, so the payment term cannot be verified"><figcaption><p>No contract for this supplier in the knowledge base: the assistant says so and names no term.</p></figcaption></figure>

Then check:

* Is the contract uploaded, and in the knowledge base you selected with **@**?
* Does the file name or the first line name the supplier the way you wrote it?
* Is the document a scan? Wait until its status is **Completed**.

## How to read the answer

* **Value and clause.** Read the number together with the clause. A discount "of 3 %" without the condition "within 14 days" is not the whole term.
* **Several versions.** If a document exists in two versions, the assistant gives the value of the newer version and says which one it replaced. If two documents contradict each other, it names both values with their sources.
* **Source chip.** Always open the source before you act on a figure, especially for scans.

## Limits

* The assistant only knows **what you uploaded**. It does not know your ERP master data or contracts that are not in the knowledge base.
* It **looks up and compares**. It does not approve, pay or terminate anything and gives no legal advice.
* With poor scans, handwriting or stamps, the text recognition can misread a figure. Open the source and check.

## Related pages

* [Check an invoice against the contract](check-invoice-against-contract.md)
* [Industry template trade and wholesale](industry-templates/trade.md)
* [Choose the right agent](choose-the-right-agent.md)

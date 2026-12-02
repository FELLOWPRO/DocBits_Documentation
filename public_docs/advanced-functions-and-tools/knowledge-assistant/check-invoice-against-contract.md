# Check an invoice against the contract

An invoice can be wrong in small ways: a discount tier that was not applied, a cash discount that is lower than agreed, a quantity that is higher than what was delivered. Checking this by hand means reading the invoice, the contract and the delivery note side by side. In **Company Brain** you ask the assistant to do the comparison. You get a table with the value on the invoice, the value in the contract or delivery note, the deviation and the place where each value is stated.

{% hint style="info" %}
The examples on this page use an **invented demo set**: a framework agreement, an invoice and a delivery note (a scan) of a fictitious supplier. The invoice contains three deviations on purpose. We measured the behavior described here on our DocBits Local test installation on 2 December 2026. How the assistant behaves with your documents is not covered by this page. See [What it can and cannot do](what-it-can-and-cannot-do.md).
{% endhint %}

## What you get

The assistant compares the invoice with the **framework agreement** and the **delivery note** and reports for each check point:

| Check point | Compared with |
| --- | --- |
| Quantity per item | Delivery note (the contract may say that the delivered quantity is invoiced) |
| Unit price per item | Price schedule of the contract, if it is in your documents |
| Volume discount (tier) | Discount steps of the contract, calculated from the invoice subtotal |
| Cash discount (Skonto) and payment term | Payment clause of the contract |
| Annual bonus | Bonus steps of the contract, if the annual turnover is known |
| Open complaints for the same delivery | Complaints log, if it is in your documents |

For every deviation the assistant **calculates openly**, for example "50 pieces × 3.20 euros = 160.00 euros". Points that agree are marked as such. Points it cannot check are named, with the reason ("price schedule is not in the documents").

In our demo run the assistant found all three deviations of the invoice:

| Deviation on the demo invoice | What the assistant reported |
| --- | --- |
| Discount 2 % instead of 4 % | The subtotal of 17,115.00 euros is above the 15,000 euro step of § 3, so 4 % apply: the discount is too low (342.30 euros on the invoice against 684.60 euros on the subtotal). |
| Cash discount 1 % instead of 2 % | The payment clause (§ 5) grants 2 % within 14 days. |
| 800 pieces invoiced, 750 delivered | The delivery note records 750 delivered. § 6 says that the delivered quantity is invoiced. Difference 50 pieces, 160.00 euros. |

The payment term (30 days net) agrees with the contract, and the assistant did **not** report it as a deviation.

<figure><img src="../../.gitbook/assets/ka-invoice-check-1-en.png" alt="Chat with the assistant Konditionen-Prüfer: the question to check an invoice against the framework agreement and delivery note, and the first rows of the result table with the quantity checks and the 50 pieces overbilled"><figcaption><p>The question and the first rows: quantities against the delivery note, the 50 pieces too many on item 4.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-invoice-check-2-en.png" alt="Rest of the result table: tier discount two percent instead of four, payment term matches, cash discount one percent instead of two, annual bonus not determinable, open complaint, and the note that the price schedule is not in the documents"><figcaption><p>Discount, cash discount and payment term. Each row names the documents it comes from.</p></figcaption></figure>

## What you need first

1. **The documents are in a knowledge base:** the framework agreement, the invoice and the delivery note, plus the price schedule and the complaints log if you have them. Upload them into one knowledge base, or use the knowledge bases of the industry template.
2. **The assistant.** The easiest start is the [industry template for trade and wholesale](industry-templates/trade.md). An administrator switches it on, and you get the assistant **Konditionen-Prüfer** with its knowledge bases. Without the template, choose **Smart Reasoning** (shown as **Thorough**) and select the knowledge base with **@**.

{% hint style="info" %}
The names of the template's knowledge bases and assistants come with the template and are currently in German.
{% endhint %}

## How to ask

1. Open **Company Brain** → **Chat**.
2. Choose the assistant **Konditionen-Prüfer**, or **Smart Reasoning** with your knowledge base.
3. Name the invoice by its number and the supplier, and ask for every deviation with its source. For example:

> Check invoice RE-2026-11-0457 from Nordwerk Stahlhandel against the framework agreement and the delivery note. Name every deviation with the value on the invoice, the value in the contract or delivery note, and where it is stated.

The answer follows the language of your question, also if the documents are in another language.

## When the assistant asks you a question

If a value is missing, the assistant may ask you for it. A card **Question for you** appears above the input field, with a countdown of about two minutes. In our demo set the price schedule and the annual turnover were not in the documents, so the assistant asked for them.

<figure><img src="../../.gitbook/assets/ka-invoice-check-question-en.png" alt="The card Question for you with two input fields for the price schedule and the cumulative annual turnover, a countdown, and the buttons Skip and Submit"><figcaption><p>The assistant asks for what is missing. Type the value, or click Skip.</p></figcaption></figure>

* **Type the value and click Submit:** the assistant uses it in the check.
* **Click Skip, or let the countdown run out:** the assistant continues with what it has and names the points it could not check.

## How to read the answer

* **Open the sources.** Every row ends with chips for the documents used. Click a chip to open the document next to the chat.
* **Corrected figures are a calculation, not a decision.** The assistant says on which prices it calculated. If the price schedule is missing, it calculates with the prices on the invoice and says that they are **not confirmed** against the contract.
* **"Cannot determine" is a result.** The annual bonus tier needs the year-to-date turnover, which is usually not in the documents.
* **Wording varies.** The same question can be answered with slightly different wording and a different order of rows. The values and sources are what counts. Check them in the documents.

## Limits

* The assistant **does not release a payment** and does not decide whether an invoice is correct. The invoice in DocBits remains the binding document, the knowledge base is a working copy.
* **Unit prices can only be checked with the price schedule** of your contract. Without it the assistant says "not in the documents".
* Only documents in the knowledge base are compared. It does not read your ERP data.
* With poor scans, handwriting or stamps, the text recognition can misread a figure. Check the source.
* It compares invoices **one at a time**. For questions about quantities and units of an invoice against order, goods receipt and bill of lading, see [Have unit of measure differences explained in the chat](uom-reconcile.md). For the time an invoice took, see [Have invoice processing times explained in the chat](invoice-processing-times.md).

## Related pages

* [Ask about a supplier and get the document as proof](ask-about-a-supplier.md)
* [Industry template trade and wholesale](industry-templates/trade.md)

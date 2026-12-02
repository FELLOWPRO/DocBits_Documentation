# Have invoice processing times explained in the chat

If an invoice was paid late, Company Brain can tell you **where the time went**. You ask about a single invoice, and the assistant explains the processing time step by step, with days for each step. It builds the answer from the document history, the invoice data and the time of import.

{% hint style="info" %}
This function is optional and **off by default**. An administrator switches it on per organization (see [Set up invoice processing times](invoice-processing-times-setup.md)). If the assistant does not give you a timeline, ask your administrator whether **Invoice processing times** is switched on.
{% endhint %}

{% hint style="info" %}
The examples on this page use **invented demo invoices**. We measured the behavior described here on our DocBits Local test installation on 28 November 2026. How the function behaves with your invoices and in your environment is not covered by this page.
{% endhint %}

## What you get

For one invoice the assistant explains the processing time in these steps, each with the number of days:

1. **Receipt**: the source and the time stamp at which the invoice arrived.
2. **Creation in the system**
3. **Extraction**
4. **Validation**
5. **Approval**
6. **Export**
7. **Payment**

If a contract contains a payment term (for example in a framework agreement), the assistant compares it with the due date from your ERP and names a contradiction if there is one. See [Contract terms](#contract-terms).

## How to ask

1. Open **Company Brain** → **Chat**.
2. Choose the agent **Smart Reasoning** below the input field. See [Choose the right agent](choose-the-right-agent.md).
3. Ask about one invoice and give the **invoice number** or the **document ID**.

Examples of questions:

* "Why was invoice DEMO-UC1-R09 paid late?"
* "Where did the time go with invoice DEMO-UC1-R09?"
* "How many days did the approval of invoice DEMO-UC1-R09 take?"
* "Was the discount period missed for invoice DEMO-UC1-R09?"

The assistant needs **one invoice**. A question about many invoices at once ("Which invoices were paid late this month?") is not answered by this function. See [Limits](#limits).

## Example answer

The values come from the invented demo invoice DEMO-UC1-R09. The wording of an answer differs from case to case; what you can rely on is that every step carries its days.

> **Invoice DEMO-UC1-R09 was paid 6 days late.**
>
> * Receipt to payment: **20 days** in total, against a payment term of 14 days net.
> * Receipt: 10 days.
> * Approval: 9 days.
> * Payment: 1 day.

<figure><img src="../../.gitbook/assets/ka-invoice-timeline-en.png" alt="Chat answer for an invoice: a table with the days for each step from invoice date to payment, the invoice paid 6 days late, and the note that the longest steps are hints and not proof of the cause"><figcaption><p>The days per step in a real answer to the question "Where did the days go for this invoice? Why was it paid late?"</p></figcaption></figure>

How to read it: the longest parts were the first 10 days and the 9 days of approval. These two steps explain most of the delay. Open the invoice in DocBits to see the history behind each step.

## Contract terms

Terms from a contract, for example the payment term of a framework agreement, are **read by the assistant from the contracts in a knowledge base**. They are not stored as structured fields.

* If the contract and the ERP due date **contradict each other**, the assistant names both values.
* For an invoice **without a contract** you see "no structured contract". The assistant then works only with the data of the invoice.

## What "not recorded" means

Some steps are not recorded in the system for every invoice, for example approval, export or payment. The assistant does not guess a value for such a step. It writes **"not recorded"** for it. That means: DocBits has no time stamp for this step, not that the step took no time.

## Why "no invoice found" appears

You see only invoices of **your own view**. If your user works in a sub-organization, invoices of other sub-organizations are **not found**. The assistant then answers "no invoice found" and does not say whether the invoice exists elsewhere. If you expect the invoice to exist, check the invoice number and ask your administrator which organization you are working in.

## Limits

* **No amounts.** The assistant explains times, not sums. For example, the amount of a cash discount is missing. A missed discount period can only be recognized through the days.
* **One invoice per question.** An evaluation across many invoices (for example average processing time per supplier) does not exist yet. It is planned, but not available.
* **The approver as a person is not evaluated.** You see how long approval took, not who approved.
* **Calendar days.** All days are calendar days, including weekends and holidays.
* **Rounded values.** The assistant rounds. For example, an approval of 8.83 days is given as 9 days.

## Messages you may see

| Message | What it means | What to do |
| --- | --- | --- |
| no invoice found | No invoice with this number or ID exists in your view, or it belongs to another sub-organization. | Check the number or ID. Ask your administrator in which organization you are working. |
| not recorded (for a step) | DocBits has no time stamp for this step. | Open the invoice and check its history. |
| no structured contract | No contract term is available for this invoice. | None needed; the assistant works with the invoice data only. |

See also: [Tasks and where to find them](tasks-and-where-to-find-them.md), [Choose the right agent](choose-the-right-agent.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

# Investigate supply chain cases in the chat (preview)

Why is an invoice not paid? Why does a receipt not match an invoice? Where did a delivered lot go? Today the answer to such questions is spread over purchase orders, confirmations, delivery notes, goods receipts, invoices and quality records. **Supply chain investigations** let the assistant read these records together and explain the cause, with the records it relied on. This page shows what the five investigation functions answer and how to read their answers.

{% hint style="warning" %}
**This is a preview with sample data.** The five functions currently work on a **built-in sample data set**. They do not yet read the purchase orders, goods receipts or invoices of your own organization. In an organization without the sample data set, the functions report that they found nothing. Use this page to see what the functions will answer. Do not use them for decisions about your own invoices yet.

For your own invoices, two functions already work with your DocBits data: [processing times](invoice-processing-times.md) and [unit of measure differences](uom-reconcile.md). The [contract check](check-invoice-against-contract.md) works with the documents you upload.
{% endhint %}

{% hint style="info" %}
The sample data are invented: fictitious suppliers, purchase orders, lots and amounts. Every answer says that the data are synthetic example data. We measured the answers on this page on our DocBits Local test installation on 2 December 2026.
{% endhint %}

## The five functions

| You ask | The function answers with |
| --- | --- |
| What was ordered, confirmed, shipped, received and invoiced for a purchase order line? | The six quantities side by side, the history of the order changes (revisions), and open exceptions such as a confirmation that belongs to an older order revision. |
| Where are the goods, and why is the receipt not booked? | The state (in transit, received but not posted, posted), the dates kept apart (shipping, arrival, posting, invoice) and the posting delay in days. |
| Why is each overdue invoice not paid, and what is the next step? | The number and the open amount, the main blocker per invoice with the documents' values, a proposed role and next step, and the savings kept apart. |
| How is the balance of goods received but not yet invoiced made up? | Each receipt with what was booked, vouchered and what is left, the age of the open bookings, correction chains, and the comparison with the source report. |
| Where did a supplier lot go, how many corrective action requests (SCARs) did the supplier have, and what is the loss? | The lot balance (received, consumed per batch, on hold, shipped, unexplained), the number of distinct SCARs, and the documented loss with the status of a claim. |

All five functions **only read**. They post nothing, pay nothing and contact no supplier. A next step or a claim is always a **proposal for a person**.

## Examples with the sample data

### A purchase order was changed, the confirmation was not

A purchase order was created for 1,000 lb of salt, the invoice is for 2,000 lb. The assistant shows what is on the invoice and which order change it belongs to.

<figure><img src="../../.gitbook/assets/ka-scm-po-evidence-en.png" alt="Chat answer: the invoice bills 2,000 lb and belongs to purchase order revision 2; revision 1 was 1,000 lb; the supplier confirmation on file is for revision 1 and a confirmation for revision 2 is missing; the data are synthetic example records"><figcaption><p>The invoice follows revision 2 of the order. The confirmation on file belongs to revision 1.</p></figcaption></figure>

The assistant keeps apart what a document says and what it does not prove: an order change is **not** a supplier confirmation, and an invoice quantity alone does not prove what was delivered.

### Goods arrived, but the receipt was posted late

Canned beans arrived on 1 November. The invoice came first and could not be matched to a booked receipt.

<figure><img src="../../.gitbook/assets/ka-scm-receipt-status-en.png" alt="Chat answer about the receipt of canned beans: physical arrival, posting date and the posting delay in days, with the source records"><figcaption><p>The dates of arrival and posting side by side, with the delay in days.</p></figcaption></figure>

The posting delay is the posting date minus the physical arrival, in calendar days. For goods that are still in transit there is no delay.

### Why are the invoices overdue?

<figure><img src="../../.gitbook/assets/ka-scm-overdue-en.png" alt="Chat answer listing 47 overdue invoices grouped by blocker: goods receipt not posted, unit conversion expired, supplier confirmation stale, each with the proposed next step and the savings from paying on time"><figcaption><p>Each overdue invoice with its blocker and next step, grouped. The savings are listed by category.</p></figcaption></figure>

* The open amount of overdue invoices is a **liability that falls due**, never a saving.
* A cash discount whose date has passed is shown as **missed in the past**. Only discounts that are still open count as available.
* Fees you could avoid and process savings are only stated when they are evidenced. Otherwise the assistant says that they are not evidenced.

### Which receipts are unvouchered, and for how long?

<figure><img src="../../.gitbook/assets/ka-scm-uvr-en.png" alt="Chat answer about unvouchered receipts of a purchase order: the receipts older than 30 days with their age, the open amount and what each is waiting for"><figcaption><p>Open receipts by age. "Older than 30 days" means strictly more than 30 days.</p></figcaption></figure>

A correction or a new booking does not cancel the original booking. Only an explicit reversal that names the booking settles it. If a cause (unit of measure, changed order quantity, late posting) is not backed by a document, the assistant names it as a hypothesis or says that the cause is missing.

### Where did a contaminated lot go?

<figure><img src="../../.gitbook/assets/ka-scm-lot-scar-en.png" alt="Chat answer about a supplier lot: 2,000 lb received, 700 lb and 500 lb consumed in two batches, 800 lb on hold, three distinct SCARs, and the documented net loss with a note that the claim is a draft and insurance is unconfirmed"><figcaption><p>The lot balance, the SCARs of the supplier and the documented loss. The claim is a draft for a person to decide.</p></figcaption></figure>

* A lot is linked to a batch **only through documented movements**, never because supplier and date match. Quantity that no movement explains stays "unexplained".
* A quantity on hold is not a loss.
* Several loss cases are never added up to one total. Insurance or recovery stays "unconfirmed" until a document says otherwise.

## How to ask

1. An administrator switches on **Supply chain investigations** (see below).
2. Open **Company Brain** → **Chat** and choose **Smart Reasoning** (shown as **Thorough**). See [Choose the right agent](choose-the-right-agent.md).
3. Ask with the reference as it is printed: the purchase order number, the invoice number, the receipt number or the lot number.

Examples of questions:

* "PO-SALT-001 was created for 1,000 lb of salt, the invoice is for 2,000 lb. What is on the invoice and which order change does it belong to?"
* "Which invoices are overdue, why, and what is the next step?"
* "Which receipts of purchase order PO-UVR-001 are older than 30 days and what is each waiting for?"
* "Where did lot LOT-BEAN-X go, and how many SCARs has the supplier had between 1 August and 28 November?"

## For administrators

The function is **off by default**. You switch it on per organization under **Settings** → **Module** → **Document Integration** → card **Company Brain** → **Functions** → **Supply chain investigations**. With the switch off, the assistant does not offer the five functions.

* The functions read only. They post nothing.
* An organization sees only its own records, and a sub-organization sees only its own. A reference that is not visible looks exactly like a reference that does not exist.
* The switch does not connect your ERP. Until a connection to your own records is available, the functions answer from the sample data set only.

## Limits

* **Preview:** sample data only, no connection to your own purchase orders, goods receipts, invoices or quality records yet.
* The assistant gives **no thresholds of its own**. If your rules for holding a lot or for a late booking are not stored, it says so.
* The wording of an answer varies from run to run. Check the figures and the records named below the answer. We asked every question three times. The functions for order changes, unvouchered receipts, overdue invoices and lots gave all expected figures in every run. The receipt function named the posting delay in days in only one of three runs when asked why an invoice did not match.

## Related pages

* [Have invoice processing times explained in the chat](invoice-processing-times.md)
* [Have unit of measure differences explained in the chat](uom-reconcile.md)
* [Check an invoice against the contract](check-invoice-against-contract.md)

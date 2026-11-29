# Investigate purchasing, receiving, payables and supplier quality in the chat

With the **supply chain investigations** the Knowledge Assistant can answer five kinds of questions from the documents: what a purchase order line says, where goods really are, what makes up the balance of goods received but not yet vouchered (UVR), why invoices are overdue and where a supplier lot went. The assistant reads the documents, keeps the numbers and dates exactly as DocBits has them and names the sources. It does not book, pay or contact anyone.

{% hint style="info" %}
This function is optional and **off by default**. An administrator switches it on per organization (see [Set up supply chain investigations](supply-chain-investigations-setup.md)). If the assistant does not answer these questions from documents, ask your administrator.
{% endhint %}

{% hint style="warning" %}
**Read this first: the data behind this stage is synthetic.** At this stage the five investigations read only an **invented demo data set** (marker `DEMO-SCM`). There is **no live connection** to Infor ERP / SAP or to another ERP. The numbers on this page come from that demo data set and were recalculated by a check script. They are not an analysis of your documents. How the investigations behave with your own data is not covered by this page. When an answer is based on demo data, the assistant is instructed to say so.
{% endhint %}

## The five investigations

Each investigation answers one kind of question. You do not choose a tool. You ask in your own words, and the assistant picks the investigation that fits.

| Investigation | The question it answers |
| --- | --- |
| **Purchase order evidence** (`po_evidence`) | What was ordered, confirmed, shipped, received and invoiced for one purchase order line, and which document supports which quantity? |
| **Receipt status** (`receipt_status`) | Where are the goods really, what is booked about them, and how late is the booking? |
| **UVR reconcile** (`uvr_reconcile`) | What makes up the UVR balance, which receipts are open and how much is older than a number of days? |
| **Overdue invoices** (`overdue_invoices`) | Why is each overdue invoice not paid, and what does it need next? |
| **Quality case** (`quality_case`) | Where did a supplier lot go, how many SCARs does a supplier have and what did the problem cost? |

## How to ask

1. Open **Knowledge Assistant** → **Chat**.
2. Ask your question. Give the reference as printed on the document: the purchase order number, the invoice number, the goods receipt ID, the lot number or the supplier ID.
3. Add a date only if you want the situation on a specific day. Without a date the assistant uses the date of the data. In the demo data set this is **28 November 2026**. The assistant never takes the date from the system clock.

## Example 1: what the documents say about a purchase order line

Question: "What do the documents say about purchase order PO-SALT-001, line 1?"

In the demo data the order was **1,000 lb** in revision 1 and was raised to **2,000 lb** in revision 2. The supplier confirmation still refers to revision 1. The invoice is for 2,000 lb at 0.50 USD, which is 1,000.00 USD.

* The assistant shows the six quantities apart: ordered, confirmed, shipped, physically received, posted as goods receipt and invoiced, each in its original unit.
* It names the open exception: a **stale confirmation**. The confirmation covers 1,000 lb of revision 1, not the 2,000 lb of revision 2.
* A change of the order is not a confirmation by the supplier. If the confirmation is missing or outdated, the assistant says so.
* In a variant of the demo data, a valid confirmation of revision 2 for 2,000 lb exists. Then the exception does not appear.

## Example 2: where the goods are

Question: "Has the order PO-CANS-001 arrived, and why is the receipt not booked?"

In the demo data the canned beans arrived physically on **1 November**. The invoice is dated 2 November, the receipt was entered on 3 November and booked on **22 November**.

* Looking at 10 November, the goods were received but not booked, and the booking had been open for **9 days**. Matching may proceed on the receipt side.
* Looking at 23 November, the receipt is booked. The booking delay is **21 calendar days**.
* The pepper order (PO-PEP-001) is different. The goods are **still in transit**, although an invoice exists. This is **not** a booking delay. An invoice does not prove that goods arrived.

The assistant names the days exactly as DocBits calculates them. It does not call a delay too long or too short, because no threshold is stored.

## Example 3: UVR, goods received not yet vouchered

Question: "How is the UVR made up for PO-UVR-001, and how much is older than 30 days?"

In the demo data the open bookings are 31, 30 and 29 days old with 500, 400 and 300 USD. **Older than 30 days means strictly more than 30 days.** Only the 500 USD booking counts. The booking that is exactly 30 days old does not.

* **Variant A** (with a reversal): net 1,000 USD, UVR 0 USD.
* **Variant B** (without a reversal): net 3,500 USD, UVR 2,500 USD.
* Age counts from the posting date.
* Only an explicit reversal that names the booking it reverses settles that booking. A new booking never cancels the original.
* The assistant compares the calculated balance with the source report (tie-out). If the difference is not zero or not explained, it says so.
* In the demo data no document gives a cause for the open items. The assistant then says that the cause is **missing**. It does not guess one.

## Example 4: why invoices are overdue

Question: "Why are our invoices overdue, and how many?"

In the demo data there are **47 overdue invoices** with **47,000 USD** open. The assistant names one primary blocker for each invoice:

| Primary blocker | Invoices |
| --- | ---: |
| Receipt not posted | 20 |
| Unit of measure unresolved | 15 |
| Stale confirmation | 12 |

* If several blockers apply, the first applicable one in this order is the primary one: receipt not posted, unit of measure, stale confirmation. This order is an assumption of the demo data set. It is marked as such.
* **Cash discount (Skonto).** At 2 percent, **940 USD** of discount were missed in the past. They cannot be obtained by paying now. **0 USD** can still be taken today.
* The open amount of 47,000 USD is **not a saving**. It is a liability that falls due. Avoidable fees and modeled process savings are **not evidenced** in the data, and the assistant says so.
* If you ask about a single invoice, for example INV-OVA-001, you get its documents and the concrete reason.
* A long list is paged, 25 invoices at a time by default. The totals always cover all overdue invoices. The assistant says when a list is partial.
* No customer heatmap was provided with the demo data. The assistant says that, and does not draw one from guesses.

## Example 5: supplier lot and SCARs

Question: "Where did lot LOT-BEAN-X go, and how many SCARs does the supplier have?"

In the demo data the goods receipt (abc123) holds **2,000 lb**. It splits into **700 lb** (batch A), **500 lb** (batch B) and **800 lb** on hold. The remainder is **0 lb**.

* A lot is linked only through documented movements. A matching supplier or date is not enough. Quantity that no movement explains stays **unexplained**.
* **3 SCARs** for the supplier in the period: 2 open and 1 closed. One duplicate was removed. One SCAR of another supplier was excluded.
* **Loss:** gross 11,000 USD, credits -1,500 USD, **net 9,500 USD**. The net loss is the documented figure for a claim draft. An alternative valuation is shown next to it and never added. A held quantity is not a loss.
* **Insurance or recovery stays unconfirmed.** The assistant does not say that a claim will be paid.
* Holding the lot, contacting the supplier and filing a claim appear only as **drafts** for a person to decide. Nothing was executed.
* The assistant quotes a stored hold rule. If none is stored, it says "no rule stored". It invents no threshold, for example a number of findings that triggers a hold.

## How to read the answer

Every finding in an answer has one of four states. The assistant passes the state on unchanged.

| State | Meaning |
| --- | --- |
| **verified** | A document, or several that agree, states it. |
| **contradictory** | Documents say different things. The assistant names both. |
| **missing** | The document or event that would settle it does not exist. The assistant names what is missing. It does not estimate. |
| **hypothesis** | Only an indirect hint exists. The assistant marks it as a hypothesis, not proven. It is never turned into a fact. |

* **Sources.** Each statement comes with the IDs of the documents behind it. A statement without a source is not allowed in an answer.
* **Numbers.** The assistant quotes numbers, dates, days and amounts from the investigation with unit and currency. It does not calculate, round or convert them itself.
* **Gaps.** If something is missing, the answer lists it as a gap.
* **Proposals.** A responsible role and a next step are **proposals**, not decisions. They are chosen from a fixed list: purchasing, receiving, accounts payable, supplier quality, master data.

## What the assistant says when it finds nothing

* **Nothing found.** If there is nothing you may see for your reference, the assistant says only that it found nothing. It gives no reason and no hint whether the record exists elsewhere.
* **Several matches.** If several records fit, the assistant lists them and asks which one you mean. A purchase order with several lines needs the line number.

## Limits

* **Reading only.** The investigations never book, pay, contact a supplier, change a document or file an insurance claim.
* **Insurance stays unconfirmed.** A claim status is confirmed only if the data names a coverage reference. The demo data does not.
* **No invented thresholds.** The assistant does not say that a delay is too long, or when a lot must be held, unless a stored rule says so.
* **Demo data only at this stage.** The investigations use a fixed, invented data set. They do **not** read live from Infor ERP / SAP or another ERP. Do not use an answer as an analysis of your own business.
* **No guarantee.** The values on this page were recalculated for the demo data. This page makes no statement about how complete or correct answers are for your data.
* **Rate limit.** At most 30 questions per minute are answered per organization and server instance. Further requests have to wait.

See also: [Set up supply chain investigations](supply-chain-investigations-setup.md), [Tasks and where to find them](tasks-and-where-to-find-them.md), [Choose the right agent](choose-the-right-agent.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

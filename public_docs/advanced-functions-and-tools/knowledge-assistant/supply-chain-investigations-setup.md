# Set up supply chain investigations

With the **supply chain investigations** the Knowledge Assistant can answer questions about a purchase order line, goods receipts, the UVR balance (goods received, not yet vouchered), overdue invoices and supplier lots and SCARs, from the documents. This page is for **administrators**. Your users find the question examples under [Investigate purchasing, receiving, payables and supplier quality in the chat](supply-chain-investigations.md).

The function is one switch **per organization** and **off by default**. It only reads. It books nothing, pays nothing, contacts no supplier and changes no document.

{% hint style="warning" %}
**Demo data only at this stage.** The five investigations read an **invented demo data set** (marker `DEMO-SCM`). There is **no live connection** to Infor ERP / SAP or to another ERP source. Switching the function on does **not** make it analyze your own purchase orders, receipts or invoices. This page does not describe how the function would behave with your data.
{% endhint %}

## Switch it on

1. Open **Settings** → **Module** → **Document Integration**.
2. Open the card **Knowledge Assistant** and go to **Functions**.
3. Switch on the entry for the supply chain investigations.

The setting applies to the whole organization. One switch covers all five investigations.

## Prerequisites

All of these must be true. If one is missing, the function is not available, and the assistant answers without it.

* **The Knowledge Assistant is switched on** for the organization.
* **The asking user is an active member** of the organization, and of the sub-organization if the user works in one.
* **The switch for the supply chain investigations is on** for the organization. It is read from the organization level, not from a sub-organization.
* **The demo data is released for your organization.** The demo data set runs only on test and Local environments, and only after the **operator of the environment** has allowed it for the platform and assigned it to your organization. You cannot set this yourself in the customer settings. If your organization has no demo data assigned, every question is answered with "nothing found" (see below).

There is nothing to prepare in your documents, master data or tolerances. At this stage the investigations do not read them.

## Organization and sub-organization

* A **sub-organization follows its organization**, unless the operator has assigned something different to that sub-organization. A different assignment overrides the organization value for that sub-organization.
* The view of the **whole organization** sees the whole demo organization. The view of a **sub-organization** sees the demo sub-organization only.
* Demo data of another organization is **not visible**. The demo data set contains a second, separate organization to check this. It must not appear in the answers of the first.

## What happens when data is missing

If the organization has no data for the investigations, for example because the demo data is not assigned, the answer is **the same** as for a record that does not exist. The assistant says that it found nothing. The answer does not reveal whether the organization has a data set at all, and it does not say why nothing was found.

The same short answer appears for a reference that does not exist, for example an unknown purchase order number. A user who gets "nothing found" for a reference that should exist should check the reference first, then ask you whether the demo data is assigned to the organization and the sub-organization in question.

## What to check after switching it on

1. Ask in **Chat**: "What do the documents say about purchase order PO-SALT-001, line 1?" You should see 1,000 lb in revision 1, 2,000 lb in revision 2 and a stale confirmation.
2. Ask about **UVR** with older than 30 days. In the demo data only 500 USD is strictly older than 30 days.
3. Ask about a **reference that does not exist**. The assistant must say that it found nothing.
4. Check as a user of an organization **without demo data** that the demo purchase orders are not found.
5. Switch the function **off** and ask again. The assistant must no longer use the investigations.

## Error pictures

| What the user sees | Likely cause | What to do |
| --- | --- | --- |
| The assistant says it found nothing for every reference | No demo data assigned to the organization or sub-organization, or the platform does not allow the demo data | Ask the operator of your environment. |
| The assistant does not use the investigations at all | The switch is off, the Knowledge Assistant is off, or the user is not an active member | Check the switch, the Knowledge Assistant and the user. |
| The assistant says it could not read the data | A temporary error, for example a data source that could not be read | Try again. If it persists, contact support. |
| Questions are refused for a short time | More than 30 questions per minute for the organization on one server instance | Wait a minute and ask again. |
| The assistant asks which record you mean | Several records match, for example a purchase order with several lines | Give the line number or a more exact reference. |

The exact wording of these messages in the chat is not fixed by this page.

## Data protection

* The investigations work only with the data of **your organization** and only for the user who asks. Every call checks the organization, the user and the sub-organization again.
* They **only read**. They write nothing to DocBits or to an ERP.
* Each answer is logged as an event with the name of the investigation, organization, sub-organization, user, result and duration. The event contains **no question parameters and no document data**.
* The answer names document IDs as sources. Whoever sees the answer sees these IDs.

## Limits of this stage

* **Demo data only.** No live connection to Infor ERP / SAP or other sources. No import of your own data.
* **Reading only.** Holding a lot, contacting a supplier and filing a claim appear as drafts for a person to decide. Nothing is executed.
* **Insurance stays unconfirmed.** The status is confirmed only if the data names a coverage reference.
* **No invented thresholds.** The investigations quote a stored hold rule or say that none is stored. They do not rate a delay as too long or too short.
* **Analysis date from the data.** Without a date in the question, the date of the data set applies (28 November 2026 for the demo data), never the system clock.
* **Rate limit.** 30 questions per minute per organization and server instance.
* **One question, one reference.** Purchase order evidence and receipt status work on one order line. A list over many orders is not part of these two investigations.
* **No guarantee.** This page makes no statement about the completeness or correctness of answers for your own data.

See also: [Investigate purchasing, receiving, payables and supplier quality in the chat](supply-chain-investigations.md), [Tasks and where to find them](tasks-and-where-to-find-them.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

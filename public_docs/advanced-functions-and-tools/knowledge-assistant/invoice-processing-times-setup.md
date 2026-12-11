# Set up invoice processing times

With **Invoice processing times** Company Brain can explain, for a single invoice, where the processing time went: receipt, creation in the system, extraction, validation, approval, export and payment, each with days. This page is for **administrators**. Your users find the question examples under [Have invoice processing times explained in the chat](invoice-processing-times.md).

The function is a switch **per organization** and **off by default**.

{% hint style="info" %}
We measured the behavior described here on our DocBits Local test installation on 28 November 2026. How the function behaves with your invoices and in your environment is not covered by this page.
{% endhint %}

## Switch it on

1. Open **Company Brain** → **Settings** and choose the **Organisation** tab. Only administrators see this tab.
2. Scroll to **Functions**.
3. Switch on **Invoice processing times**.

The setting applies to the whole organization. In the German interface the switch is called **Rechnungs-Durchlaufzeiten**.

## Prerequisites

* **Invoice data and history exist in DocBits.** The assistant calculates the times from the document history, the invoice data and the time of import. Steps for which DocBits has no entry are shown as "not recorded". This can affect approval, export and payment for some invoices.
* **For contract terms: contracts in a knowledge base.** A term such as the payment term of a framework agreement is **read by the assistant from the contracts** in a knowledge base. It is not stored as a structured field. For invoices without a contract the assistant answers "no structured contract" and works with the invoice data only. If your users want to compare ERP due dates with contract terms, upload the contracts into a knowledge base first. See [Tasks and where to find them](tasks-and-where-to-find-them.md).

## Who sees which invoices

The function follows the **sub-organization view of the user who asks**. Invoices of other sub-organizations are not found: the assistant answers "no invoice found" and gives no hint whether the invoice exists. A user who reports "no invoice found" for an invoice that exists is therefore often working in a different sub-organization.

## What to check after switching it on

1. Ask about **one known invoice** by invoice number or document ID in **Chat** with the agent **Smart Reasoning**.
2. Compare each step and its days with the history of the invoice in DocBits.
3. Check an invoice without a contract: you should see "no structured contract".
4. Check an invoice with a contract: if the contract term and the ERP due date differ, the assistant names the contradiction.
5. Check as a user of **another sub-organization** that the invoice is not found.

## Data protection

* The assistant works with the invoice data and the history of **your organization** and only for the invoices that the asking user may see.
* Contract terms are read from contracts in a knowledge base. Check who can open that knowledge base before you put contracts into it.

## Limits of this stage

* **No amounts.** The function explains times, not sums. The amount of a cash discount is missing; a missed discount period can only be recognized through the days.
* **One invoice per question.** An evaluation across many invoices is planned and **not available**.
* **Steps that are not recorded** appear as "not recorded".
* **The approver as a person is not evaluated.**
* **Calendar days**, rounded: 8.83 days of approval are given as 9 days.

See also: [Have invoice processing times explained in the chat](invoice-processing-times.md), [Tasks and where to find them](tasks-and-where-to-find-them.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

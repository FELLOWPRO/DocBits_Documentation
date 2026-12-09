# Have unit of measure differences explained in the chat

If the quantity, the unit or the price on an invoice does not agree with the purchase order, the goods receipt or the bill of lading, Company Brain can tell you **why**. You ask about a single invoice. The assistant compares invoice, purchase order, goods receipt and bill of lading line by line, converts everything to one base unit and names the conversion factor and where it comes from. Without this function you would have to check two or three places yourself.

{% hint style="info" %}
This function is optional and **off by default**. An administrator switches it on per organization (see [Set up unit of measure reconcile](uom-reconcile-setup.md)). If the assistant does not compare the documents, ask your administrator whether **Unit of measure reconcile** is switched on.
{% endhint %}

{% hint style="info" %}
The examples on this page use **invented demo documents**. The values were recalculated in the automated tests of the function. How the function behaves with your documents and in your environment is not covered by this page.
{% endhint %}

## What you get

For one invoice the assistant compares, for every invoice line, the **quantity, the unit, the price per unit and the total** across these documents:

1. **Invoice**
2. **Purchase order**
3. **Goods receipt**
4. **Bill of lading**

It converts each document to a **base unit** and names the **conversion factor** with its **source**. It also names the **tolerance** it applied and the **document IDs** it used as sources.

The assistant can report these types of deviation:

| Deviation | Meaning |
| --- | --- |
| Unit | The documents use different units, for example cases against each. |
| Pack size | The same unit holds a different amount, for example a 40 lb case on the order and a 50 lb case on the delivery. |
| Quantity | The quantity differs after conversion, outside the tolerance. |
| Price per unit | The price per base unit differs outside the tolerance. A different price per case with the same price per base unit is **not** a price deviation. |
| Amount | The total differs although quantity and price per unit agree. |
| Factor conflict | The factor stored for the item contradicts the standard table, for example a UK gallon against the US gallon. Nothing is compared with this factor, and the assistant says so. |

Where DocBits has them, the answer also contains:

* the **match reason** that DocBits logged for the line in the purchase order match, or "not logged" if there is none,
* the **delivery history** of the supplier for the item, so that a change of pack size becomes visible.

## How to ask

1. Open **Company Brain** → **Chat**.
2. Choose the agent **Smart Reasoning** below the input field. See [Choose the right agent](choose-the-right-agent.md).
3. Ask about one invoice and give the **invoice number**, the **file name** or the **document ID**.

Examples of questions:

* "Why do the quantities of invoice FB-INV-1001B not agree?"
* "Why does invoice FB-INV-1002 not match the goods receipt?"
* "Invoice FB-INV-1007B failed. Did the supplier change the carton size compared with earlier deliveries?"
* "Why was the price on invoice FB-INV-1008 flagged?"

The assistant needs **one invoice**. If several invoices fit your information, it lists them and asks which one you mean. A question about many invoices at once is not answered by this function. See [Limits](#limits).

## How to read the answer

<figure><img src="../../.gitbook/assets/ka-uom-reconcile-en.png" alt="Chat answer about an invoice whose quantities do not agree with the purchase order: a table of purchase order, invoice, goods receipt and bill of lading with quantity and base quantity, and the explanation that the pack size differs: 40 lb per case on the order, 50 lb per case on the bill of lading"><figcaption><p>A real answer: the same 4,000 lb, but a 40 lb case on the order and a 50 lb case on the delivery.</p></figcaption></figure>

An answer has the same building blocks every time. The wording differs from case to case.

* **Documents per line.** Quantity, unit, price per unit and total of each document, with the document ID.
* **Base unit and factor.** Each quantity is shown converted to the base unit. The assistant names the factor and its source (see [Where the factor comes from](#where-the-factor-comes-from)).
* **Deviation type.** One or more of the types in the table above, or no deviation.
* **Tolerance.** The value, whether it is a percentage or an absolute value, and where it comes from.
* **Verdict.** For each line: no deviation, within tolerance (only the units differ, or the rest is rounding), deviation, or not verifiable.
* **Sources.** The IDs of the documents the assistant used.

### Where the factor comes from

| Source | Meaning |
| --- | --- |
| Item master | The base unit and factor stored for the item on the purchase order line. |
| Bill of lading | Derived from the bill of lading, for example net quantity per piece. The assistant marks it as **derived**. |
| Goods receipt | Derived from the goods receipt. The assistant marks it as **derived**. |
| Standard conversion | A fixed table for weight (lb, kg, oz, g) and volume (gal, l, ml). |

The order in which the assistant trusts the sources:

* For the **purchase order line**: item master, then the standard table, then the delivery.
* For **invoice, goods receipt and bill of lading**: bill of lading, then item master, then the standard table.

A factor that was derived **only from the goods receipt** cannot confirm that same goods receipt. The assistant then says **"not verifiable"** for this comparison and does not call it correct. If no factor is known at all, you see **"factor not determinable"**. The assistant never guesses a factor.

### Tolerance

The assistant reads the tolerances from DocBits, the same way the purchase order match does:

* **Quantity and unit price:** the tolerance of the item, otherwise the setting of the document type **INVOICE**. The document type setting counts only if the tolerance is activated there.
* **Total:** the total tolerance of the document type INVOICE, otherwise the rounding settings of the organization.

If your organization has configured none of these, the assistant uses a **standard** of 0.1 percent for quantity and unit price and 2.00 for the total, and marks it as **"Standard"** in the answer. The answer names the value, its unit and its source.

## Examples

The values come from invented demo documents. All amounts are in USD.

### Example 1: pack size, 40 lb case against 50 lb case

Invoice FB-INV-1001B: 80 cases (CS) at 97.50. Purchase order FB-PO-1001B: 100 CS at 78.00. The item master says 1 CS = 40 lb. The supplier shipped 50 lb cases.

| Document | Quantity | Price per unit | Total | Factor | Base quantity |
| --- | ---: | ---: | ---: | --- | ---: |
| Invoice FB-INV-1001B | 80 CS | 97.50 | 7,800.00 | 50 lb per CS, bill of lading (derived) | 4,000 lb |
| Purchase order FB-PO-1001B | 100 CS | 78.00 | 7,800.00 | 40 lb per CS, item master | 4,000 lb |
| Goods receipt FB-GR-1001B | 4,000 lb | | | base unit | 4,000 lb |
| Bill of lading FB-BOL-1001B | 80 cases, net 4,000 lb | | | | 4,000 lb |

* Deviation types: **Unit** and **Pack size** ("40 lb in the item master, 50 lb according to the bill of lading").
* The price per lb is 1.95 on the invoice and on the order. This is **no price deviation**.
* The assistant also shows what the item master factor would give: 80 x 40 lb = 3,200 lb.
* Verdict: **deviation** (pack size).

### Example 2: cases against each, factor only from the goods receipt

Invoice FB-INV-1002: 50 CS at 42.00, total 2,100.00. The goods receipt FB-GR-1002 books 300 each (EA). The bill of lading names 50 cases. No factor is stored in the item master.

* The assistant derives 1 CS = 6 EA from the delivery and marks it as **derived**: 50 CS = 300 EA, 42.00 per CS = 7.00 per EA.
* Deviation type: **Unit**.
* Because the factor comes only from the goods receipt, it cannot confirm the goods receipt. The verdict is **not verifiable**.
* An administrator can maintain base unit and factor in the item master, so that the factor does not have to be derived from the delivery. See [Set up unit of measure reconcile](uom-reconcile-setup.md).

### Example 3: kilogram against pound, rounding

Invoice FB-INV-1003: 1,200 kg at 5.80, total 6,960.00. Purchase order FB-PO-1003: 2,646 lb at 2.63, total 6,958.98. Goods receipt FB-GR-1003: 2,645 lb.

* Source of the factor: **standard conversion** (not derived). 1,200 kg = 2,645.55 lb.
* Price per lb: 2.63 on the invoice (5.80 per kg) and 2.63 on the order.
* The total differs by 1.02. With the standard tolerance of 2.00 this is within tolerance.
* Deviation type: **Unit**. Verdict: **within tolerance**. The quantity comparisons are all within the tolerance as well.

### Example 4: the supplier changed the pack size

Invoice FB-INV-1007B: 120 cartons (CTN) at 60.00. Purchase order: 100 CTN at 72.00, item master 1 CTN = 30 lb. Goods receipt FB-GR-1007B: 3,000 lb. An earlier delivery of the same supplier, FB-GR-1007A, had 30 lb cartons.

* The price per lb is 2.40 on the invoice and on the order.
* Deviation types: **Unit** and **Pack size**.
* From the delivery history the assistant adds: "earlier delivery FB-GR-1007A: 1 CTN = 30 lb, now 25 lb".
* Verdict: **deviation** (pack size). The weight and the price per lb are the same; only the carton size changed.

## What "not logged" and "not verifiable" mean

* **not logged:** DocBits has no entry for the reason of the purchase order match for this line. The assistant does not guess a reason.
* **not verifiable:** a document could not be converted or compared, for example because the factor comes only from the same goods receipt, the currency differs or a factor is missing. It does **not** mean that the line is fine.

## Why "no invoice found" appears

You see only invoices of **your own view**. If your user works in a sub-organization, invoices of other sub-organizations are **not found**. The assistant then answers that it found no invoice and does not say whether the invoice exists elsewhere. If you expect the invoice to exist, check the invoice number and ask your administrator which organization you are working in.

## Limits

* **Reading, not changing.** The assistant explains. It does not change conversion factors, units or documents. A suggestion for a correction is not part of this function.
* **One invoice per question.** The function works for invoices. For other document types it does not find a starting point.
* **At most 50 invoice lines and 5 purchase orders per question.** If an invoice has more, the answer says so ("gaps") and compares only the first ones.
* **Partial deliveries, partial invoices and credit notes are not rated as a deviation.** A quantity below the order or the delivery is not reported as a deviation. Lines with a negative quantity or amount (credit note, reversal) are not compared.
* **Currency.** The currency of the invoice is compared with that of the purchase order. If it differs or is unknown, price and total are **not comparable**.
* **No guessing of numbers.** A number that can be read two ways, such as "12,500", is not compared.
* **Data must exist in DocBits.** Purchase order, goods receipt and bill of lading must be available in DocBits, for example through the ERP synchronization. If a document is missing, the answer shows it as a gap.

## Messages you may see

| Message | What it means | What to do |
| --- | --- | --- |
| no invoice found | No invoice with this number, file name or ID exists in your view, or it belongs to another sub-organization. | Check the number or ID. Ask your administrator in which organization you are working. |
| several invoices match | More than one invoice fits your information. | Say which one you mean, for example with the document ID. |
| factor not determinable | No conversion factor is known for a unit. | Ask your administrator to maintain base unit and factor in the item master. |
| not verifiable | The comparison cannot be made reliably. | Read the reason in the answer, for example "factor derived from the same goods receipt". |
| not logged | DocBits has no logged match reason for this line. | None needed. |
| Standard (tolerance) | No tolerance of your organization was found; the standard values apply. | Ask your administrator whether a tolerance should be configured. |

See also: [Tasks and where to find them](tasks-and-where-to-find-them.md), [Choose the right agent](choose-the-right-agent.md), [Have invoice processing times explained in the chat](invoice-processing-times.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

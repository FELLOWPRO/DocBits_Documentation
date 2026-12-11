# Set up unit of measure reconcile

With **Unit of measure reconcile** Company Brain can explain, for a single invoice, why quantity, unit or price do not agree with the purchase order, the goods receipt or the bill of lading. It compares the four documents line by line, converts them to a base unit and names the conversion factor with its source. This page is for **administrators**. Your users find the question examples under [Have unit of measure differences explained in the chat](uom-reconcile.md).

The function is a switch **per organization** and **off by default**. It only reads; it changes no documents, units or factors.

{% hint style="info" %}
How the function behaves with your documents and in your environment is not covered by this page. The examples on the user page are invented demo documents whose values were recalculated in the automated tests of the function.
{% endhint %}

## Switch it on

1. Open **Company Brain** → **Settings** and choose the **Organisation** tab. Only administrators see this tab.
2. Scroll to **Functions**.
3. Switch on **Unit of measure reconcile**.

The setting applies to the whole organization. In the German interface the switch is called **Mengeneinheiten-Abgleich**.

## Prerequisites

The assistant can only compare what exists in DocBits.

* **Invoice.** The invoice is in DocBits with its extracted line table (item number, quantity, unit, unit price, net amount).
* **Purchase order.** The purchase order is available in DocBits, for example through the ERP synchronization or an import. The invoice must name the purchase order number, or the ERP invoice must carry it.
* **Goods receipt and bill of lading.** Goods receipts and bill of lading data are available in DocBits, for example through the ERP synchronization or an import. Without a goods receipt the assistant shows a gap and works with the base unit of the item master, if there is one.
* **Item master with base unit and factor.** The purchase order line carries the base unit and the conversion factor of the item. This is the most trusted source of a factor. Without it the assistant derives a factor from the delivery or uses the standard table for weight and volume.
* **Tolerances in the document type INVOICE.** If you want your own tolerances for quantity and unit price, configure them in the PO match settings of the document type **INVOICE** and activate the tolerance there. Without a configured tolerance the standard applies.

## What to check before and after switching it on

1. **Master data quality.** A missing factor leads to **"factor not determinable"**, and a factor that is derived only from the goods receipt leads to **"not verifiable"**. Check the base unit and the factor for the items your users ask about. A factor that contradicts the standard table (for example 1 gal = 4.54609 l) is reported as a **factor conflict**, and nothing is compared with it.
2. **Tolerances.** Check which tolerances apply in your organization. The assistant reads them like the purchase order match: tolerance of the item, then the setting of the document type INVOICE (only if the tolerance is activated there), and for the total the total tolerance of the document type or the rounding settings. If none of these is configured, the **standard** of 0.1 percent for quantity and unit price and 2.00 for the total applies. The answer marks it as **"Standard"**.
3. **Test with one known invoice.** Ask in **Chat** with the agent **Smart Reasoning** about an invoice whose purchase order, goods receipt and bill of lading you know. Compare quantity, unit, factor and its source with the documents in DocBits.
4. **Test a matching invoice.** An invoice without differences must show no deviation.
5. **Test as a user of another sub-organization.** The invoice must not be found.

## Who sees which invoices

The function follows the **sub-organization view of the user who asks**. Invoices of other sub-organizations are not found: the assistant answers that it found no invoice and gives no hint whether the invoice exists. Purchase orders, goods receipts and bills of lading are read within the organization and the sub-organization of the invoice. A user who reports "no invoice found" for an invoice that exists is therefore often working in a different sub-organization.

## Data protection

* The assistant works with the data of **your organization** and only for the invoices that the asking user may see.
* The function **only reads**. It writes nothing to DocBits or to your ERP.
* Text from documents is reduced to **codes**, for example item numbers, units and document numbers. Free text such as descriptions, notes and names is not passed on.
* The answer names document IDs as sources. Whoever sees the answer sees these IDs.

## Limits of this stage

* **One invoice per question.** An evaluation across many invoices does not exist.
* **Invoices only.** For other document types, for example delivery notes, the function does not find a starting point.
* **At most 50 invoice lines and 5 purchase orders per question.** The answer shows what was left out ("gaps").
* **Partial deliveries, partial invoices and credit notes** are not rated as a deviation. Lines with a negative quantity or amount are not compared.
* **Currency.** If the currency of the invoice differs from that of the purchase order or is unknown, price and total are not comparable.
* **Ambiguous numbers** such as "12,500" are not guessed and not compared.
* **No maintenance of factors.** The function does not change factors, units or tolerances. Suggestions for corrections are not part of this function.
* **The match reason** comes from the purchase order match log. If DocBits logged nothing for a line, the answer says "not logged".

See also: [Have unit of measure differences explained in the chat](uom-reconcile.md), [Tasks and where to find them](tasks-and-where-to-find-them.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).

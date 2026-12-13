# Auto check for PO updates

Purchase orders change in your ERP after DocBits has loaded them: lines are added, quantities or prices are adjusted, or other invoices consume part of the order. **Auto check for PO updates** makes sure that people matching an invoice work with the current purchase order data and not with an outdated copy.

## Where to find it

**Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card, open the **Purchase Order** section and switch on **Auto check for PO updates**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Auto check for PO updates toggle switched on, with an arrow pointing at it"><figcaption><p>The <strong>Auto check for PO updates</strong> switch in the Purchase Order section.</p></figcaption></figure></div>

## What happens when it is on

Each time a user opens the **Purchase Order Matching** screen for a document, DocBits compares the purchase order data stored on the document with the current purchase order data. A purchase order counts as **updated** when:

* the number of lines differs, or
* a line has been changed since it was loaded, or its calculated unit price is different.

The consumed quantity of lines (how much of each line is already matched by other documents) is refreshed silently and does not count as an update.

For an updated purchase order, an **info icon** appears next to the refresh icon beside the purchase order number. The icon tells the user that the purchase order should be refreshed before decisions are made.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Purchase order number with an arrow pointing at the info icon next to the refresh icon"><figcaption><p>The info icon next to the refresh icon marks an updated purchase order.</p></figcaption></figure></div>

To load the current data, click the **refresh icon** next to the purchase order number.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Purchase order number with an arrow pointing at the refresh icon"><figcaption><p>Click the refresh icon to load the current purchase order data.</p></figcaption></figure></div>

## Refresh automatically

When **Auto check for PO updates** is on, a second switch, **Auto update PO data**, appears below it. With **Auto update PO data** on, DocBits refreshes updated purchase orders by itself and runs the automatic purchase order match again, so users do not have to click the refresh icon. While a purchase order is waiting to be refreshed, automatic export of the document is held back.

## When to use it

* Turn it on if purchase orders in your ERP change frequently between invoice receipt and matching.
* Leave it off if purchase orders are stable. The check adds a lookup of the current purchase order data each time the matching screen is opened.

{% hint style="warning" %}
A refresh replaces the purchase order data on the document with the current data from the ERP. Check the matching result after a refresh, especially when **Auto update PO data** is on.
{% endhint %}

**Related guides** · [Purchase Order Matching Rules](purchase-order-matching-rules.md) · [Make tolerance and PO reference direction explicit](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

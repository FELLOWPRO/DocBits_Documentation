# Export not matched PO lines

By default, only purchase order lines that are matched to a line of the document are exported. Switch on **Export Not Matched PO Lines** when the export has to contain **all** lines of the purchase order, including lines the supplier did not confirm or invoice. The option does not create additional matches. Switching it on means that unmatched lines are sent to the Infor ERP / SAP export as well, so check the receiving process before you enable it.

## Where to find it

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card, open the **Purchase Order** section and switch on **Export Not Matched PO Lines**.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="Export not matched PO lines setting shown as a switch in the off position with an arrow pointing to it"><figcaption><p>The <strong>Export Not Matched PO Lines</strong> switch (shown off).</p></figcaption></figure>

## How it works

* **When disabled**, only purchase order lines that are matched with a line of the document are exported.
* **When enabled**, all purchase order lines are exported, even if they are not matched.

## Example

A purchase order has three lines, but the supplier sends an order confirmation with only one line, and you match that line to a purchase order line. The remaining two purchase order lines are:

* **excluded from the export** if the setting is disabled,
* **included in the export** if the setting is enabled.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-en-light-20261029.png" alt="Understand export scope with three purchase order lines"></picture><figcaption><p>The export scope with three purchase order lines, one of them matched.</p></figcaption></figure>

**Related guides** · [Purchase Order Matching Rules](purchase-order-matching-rules.md) · [Make tolerance and PO reference direction explicit](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

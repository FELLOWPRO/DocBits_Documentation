# Enable purchase order matching

## Overview

The **Purchase Order** setting enables the [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching.md) section, which becomes accessible after document validation.

{% hint style="warning" %}
For the **Invoice** document type, all of the following must be true before the matching section is available:

* The **Purchase Order** setting is enabled (as described on this page).
* The invoice is of type **Purchase Invoice**.
* An **Extracted Table** is present.
{% endhint %}

## Activation Steps <a href="#activation-steps" id="activation-steps"></a>

1. Go to **Settings → Document Processing → Document Types**.
2. Find the card of the document type and click its gear icon (**More Settings**).
3. Open the **Purchase Order** section and switch on **Purchase Order**.

<figure><img src="../../../../../../.gitbook/assets/po-settings-purchase-order-en-20261031.png" alt="More Settings of the Invoice document type with the Purchase Order section open"><figcaption>The <strong>Purchase Order</strong> section in <strong>More Settings</strong>. The first switch enables purchase order matching for the document type; the switches below it refine the matching.</figcaption></figure>

## **Functionality**

Once activated, the [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching.md) section becomes available after document validation.

### Which quantity is matched

Which quantity from the purchase order the match compares against depends on **PO match server side**. With this option off, DocBits matches with its built-in matcher. With it on, the matching runs with the matching rules of the document type.

* **PO match server side off** — a **Match quantity** dropdown sits next to the **Purchase Order** switch. Choose **Quantity**, **Received Quantity** or **Received Delivery Open Quantity**. DocBits matches with its built-in matcher and compares the selected quantity.
* **PO match server side on** — the matching runs with the rule set of the document type, and **Match quantity** is part of those rules. The header row of the section then shows the **Configure PO matching rules** link, which opens the rules. See [Purchase Order Matching Rules](purchase-order-matching-rules.md).

### Matchable PO lines only

The switch **Matchable PO lines only** loads only the purchase order lines that can still be matched. Users can show all lines on the PO matching screen. It appears when **Purchase Order** and **PO match server side** are on. It has no effect while **Export non-matched PO lines** or **Allow pre-payment before goods receipt** is on, because those need every purchase order line; the settings page shows a note in that case.

### Pre-payment before goods receipt

Some invoices arrive before the goods. To match such an invoice against the ordered quantity instead of the received one, switch on **Allow pre-payment before goods receipt** in the same section.

The switch appears only when all three apply:

* the document type is **Invoice**,
* **Purchase Order** is switched on,
* and the matched quantity is **Received Quantity**.

Change the matched quantity to another value and the switch disappears from the settings. On the [PO matching screen](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching.md), **Match as pre-payment** then appears below **Use Lines Net Amount for Matched Total**, with the hint *Match on ordered quantity instead of received quantity*. The switch is greyed out with a note when the supplier may not be invoiced before the goods receipt in the ERP.

While the switch is on, the screen reads the ordered quantity, not the received one, for manual links and for the matched total. The choice is stored on the document and **Auto Match** runs again; if that match fails, the choice returns to its previous value.

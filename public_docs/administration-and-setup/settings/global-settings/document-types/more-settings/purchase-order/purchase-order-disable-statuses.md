# Purchase order disable statuses

## **Overview**

The **PO disable statuses** setting specifies which purchase order (PO) line statuses are excluded from matching. A line with a disabled status is shown with strikethrough in the matching screen and cannot be dragged into a match. Use it to keep invoices from being matched to lines that your process treats as closed, for example canceled or deleted lines.

The selection is made per document type. By default no status is selected, so every line can be matched.

## **Activation Steps**

1. Open **Settings → Document Processing → Document Types**.
2. Find the document type you want to configure. The example below uses **Invoice**. Open its gear button (**More settings**).

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-invoice-card-native-en-20261102.png" alt="Invoice document-type card with the More settings gear"><figcaption><p>The Invoice card and its More settings gear.</p></figcaption></figure>

3. Open the **Purchase Order** accordion and locate **PO disable statuses**.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-field-native-en-20261102.png" alt="PO disable statuses field with its dropdown arrow and Apply button"><figcaption><p>The PO disable statuses field and its Apply button. No status is selected by default.</p></figcaption></figure>

### **How to Identify a Disabled Purchase Order**

In the [Purchase Order Matching Screen](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching.md), a line whose status is disabled is marked with strikethrough and cannot be dragged into a match. If a line cannot be matched, compare its status with the disabled-status list of the document type.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Canceled purchase order line shown with strikethrough"><figcaption><p>A purchase order line with the status Canceled is shown with strikethrough and cannot be matched. Identifiers and numbers are hidden.</p></figcaption></figure>

### **How to set it up**

1. Click the **PO disable statuses** field to open the available statuses.
2. Select the checkboxes for the statuses your process excludes from matching. Clear a checkbox to remove that status from the selection.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-options-native-en-20261102.png" alt="PO disable statuses dropdown with all eleven status checkboxes and the Apply button"><figcaption><p>The available statuses with a checkbox each, and the Apply button.</p></figcaption></figure>

3. Click **Apply** to save the selection for this document type. Opening the dropdown alone does not save a change.

**Available statuses**

These are the statuses of the purchase order line as delivered by your ERP. Typically, the statuses that mean the order can no longer be invoiced, such as Canceled, Deleted or Closed, are disabled. Statuses such as Open or Partially Received are normally left enabled, because invoices are matched against them.

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed

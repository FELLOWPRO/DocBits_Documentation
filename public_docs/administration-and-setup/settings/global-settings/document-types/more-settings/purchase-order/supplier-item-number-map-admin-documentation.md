# Supplier Item Number Map

## Overview

The **Supplier Item Number Map** is a table of the assignments between your internal item numbers and the item numbers that a supplier uses for the same product. DocBits uses these assignments during purchase order matching, so that an invoice line that carries the supplier's item number can be matched to the purchase order line that carries your item number. As an administrator you can review the table and delete incorrect assignments.

## Where to find it

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card and scroll to the **Supplier Item Number Map** card at the end of the page, below the Purchase Order settings.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map.png" alt="The Supplier Item Number Map table"><figcaption><p>The Supplier Item Number Map in the document type settings.</p></figcaption></figure>

## The table

| Column | Meaning |
| --- | --- |
| **Supplier ID** | Identifier of the supplier. |
| **Item Number** | Your internal item number. |
| **Supplier Item Number** | The item number the supplier uses for the same product. |
| **Action** | Delete the assignment (trash can icon). |

Use the search field above the table (**Search by column**) to find an entry by supplier ID, item number or supplier item number.

## Delete an incorrect assignment

1. Find the entry with the search field.
2. Click the trash can icon in the **Action** column.
3. Confirm the prompt.

The table cannot be edited in place. Delete an assignment when it is wrong, because an incorrect assignment can lead to lines being matched to the wrong item. Review the table after a supplier changes its item numbering.

{% hint style="warning" %}
Deleting an entry cannot be undone from this table. Check the supplier ID and both item numbers before you confirm.
{% endhint %}

**Related guides** · [Purchase Order Matching Rules](purchase-order-matching-rules.md) · [Make tolerance and PO reference direction explicit](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

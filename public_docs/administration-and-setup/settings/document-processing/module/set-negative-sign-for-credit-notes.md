# Set Negative Sign for Credit Notes

### Overview

The **Set Negative Sign for Credit Notes** setting makes sure that **credit notes** are stored with **negative amounts**. A credit note reverses or refunds part of an invoice, so in accounting its values should reduce the totals — that is, they should be negative. When this setting is on, DocBits applies that negative sign for you automatically.

If the setting was never saved for your organisation, DocBits processing treats it as **on**. The switch on the page can still be shown as off until you set it yourself. If the sign handling matters for your accounting, set the switch explicitly.

### What Does It Do?

When a document is recognized as a **credit note**, DocBits automatically turns its amounts into negative values during processing. This affects the monetary fields, including the net amounts, tax amounts and totals (e.g. net amount, tax amount, total tax amount, total net amount and total amount).

* **Enabled** — When the invoice type of a document is **credit note**, its amounts are made negative (for example, `150.00` becomes `-150.00`). When the invoice type is changed back to **invoice**, DocBits restores positive amounts, so a wrongly classified document does not keep stale minus signs.
* **Disabled** — Amounts are kept exactly as they were read from the document, without any sign change.

{% hint style="info" %}
The rule applies to documents of the document type Invoice and depends on the value of the invoice type field (value **credit note** or **invoice**). Documents without a recognised invoice type are left unchanged.
{% endhint %}

### Benefits

* **Correct bookkeeping**: Credit notes reduce balances, so negative values are what your accounting and ERP systems expect.
* **No manual editing**: Your team doesn’t have to flip the sign by hand on every credit note.
* **Consistency**: Every credit note is handled the same way across your organization.

### How to Use

1. Go to **Settings**.
2. Select **Document Processing**.
3. Select **Module** and open **Document Integration**.
4. Open the **Document Type** section.
5. Find **Set Negative Sign for Credit Notes** and switch the toggle on or off.

### When to Use This Feature

* **Keep it enabled** if your accounting or ERP system expects credit notes to arrive with negative amounts. Risk: the setting changes the booked amounts, so check the invoice type of your documents before you change it.
* **Disable it** only if your downstream system already handles the sign itself, or expects credit note amounts to stay positive.

## Wrong document type?

This setting depends on correct credit note classification. If an eDoc is stored as Invoice, first check the transformation, Extraction Paths and later scripts. Follow the [classification troubleshooting guide](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) before changing signs or restarting existing documents.

# More Settings

## Overview

**More Settings** holds the options that belong to one document type, for example the Invoice. A setting that you switch on here applies only to that document type. The page is made of collapsible cards, one per topic. Open a card to see its settings.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207.png" alt="The More Settings page of the Invoice document type with eleven collapsed cards: Purchase Order, Manage Layouts, Custom Validation Rules, Transformation Rules, Approval & Rejection, Vertex Tax Verification, E-Invoice Validation, Table Extraction, Total Amount Validation, Export Settings and Duplicate Detection"><figcaption><p>The cards of the More Settings page for the Invoice, all collapsed.</p></figcaption></figure>

## How to Access

1. Navigate to **Settings** → **Document Processing** → **Document Types**.
2. On the card of the document type, select the **gear icon** (**More Settings**).

The breadcrumb at the top of the page shows the path to **More Settings**. Which cards you see depends on the document type: **Vertex Tax Verification** and **E-Invoice Validation** appear for the Invoice only, **Total Amount Validation** for Invoice, Order Confirmation, Credit Note and Customer Orders, and the extra switches of **Duplicate Detection** for the Invoice only. The links **Manage Validation Rules** and **Manage Transformation Rules** appear only while the respective switch is on. The Settings Assistant on the right of the page explains the settings of the open card.

| Card                                                                                          | What you set there                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| [Purchase Order](./#purchase-order)                                                           | PO matching, tolerances, export of PO lines, supplier item numbers |
| [Manage Layouts](./#manage-layouts-custom-validation-rules-and-transformation-rules)          | Switch for the Manage Layouts overview                             |
| [Custom Validation Rules](./#manage-layouts-custom-validation-rules-and-transformation-rules) | Your own validation rules for this document type                   |
| [Transformation Rules](./#manage-layouts-custom-validation-rules-and-transformation-rules)    | Rules that read a value, change it in steps and write it back      |
| [Approval & Rejection](./#approval-and-rejection)                                             | Approval workflow and the in-review and reject forms               |
| [Vertex Tax Verification](vertex-tax-verification.md)                                         | Design the form for the Vertex tax verification                    |
| [E-Invoice Validation](./#e-invoice-validation)                                               | Validation of XRechnung, ZUGFeRD and Factur-X invoices             |
| [Table Extraction](./#table-extraction)                                                       | Skip the validation of extracted tables                            |
| [Total Amount Validation](total-amount-validation.md)                                         | Tolerance for the check of the total amount                        |
| [Export Settings](./#export-settings)                                                         | Several export configurations, PDF format, alternate export        |
| [Duplicate Detection](./#duplicate-detection)                                                 | Detect and block duplicate documents                               |

## Purchase Order

The **Purchase Order** card (**PO Matching & Validation**) controls how documents of this type are matched with purchase orders.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207.png" alt="The opened Purchase Order card with the switches Purchase Order, PO match server side with Configure PO Matching Rules, PO table in layout builder, Auto check for PO updates, Matchable PO lines only, Allow pre-payment before goods receipt and the tolerance settings below"><figcaption><p>The Purchase Order card with its options.</p></figcaption></figure>

* [**Purchase Order**](purchase-order/purchase-order.md): Toggles whether the document is processed in the Purchase Order Matching screen. You can also specify which quantity the matching is based on.
* [**PO match server side**](purchase-order/purchase-order-matching-rules.md): Matches with the configurable rule set. **Configure PO Matching Rules** opens the [rules page](purchase-order/purchase-order-matching-rules.md).
* [**PO table in layout builder**](purchase-order/po-table-in-layout-builder.md): Enables the inclusion of purchase order tables in the layout builder for customized document layouts.
* [**Auto check for PO updates**](purchase-order/auto-check-for-po-updates.md): Shows a visual indicator in the Purchase Order Matching screen when a purchase order has been updated, prompting users to refresh.
* **Auto update PO data**: Updates the PO data automatically when new data is available. This switch belongs to **Auto check for PO updates**.
* [**Consumed PO line status**](purchase-order/consumed-po-line-status.md): Applies color coding to purchase order lines in the matching screen.
* [**Calculate PO unit price**](purchase-order/calculate-po-unit-price.md): Calculates the PO unit price using the net amount and quantity, instead of extracting it.
* [**Matchable PO lines only**](purchase-order/purchase-order.md): Loads only the purchase order lines that can still be matched. Users can show all lines on the PO matching screen. The switch appears when **Purchase Order** and **PO match server side** are on, and it has no effect while **Export non-matched PO lines** or **Allow pre-payment before goods receipt** is on, because those need every purchase order line.
* [**Allow pre-payment before goods receipt**](purchase-order/purchase-order.md#pre-payment-before-goods-receipt): Matches an invoice against the ordered quantity instead of the received quantity. It appears only for the Invoice, with **Purchase Order** on and the matched quantity **Received Quantity**.
* [**Export quantity in base unit of measure**](purchase-order/export-quantity-in-base-unit-of-measure.md): Converts the exported quantity and unit price of matched lines to the base unit of measure of the purchase order line.
* [**Export not matched PO lines**](purchase-order/export-not-matched-po-lines.md): When off, only matched lines are exported. When on, all purchase order lines are exported, even if they are not matched.
* **Ignore Already Matched Lines**: Skips lines that have already been matched during a new matching process.
* [**Update Document Purchase Order Status**](purchase-order/update-document-purchase-order-status.md): Updates the PO Status column on the dashboard whenever the status of the purchase order changes.
* [**Allow Auto Export For Non Matchable PO Lines**, **Auto Match & Export visible to** and **Use Lines Net Amount for Matched Total visible to**](purchase-order/auto-match-and-export-options.md): Decide who sees the Auto Match & Export shortcuts and which documents may export automatically.

### See the matching rules as a diagram

DocBits can draw the active PO matching rule set as a flow chart, so you can see in which order the rules are tried and where matching stops. Switch **PO match server side** on, click **Configure PO Matching Rules** and then **Rule set as a diagram**. The chart, its stages and a worked example are described on the [Purchase Order Matching Rules](purchase-order/purchase-order-matching-rules.md#rule-set-as-a-diagram) page. For the path that a single document took, see [PO matching diagnosis](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### PO Tolerance Setting

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="The PO Tolerance Setting block with quantity and unit price tolerance"><figcaption><p>Tolerance for quantity and unit price.</p></figcaption></figure>

[**PO Tolerance Setting**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) is a switch. When it is on, you can set tolerance levels for quantity and unit price, so that minor discrepancies are not flagged as mismatches. For each value you choose the amount and the unit, either an absolute **Value** or a percentage (**%**). A percentage must be between 1 and 100. The block also contains [**Additional PO Tolerance Setting**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#setting-to-configure-additional-purchase-order-tolerance-settings) for freight, charges and taxes, and [**PO disable statuses**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
When the switch **PO Tolerance Setting** is on, the unit price and quantity tolerances come from these document type settings and not from the rule set. The rule diagram on the [PO matching rules page](purchase-order/purchase-order-matching-rules.md) shows a note when this is the case.
{% endhint %}

### Supplier Item Number Map

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map.png" alt="The Supplier Item Number Map table"><figcaption><p>The Supplier Item Number Map.</p></figcaption></figure>

The [**Supplier Item Number Map**](purchase-order/supplier-item-number-map-admin-documentation.md) maps supplier item numbers to your internal item numbers, so that lines match even when the supplier uses its own numbers. Search by column to find an entry.

## Manage Layouts, Custom Validation Rules and Transformation Rules

Three cards sit directly below the Purchase Order card:

* **Manage Layouts** switches the Manage Layouts overview on for this document type. See the [Layout Manager](../layout-manager/).
* **Custom Validation Rules** switches your own validation rules on. **Manage Validation Rules** opens them. See [Custom Validation Rules](../custom-validation-rules.md).
* **Transformation Rules** switches the transformation rules on. **Manage Transformation Rules** opens them. See [Transformation Rules](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles.png" alt="The Manage Layouts, Custom Validation Rules and Transformation Rules cards"><figcaption><p>The three cards with their switches.</p></figcaption></figure>

## Approval and Rejection

The **Approval & Rejection** card holds the approval workflow and the forms that users see while they review or reject a document.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207.png" alt="The opened Approval & Rejection card with Approve before export switched on and the options Approve before export V2, Second Approval, Approval Stamp, Approval History, Design In Review Form and Design Reject Form"><figcaption><p>The Approval & Rejection card with Approve before export switched on.</p></figcaption></figure>

* **Approve before export**: Documents must be approved before they can be exported; until then they wait for a reviewer. **Design Approval Form** opens the **Layout Builder** for the approval screen. Make sure reviewers and permissions exist before you switch it on.
* **Approve before export V2**: Activates Approval V2, which supports dynamic fields in place of static ones. It appears only while **Approve before export** is on.
* **Second Approval**: Adds an additional layer of approval.
* [**Approval Stamp**](approval/approval-stamp.md): Adds a stamp to the document when it is approved.
* [**Approval History**](approval/approval-history.md): Shows the approval history in the approval screen and in field validation.
* **Design In Review Form**: Configures the layout of the review form with the **Layout Builder**.
* **Design Reject Form**: Configures the layout of the reject form with the **Layout Builder**.

For the **Layout Builder** see the [Layout Manager](../layout-manager/).

## Vertex Tax Verification

For the Invoice document type, expand the **Vertex Tax Verification** card and use **Design Vertex Tax Verification** to open the Layout Builder for the verification form. The form defines the fields shown alongside the comparison of vendor tax and Vertex tax.

<figure><img src="../../../../../.gitbook/assets/dbdc-805-vertex-tax-verification-en-20261101.png" alt="Current English Vertex Tax Verification card for the Invoice document type with its Design link"><figcaption><p>Current English Invoice More Settings card with Design Vertex Tax Verification.</p></figcaption></figure>

The **Vertex Tax Integration** switch is in **Settings → Third-party integrations → Vertex Tax** (the **Vertex Tax Integration** card under **Settings → Module → Order & Finance** only links to it). See [Vertex Tax Verification](vertex-tax-verification.md) for integration setup, the **Before Export** or **Before Approval** trigger, tolerance settings and the verification result screen.

## E-Invoice Validation

The **E-Invoice Validation** card switches the validation of incoming e-invoices on and lets you decide whether the supplier is notified when an invoice is rejected. Use it when you receive e-invoices and want invalid ones caught on arrival; notifying the supplier is optional, so check that your suppliers should receive such messages before you switch it on. See [E-Invoice Validation](../../../document-processing/e-documents/validation-rules/).

## Table Extraction

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction.png" alt="The Table Extraction card"><figcaption><p>The Table Extraction card.</p></figcaption></figure>

* **Skip table validation**: Bypasses the standard validation of table data. With the switch on, the table is still checked, but the result is always treated as valid, so extracted table lines are never reported as invalid. DocBits does not become faster because of it. Skipping validation lowers the protection against wrongly extracted lines, so use it only for document types where the table content is checked elsewhere.

## Total Amount Validation

The **Total Amount Validation** card sets how strictly the calculated total amount of a document is compared with the extracted one: an exact match, or a tolerance as an amount or a percentage. The card is shown for the Invoice, Order Confirmation, Credit Note and Customer Orders. See [Total Amount Validation](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207.png" alt="The opened Total Amount Validation card with the switch Allow a tolerance for the total amount switched on and the fields Max. difference and Unit"><figcaption><p>The Total Amount Validation card with the tolerance switched on.</p></figcaption></figure>

## Export Settings

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207.png" alt="The opened Export Settings card with Multiple Export, Export PDF Format with the Export File Format dropdown and Alternate Export"><figcaption><p>The Export Settings card.</p></figcaption></figure>

* **Multiple Export**: Allows more than one export configuration for the document type. It is off by default; without it, a second export configuration for the same document type is refused. Use it deliberately: several configurations that export to the same ERP can create double postings.
* **Export PDF Format**: **Export File Format** sets the PDF format that is used when documents are exported, for example **Original Document**.
* [**Alternate Export**](purchase-order/alternate-export.md): Sets up an alternative export for a chosen document status. Pick the **Status** and the **Export Configuration** that runs for it, then switch the setting on.

## Duplicate Detection

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection.png" alt="The Duplicate Detection card"><figcaption><p>The Duplicate Detection card.</p></figcaption></figure>

The card contains **Duplicate Document Detection** with the fields that decide what counts as a duplicate and the interval in which documents are compared, plus the options **Duplicate Invoice Detection**, **Block Duplicate Document Export** and **Ignore Tax Free Line**. All three carry a **Recommended** label. **Ignore Tax Free Line** is on by default. See [Duplicate Detection](duplicate-document-handling.md) for how a flagged document is handled.

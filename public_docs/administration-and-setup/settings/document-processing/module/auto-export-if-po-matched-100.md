# Auto Export if PO Matched 100%

## Overview

The **Auto Export if PO matched 100%** switch decides whether the **Auto Match** on the Purchase Order matching screen may also export the invoice. It is an organization-wide switch and is off until you switch it on. The purchase order is only the comparison reference; this setting does not export the purchase order itself.

## What does it do?

With the switch **on**, opening the Purchase Order matching screen for an invoice (from the **PO** button in the validation screen or from the dashboard) starts the match automatically. When the result is a full match (or the status "no matchable PO lines") and no amount is pending, DocBits exports the invoice at once, without another click. With the switch **off**, nothing is exported by this action; the user checks the match and exports manually. The check is also enforced on the server: an export request that relies on auto match is refused while the switch is off.

The switch does **not** change automatic export during import or in a DocFlow workflow. There, the PO match result and the settings of the document type decide. For a document type, the permission **Auto Match and Export permission** (document type **More settings → Purchase Order**) is a second control for this action, so check both when an invoice is not exported as expected.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207.png" alt="The Order &amp; Finance page with the open Purchase Order card; Auto Export if PO matched 100% is the first switch."><figcaption><p><strong>Auto Export if PO matched 100%</strong> is the first switch of the Purchase Order card.</p></figcaption></figure>

{% hint style="warning" %}
When this option is on, invoices that satisfy the conditions are exported without a further manual check of the PO match. Make sure your PO matching criteria are reliable before you enable it. The setting is off unless you switch it on.
{% endhint %}

## Benefits

Fewer manual steps for invoices that fully match their PO: the match and the export happen in one action.

## How to use

1. **Enable the feature:**
   * Go to **Settings** → **Module** → **Order & Finance** → **Purchase Order** (sidebar group **Document Processing**). Only administrators can open this page.
   * Enable **Auto Export if PO matched 100%** with the switch. It is saved at once; there is no **Save** button.
2. **Monitor processing:**
   * Open the Purchase Order matching screen for an invoice and review its matching and export status.
   * If it is not exported despite a 100% match, check the export configuration of the document type, the **Auto Match and Export permission** and pending tasks.
3. **Review the configuration:**
   * Check that PO matching criteria and export settings reflect the intended workflow.
   * Review exported invoices and exceptions regularly.

## When to use this feature

Use it for high volumes of routine purchases where quantities and prices are consistent, for example recurring deliveries from the same suppliers, and where fully matched invoices should be exported without a further check. The switch is meant for a finance administrator who trusts the PO matching rules.

**Related guides** · [Module](README.md)

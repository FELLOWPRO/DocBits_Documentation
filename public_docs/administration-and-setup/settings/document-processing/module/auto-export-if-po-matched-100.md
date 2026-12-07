# Auto Export if PO Matched 100%

## Overview

The **Auto Export if PO matched 100%** setting in the Purchase Order (PO) module controls whether a complete PO match can allow the current invoice or document to proceed toward automatic export. The purchase order is the comparison reference; this setting does not export the purchase order itself.

## What does it do?

When enabled, this option checks the current document's PO matching result. A 100% match satisfies this matching gate, but does not guarantee immediate export. Document validation, the configured export workflow, required approvals and pending tasks can still prevent or delay export. If the match is incomplete, this gate normally blocks automatic export. A separate document type attribute, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, can permit the `NO_MATCHABLE_PO_LINES` status; it is not part of the Module page and does not generally exempt other incomplete-match statuses.

{% hint style="warning" %}
When this option is on, invoices that satisfy the conditions are exported without a further manual check of the PO match. Make sure your PO matching criteria are reliable before you enable it. The setting is off unless you switch it on.
{% endhint %}

## Benefits

Fewer manual steps for invoices that fully match their PO and meet the remaining processing requirements. Timing depends on the other workflow conditions.

## How to use

1. **Enable the feature:**
   * Go to **Settings** → **Document Processing** → **Module** → **Purchase Order** (sidebar group **Document Processing**).
   * Enable **Auto Export if PO matched 100%** with the corresponding slider.
2. **Monitor processing:**
   * Review the current invoice's matching, validation and export status.
   * If it is not exported despite a 100% match, check export configuration, required approvals and pending tasks.
3. **Review the configuration:**
   * Check that PO matching criteria and export settings reflect the intended workflow.
   * Review exported invoices and exceptions regularly.

## When to use this feature

Use it for high volumes of routine purchases where quantities and prices are consistent, for example recurring deliveries from the same suppliers, and where eligible invoices should proceed automatically once all required conditions are met.

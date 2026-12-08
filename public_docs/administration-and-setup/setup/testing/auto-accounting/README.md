# Test Auto Accounting

Auto Accounting needs an enabled module, accounting master data and an invoice with usable amounts or line items. This guide separates the settings you can check before opening an invoice from the checks that require a configured LN or M3 connection.

## Check the module settings

1. Open **Settings → Module → Order & Finance** (sidebar group **Document Processing**) and expand the **Auto accounting** card. Every change on this page is saved at once.
2. Choose the **Type** for your connected system (**LN** or **M3**). Turn on **Auto accounting** only when the required master data and connection are ready.
3. When enabled, select the **Accounts** list and the dimension lists appropriate to your system. For LN, the visible fields are **Dimension Range Dropdown** and **Dimension List Name**. For M3 they are **Dimension Range Dropdown**, **General Dropdown** and **PO Account List Name**. Use **Clear accounting lines when tax data is edited** only if users should be asked to remove the existing accounting lines whenever net amount, tax code or tax country of a tax line changes.

<figure><img src="../../../../.gitbook/assets/dbdc-174-auto-accounting-off-en.png" alt="English Order and Finance module settings with Auto accounting switched off and Type set to LN"><figcaption><p>Auto accounting is off in the English Sandbox test organisation.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207.png" alt="The Auto accounting card with the switch on and Type M3, showing the lists Accounts, Dimension Range Dropdown, General Dropdown and PO Account List Name and the switch Clear accounting lines when tax data is edited."><figcaption><p>The fields shown when Auto accounting is on and the type is M3.</p></figcaption></figure>

## Test with a configured invoice

Use an invoice whose line items and accounting master data are available. Open it in the validation screen and select **Auto Accounting**. If the action is missing, check the module setting and whether this invoice is eligible. Validate the invoice before navigating; the application saves and validates when the action is selected.

On the accounting screen, verify the following with your own LN or M3 data:

1. Run **Validate Setup** where available and resolve missing account or dimension configuration before proceeding. A green result only describes the checks in your environment.
2. Check whether the invoice should be assigned by its **total** or by **individual line items**. Compare the accounting amounts with the original invoice.
3. If you split an amount, select the intended account for each split row. Enter amounts or percentages and check that the allocated values add up to the parent amount. Add or remove a row only when needed.
4. Review any **Unsettled amount** or validation warning and correct it before saving or exporting. Confirm the result in the connected system separately.

### Work with line items

Each line item on the accounting screen carries a **remove** button in its action column, so a main line item can be taken off the booking and not only the split rows beneath it. Removing a line recalculates the totals straight away — check the **Unsettled amount** afterwards and make sure it still matches the invoice.

Lines you add are numbered after the line they belong to: a line added under position 1 becomes **1.1**, the next **1.2**. The numbering tells you at a glance which split rows belong to which line item when a position is spread over several accounts.

### Clear an optional dimension

A dimension you have filled in can be set back to blank: open the dimension and use its clear control. This works for **optional** dimensions only. A dimension that is mandatory for your configuration, or one that is read-only, keeps its value and offers no clear control — fill it with the correct value instead of trying to empty it.

The Sandbox test organisation used for the screenshots above has no configured account and dimension lists or invoice line items for this flow. The accounting screen, splitting, the line-item and dimension controls described above and the export were therefore **not pictured here**. Do not use the settings screenshots as proof that accounting or export succeeded.

For system-specific setup, continue with the [LN guide](ln.md) or [M3 guide](m3.md).

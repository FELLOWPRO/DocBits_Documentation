# Validation Screen

[Video library](../../../video-library.md) · Users · 1:39 · [Chapters and subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/en.html) · [Transcript](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/en.txt)

Compare the OCR text with the original, then find the rule that flagged the field.

[Your first invoice in 15 minutes](../../../practice/first-invoice.md) · [Header Field Check: Where the Data Comes From](header-field-check.md) · [Rule Execution Logs](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Correct and save an invoice as a reviewer

Compare the original invoice with its fields and three line items, correct the invoice number, save and reload to verify the stored value. The recording uses a synthetic electronic invoice and an ordinary reviewer account. Saving this correction is separate from extraction training, approval and export.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/en.mp4" %}

[Watch with subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/en.html)

## Review and finish processing an invoice

Follow an invoice from the dashboard to handoff: compare the supplier, dates, invoice number, amounts and currency with the original and read a required-field warning. Select the invoice number directly on the document, confirm its mapping and store the extraction rule with **Save Rules**. In this example, the checked invoice is then submitted for approval. The available actions depend on your permissions and workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/en.mp4" %}

## Open and navigate the validation screen

Open a document from the dashboard. In **Field Validation**, compare the editable fields with the original document alongside them. The document type and configured layout determine which fields, tables and action buttons appear. Drag the divider to give the fields or the document more room.

Use the page controls for a multi-page document and the zoom controls to read small text. The arrows at the bottom navigate between documents; they are separate from the page controls.

### Document Origin

Check **Document Origin** before reviewing dates and amounts. It determines how DocBits interprets date and number formats; it does not translate the document or change the interface language. Choose the origin that matches the document and compare the displayed values with the original.

Changing the origin opens a confirmation dialog and restarts document processing when you continue. Review the newly extracted values when processing has finished.

## Correct a field and teach DocBits where to read it

For an invoice number that was not read correctly:

1. Select the **Invoice number** field.
2. Double-click the complete number on the original document, or select the area containing it.
3. Check the proposed field assignment and confirm it with the check mark when prompted.
4. Verify the value in the field and its highlighted source area on the document. Select the area again if the number is incomplete or belongs to another field.
5. Save the document. To retain the extraction training, also choose **Save Rules** and confirm the dialog.

<figure><img src="../../../.gitbook/assets/validation-source-selection-en-2026.png" alt="The invoice number selected on the original, with its assignment to the Invoice number field. Confirm the assignment before saving the rule."><figcaption><p>The invoice number selected on the original, with its assignment to the Invoice number field. Confirm the assignment before saving the rule.</p></figcaption></figure>

{% hint style="info" %}
Typing a replacement value corrects this document; it does not create the source-area assignment needed for this extraction training. Select the value on the original, confirm the assignment and save the rule so DocBits can reuse it for documents that it assigns to the same layout. These usually come from the same supplier. Image-based training is unavailable for documents read directly as electronic-invoice data.
{% endhint %}

### The buttons in the field-value popup

Selecting an area on the document opens a small popup with round buttons above the selection. Hover over a button to read what it does: delete the extracted value, clear it, or confirm the assignment. The tooltip appears after a short delay and uses the same wording as the accessible name of the button.

## Save, save rules and continue processing

| Action | What it does |
| --- | --- |
| **Save** — disk icon above the fields | Stores changes to the current document. It does not by itself approve or export it. |
| **Save Rules** | Stores extraction rules based on the document and its source assignments. This is separate from saving document values. |
| **Export**, approval or another configured action | Sends the document to the next configured processing step after the relevant checks. The action and resulting status depend on the workflow and your permissions. |

The video shows a workflow in which the reviewed invoice is submitted for approval. An **Export** label does not guarantee that the invoice has already arrived in the target ERP system. Check its new status on the dashboard and any reported processing errors.

## Required fields and validation messages

A red border or warning icon calls attention to a field. Read its information message to find out whether a required value is missing, extraction needs review, or a configured check failed. A visible value alone does not prove that the field is valid.

Compare supplier, invoice number, dates, amounts and currency with the original. For totals, check the relevant header values and any line items. Correct the cause described in the message before continuing.

Some messages come from a **Warning** rule. They do not go away by themselves: select **Acknowledge** below the field to confirm the value, and the message is replaced by **Acknowledged. Changing the value asks again.** If you edit the value afterwards, the warning returns and you have to acknowledge it again. A field that shows a hard error has to be corrected instead — there is no button for it.

If only warnings hold a save or an export back, the screen shows the warning text of the field in an amber notice with the button **Acknowledge**, and scrolls to that field. The same button confirms every warned field at once, like the link below a field. A real error still produces the red message **One or more fields needs validation.**

The checks depend on the document type and your organization's configuration; see [Automatic Checks](automatic-checks-on-the-validation-screen.md).

## Use the Assistant

The **Assistant** button above the fields shows open validation issues. Open it and use **Go to field** to inspect the affected field. AI questions and suggestions depend on whether the assistant is enabled for your organization and your access. If they are unavailable, read the notice in the panel. Suggestions change the form; review them and save the document to retain the changes.

## Select master data with a lookup

Fields with a configured lookup can search supplier, purchase-order or other master data. Open the lookup control, narrow the results and select the correct record. A selection can populate several related fields, so review those values too. These values come from master data and may differ from the printed wording. See [Fuzzy Data](fuzzy-data.md).

### Read-only fields

A read-only field does not offer the lookup control. Read-only can come from a locked document, your field permissions, or the field configuration itself. Such a field keeps the value that a rule or the layout writes to it, so check that value instead of looking it up again.

## Table validation screen: review line items in the extracted table <a id="review-line-items"></a>

The table validation screen is the table area of the validation screen. It shows the line items that DocBits read from the document. Compare rows, descriptions, quantities, prices and amounts with the original.

<figure><img src="../../../.gitbook/assets/ai-table-overview-en.png" alt="Table area with the AI Extracted table tab, the Extracted table tab and four line items"><figcaption><p>The table area: the tabs above, the column headers and one row per line item.</p></figcaption></figure>

### Tabs above the table

* **AI Extracted table:** the table that the AI read. It opens first when the document has an AI table. If the tab is greyed out with the tooltip *Table AI Deactivated: A custom-trained table is in use.*, this document has no AI table: either saved rules produced the table, or the AI returned none.
* **Extracted table:** the classic table from trained table rules.
* **Purchase-order number:** the lines of a purchase order, if the layout includes the purchase-order table.

Which tabs appear depends on the enabled extraction methods and the layout. An empty or missing tab does not by itself explain an extraction problem; see [Which Extraction Path Was Used?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Correct the table with the toolbar

Click a cell to change its value. In the AI table, the **x** at the start of a row removes the row. The table icons are in the bar at the bottom of the screen; hover over an icon to read its name.

| Icon (tooltip) | Use | Available |
| --- | --- | --- |
| **Go to table extraction view** | Open table training for this document. | Always |
| **Add empty mapped columns** | Add configured columns that the AI did not fill, so you can type the values. | AI table |
| **Show non mapped columns** / **Hide non mapped columns** | Show or hide columns that are not mapped to a configured column. | Any table |
| **Block table extraction for this supplier** | Switch table extraction off for the layout of this document. This also clears its table. | Always |
| **Delete table** | Clear the table in the editor. | AI table |
| **Add new table column** | Add a custom column. | AI table, admins only |
| **Add new table row** | Add an empty row. | AI table |
| **Ignore table validation** | Ignore the table checks for this document. | Always |
| **Restore Table Column** | Bring deleted columns back. | AI table |

If table extraction is switched off for the layout, the bar shows *Table extraction is disabled* and the icon **Unblock supplier** instead of these icons.

These edits correct the current document; save it to keep them. Reusable table training, AI tags and header-field training are separate operations. See [Columns and corrections](../ai-table/columns-and-corrections.md), [AI Table Tags](../ai-table/ai-table-tags.md) and [Table Training](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). To have the AI read the table again, see [Re-extract the AI table](../ai-table/README.md#re-extract-the-ai-table).

### Symbols in the table

* **Red exclamation mark in a cell or at the start of a row:** a value or the row fails a check. Hover over it to read the message.
* **Green check mark or warning triangle in a cell:** the lookup did or did not find a matching master-data record.
* **Small symbol next to a column name in the AI table:** shows how the AI matched the column. You only see it if you have access to analytics.
* **Training applied** or **No training applied** below the AI table: tells you whether the last run used a saved training.

### What blocks approval

The table holds the document back in these cases:

* A required column is empty in a row, or a cell that needs confirmation has not been confirmed.
* A date, number or amount cannot be read as such.
* The line total does not match quantity, unit price, charges and discount.
* A filled column is not mapped while non-mapped columns are shown. Map the column or hide the non-mapped columns.

If the sum of the line totals differs from the net amount in the header, a warning can hold the document back until you select **Acknowledge**.

**Ignore table validation** lets this one document pass without the table checks. An admin can do the same for a whole document type with **Skip table validation** in the settings of the document type. Messages can still appear in the rows, and the header checks still apply. See [Table Extraction Troubleshoot](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md) for the messages and how to fix them.

Before you apply a new AI extraction, read the confirmation: existing purchase-order matches may be removed and have to be created again.

## Document viewer and collaboration tools

Hover over a toolbar icon to read its label. Some tools are available only for certain modules, document types or permissions.

| Tool | Use |
| --- | --- |
| **Magnify Glass** and zoom | Inspect small details in the original. |
| **Open image in new window** | Show the same document image in a separate window, for example on another monitor. The interface identifies this as a Chrome feature. |
| **Keyboard shortcuts** | Open the shortcut help; see [Keyboard Shortcuts](keyboard-shortcuts.md). |
| **Tasks** | Create and follow internal work assigned to a person or group. |
| **Activity Stream** | Review recorded activity on the document. |
| **Approval History** | Review approval and rejection entries when this feature is enabled. |
| **Annotation mode** | Add notes on the document when annotations are enabled. |
| **Merge / add pages** | Combine documents or add missing pages using the available merge dialog. Check the selected pages before confirming. |
| **OCR view** | Inspect text already recognized from the document. Opening this view does not start a new OCR extraction. It is unavailable for some electronic documents. |
| **Create ticket** | Prepare a support request with document context and a description of the issue. Internal tasks are handled separately. |
| **Script Logs** | Inspect messages from document scripts when the scripting module is enabled. This is a log viewer, not a script editor. |

## More options and administrator settings

For invoices, **More options → Document Flow** opens the processing flow. Depending on access and configuration, the menu can also contain document splitting, a layout-template shortcut and extraction settings for the layout of this document.

**Use E-Text if available**, **Use Structured Extraction (AI)** and **AI Model** are extraction settings for the layout that DocBits recognized for this document, not ordinary field corrections. Only authorized administrators can change them. Follow the restart confirmation when a change requires reprocessing. A layout template configures the validation form; it does not edit the invoice's printed layout. See [Supplier-Specific AI Model](supplier-specific-ai-model-for-field-and-table-extraction.md).

## If you cannot edit or continue

Read the displayed reason: the document may be locked, read-only, in another processing status or restricted by your role. Resolve validation messages and ask the responsible colleague or administrator about access or configuration. For an error that remains, use [Troubleshooting](troubleshooting/README.md) or prepare a support ticket with the document and the exact message.

For page organization, see [Split a PDF and organize its pages](../dashboard/manual-pdf-splitting.md).

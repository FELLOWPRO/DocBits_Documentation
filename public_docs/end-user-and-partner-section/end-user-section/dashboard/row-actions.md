---
description: "Reference for every row action of the dashboard: the duplicate icon and each entry of the Actions menu, with purpose, effect, visibility and risks."
---

# Row actions

The **Actions** column of the dashboard holds two things for each document: an icon that points to possible duplicates, and the three-dot **Actions** menu. This page explains every entry: what it is for, what exactly it does to the document, who sees it and what to watch out for.

Which entries you see depends on your permissions, the document status, your organization's settings and the active modules. An entry that does not apply to a document is not shown. If an entry you expect is missing, check the conditions in the table below first, then ask your administrator.

<!-- screenshots pending: scenes to capture on the new UI (synthetic data, document values hidden), file names row-actions-<entry>-20261208.png:
1. row-actions-menu: dashboard row with the orange duplicate icon and the fully opened Actions menu (administrator, status Ready for validation, workflows on, assistant on, preview file present)
2. row-actions-duplicates: duplicate panel below the table
3. row-actions-assign-to: Assign to dialog (sub-organization, User or Group, user)
4. row-actions-document-flow: Document flow page opened from the dashboard
5. row-actions-restart-with-pages: Restart with pages dialog, both modes (All pages and from 1 to N)
6. row-actions-restart-workflows: confirmation dialog and result message
7. row-actions-delete: delete confirmation
8. row-actions-document-logs: Document Logs popup
9. row-actions-workflow-logs: Workflow Logs side panel (existing image workflow-logs-panel-20261207.png)
10. row-actions-rule-execution-logs: Rule Execution Logs dialog (existing image rule-execution-logs-dashboard-dialog-20261207.png)
11. row-actions-analyze: Analyze panel next to the table
12. row-actions-download: Download entries incl. ZUGFeRD, Peppol, annotated and Download preview files for an e-invoice
Repeat for the localized branches after the English page is merged. -->

## All entries at a glance

| Entry | What it does | Shown when |
| --- | --- | --- |
| Duplicate icon (orange) | Opens the duplicate panel to compare related documents. Changes nothing. | The document has possible duplicates. |
| **Validate** | Opens the document in the validation screen. | You may edit the document and it is not running, in a workflow, restarting, finished, in an error status or waiting for quality confirmation. |
| **Assign to** | Assigns the document to a user or group. | You may update the document, it is not finished, in a workflow, running or restarting, and the **Assign to** setting allows you. |
| **Document flow** | Shows the processing steps as numbered cards. | Always. |
| **Download** | Saves the original file. | You may view the document and it is not running or restarting. |
| **Download preview files** | Saves the readable preview PDF of an electronic document. | The document has a preview file. |
| **Restart** | Processes the document again from the original file. Discards extracted data. | Administrators, or users the **Restart** setting allows, depending on status. |
| **Restart with pages** | Like **Restart**, limited to the first pages. | Same as **Restart**, but not while the document waits for quality confirmation. |
| **Restart workflows** | Runs the workflows of the current status again. Keeps all data. | Administrators, Workflows enabled, and only in certain statuses. |
| **Document Logs** | Shows the recorded history of the document. | Always. |
| **Workflow Logs** | Shows the workflow runs of the document. | Administrators, Workflows enabled. |
| **Rule Execution Logs** | Shows what rules did with the document. | Administrators, and the document type uses a rule feature. |
| **Analyze** | Opens the assistant's analysis of the document. | The **Validation assistant** is switched on. |
| **Delete** | Deletes the document after confirmation. | You may delete it and it is not finished, exported, in a workflow, running or restarting. |

Further entries appear only in special situations, see [Conditional entries](#conditional-entries).

## Show Duplicates (orange icon)

**Purpose:** find out whether a document was already imported or entered before.

The orange duplicate icon appears next to the Actions menu of a document that has possible duplicates. Its tooltip reads **Show Duplicates**. Select it to open the duplicate panel below the table and compare the related documents. The icon only displays information and does not change any document.

How DocBits finds duplicates is set per document type, see [Duplicate Detection](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). The icon is a different control from the red exclamation mark behind the menu, which signals that the document needs a restart.

## Validate

**Purpose:** review and correct the document.

**Validate** opens the document in the validation screen, exactly like selecting its row. You see it when you may edit the document and its status allows it. It is not offered for documents that are running, in a workflow, restarting, finished, in an error status or waiting for quality confirmation.

## Assign to

**Purpose:** hand a document to the person or team that should process it.

**Assign to** opens a dialog. Optionally select a sub-organization first, choose whether the document goes to a **User** or a **Group**, then select the user or group and confirm. The list refreshes afterwards.

You see the entry if you may update the document, the document is not finished, in a workflow, running or restarting, and your organization's **Assign to** setting allows you: **Only for Admin** (administrators only, the default) or **All Users**. See [Dashboard settings](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

## Document flow

**Purpose:** understand which processing steps a document went through and where it is stuck.

**Document flow** is available for every document and opens the processing history on its own page as numbered cards with module, status, duration and logs per step. See [Document Flow](document-flow.md) for how to read the cards.

## Download

**Purpose:** get the original file back.

**Download** saves the original file of the document. It is shown if you may view the document and it is not running or restarting. Further entries such as **Download ZUGFeRD**, **Download Peppol** or **Download annotated** appear only where the document has that format; see [Conditional entries](#conditional-entries).

## Download preview files

**Purpose:** read an electronic document (for example an e-invoice) in a human-readable form.

**Download preview files** saves the readable preview PDF that DocBits created for an electronic document. The entry is shown only for documents that have such a preview file; scanned or plain PDF documents normally do not.

## Restart

**Purpose:** process a document again from scratch, for example after you changed settings that affect extraction, or when processing ended in an error.

**Restart** processes the document again from the original file. DocBits discards the extracted data, the PO matching status, warnings, the group assignment and the export log of the document and runs the whole processing again. Corrections you made are not kept.

**Who sees it:** administrators, or other users if the organization's **Restart** setting allows it (**Only for Admin**, **Only Admin and Assignee**, **All Users**) and they may update the document. For non-admin users the status must be **Ready for validation**, an error status or **Export error**, or the document is flagged as requiring a restart. Finished documents cannot be restarted.

**Limits:** a document that is already being processed cannot be restarted unless it is flagged as requiring a restart. If your organization locks finished documents, a locked document is refused. A document waiting for quality confirmation is only confirmed, it is not extracted again.

{% hint style="warning" %}
Restart discards the extracted data and your corrections. Check the processing messages first (see [Document flow](document-flow.md)) and use [Restart workflows](#restart-workflows) instead if only the workflows need to run again.
{% endhint %}

## Restart with pages

**Purpose:** process only the first pages of a very long document, or all pages of a document that was cut off.

**Restart with pages** does the same as **Restart**, but first asks how many pages to process. In the dialog choose **All pages** or a range **from 1 to** a number (the start is always page 1; the default is 5), then select **Restart**. The document is processed again from the original file, with only the pages up to that number. The limit is stored with the document, so later plain restarts keep it until you choose **All pages**. Invalid values are rejected.

The same visibility rules as **Restart** apply, and the entry is not available while a document waits for quality confirmation. The same warning about discarded data applies.

## Restart workflows

**Purpose:** run the workflows of a document again without extracting it again.

**Restart workflows** keeps the captured data as it is. The workflows that belong to the document's current status run again. A confirmation dialog shows how many documents are affected; afterwards a message reports how many workflows started, were skipped or failed. A document counts as failed if no workflow could run, for example while a cooldown or an execution limit applies.

It is shown to administrators if Workflows are enabled, and only for documents that are waiting for review or approval, were rejected, or are in an error status. Exported documents are excluded on purpose to avoid exporting twice. Results appear in [Workflow Logs](../../../administration-and-setup/workflow/workflow-logs.md).

## Document Logs

**Purpose:** see what happened to a document and who changed its status.

**Document Logs** opens a popup with the recorded entries (**Modified By/On**, **Description**, **Previous Status**, **Current Status**). See [Document Logs](README.md#document-logs) in the dashboard guide for the details of the popup. The entry is always shown.

## Workflow Logs

**Purpose:** check which workflows ran for the document and with which result.

**Workflow Logs** opens a side panel next to the table with the workflow runs of the document; it can be opened as a full page. It is shown to administrators when Workflows are enabled. See [Workflow Logs](../../../administration-and-setup/workflow/workflow-logs.md).

## Rule Execution Logs

**Purpose:** find out why a validation, transformation or layout selection rule fired, changed a value or stayed silent.

**Rule Execution Logs** opens the rule log for the document in a full-screen dialog; the document and its document type are already filled in. The view is read-only. It is shown to administrators when the document type uses Manage Layouts, Transformation Rules or Custom Validation Rules. See [Rule Execution Logs](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

## Analyze

**Purpose:** get an explanation of how the document was processed, including timings.

**Analyze** opens the assistant's analysis of the document in a panel next to the table; on narrow windows the panel overlays the table. Selecting **Analyze** again for the same document starts the analysis anew. The entry is available when an administrator has switched on the **Validation assistant** under **Settings → Organization & Access → Company Information → Assistants**; see [Company Information](../../../administration-and-setup/settings/global-settings/company-information/README.md). The same analysis opens from the status popup. If no processing times were recorded for the document, the panel says so.

## Delete

**Purpose:** remove documents you do not need, such as test uploads or duplicates.

**Delete** removes the document from the dashboard after you confirm the warning **Document will be deleted**. You need the permission to delete the document. Documents that are already exported or finished, and documents that are being processed (running, in a workflow, restarting), cannot be deleted.

Deletion marks the document as deleted (soft delete); see [Documents expiry](../../../administration-and-setup/settings/document-processing/documents-expiry.md) for how long deleted documents are kept. When you delete several documents at once and some cannot be deleted, a message gives the reasons.

## Conditional entries

These entries appear only in special situations.

| Entry | Shown when | Effect |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | The conditions of **Download** apply and the document has that format. | Saves the file in that format. |
| **Go to export** | The document has an export result with an address. | Opens the export address in a new browser tab. |
| **Restart export** | You may update the document and its status is **Export error** or it is flagged as requiring a restart. | Starts the export again. |
| **Retry failed export** | Status **Export error**. | Repeats the export only for the targets that failed. |
| **Return to validation** | You are an administrator and the organization option **Return to Validation (Exported Docs)** is on. | Moves an exported document back to validation. |
| **Unarchive** | The document is archived and you may update it. | Restores the document from the archive. |
| **Export history** | The status is **Export error**, **Finished** or **Exported**. | Shows the export attempts of the document. |

Before you repeat an export several times, read the export error first; the cause is usually in the mapping or in the receiving system.

## Related pages

* [Dashboard](README.md)
* [Document Status](document-status.md)
* [Document Flow](document-flow.md)

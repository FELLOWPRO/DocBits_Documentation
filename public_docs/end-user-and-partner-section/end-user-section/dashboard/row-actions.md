---
description: "Reference for every row action of the dashboard: the duplicate icon and each entry of the Actions menu, with purpose, effect, visibility and risks."
---

# Row actions

The **Actions** column of the dashboard holds two things for each document: an icon that points to possible duplicates, and the three-dot **Actions** menu. This page explains every entry: what it is for, what exactly it does to the document, who sees it and what to watch out for.

Which entries you see depends on your permissions, the document status, your organization's settings and the active modules. An entry that does not apply to a document is not shown. If an entry you expect is missing, check the conditions in the table below first, then ask your administrator.

<!-- screenshots skipped: Download ZUGFeRD / Download Peppol / Download annotated (no matching document on the test organization); Workflow Logs and Rule Execution Logs reuse the existing images workflow-logs-panel-20261207.png and rule-execution-logs-dashboard-dialog-20261207.png -->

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

<figure><img src="../../../.gitbook/assets/row-actions-menu-20261208.png" alt="Dashboard row with an orange duplicate icon next to the open Actions menu"><figcaption><p>Select the orange icon to compare possible duplicates. Use the three dots for actions on this document.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-menu-einvoice-20261208.png" alt="Actions menu for an XML invoice with the Download preview files option"><figcaption><p>Choose Download preview files for a readable PDF or Download for the original XML file.</p></figcaption></figure>

## Show Duplicates (orange icon)

**Purpose:** find out whether a document was already imported or entered before.

The orange duplicate icon appears next to the Actions menu of a document that has possible duplicates. Its tooltip reads **Show Duplicates**. Select it to open the **Duplicate Document Detection** panel below the table and compare the related documents. The icon only displays information and does not change any document.

<figure><img src="../../../.gitbook/assets/row-actions-duplicates-20261208.png" alt="Duplicate Document Detection panel below the list of documents"><figcaption><p>Compare the suggested matches with the selected document before deciding whether it is a duplicate.</p></figcaption></figure>

How DocBits finds duplicates is set per document type, see [Duplicate Detection](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). The icon is a different control from the red exclamation mark behind the menu, which signals that the document needs a restart.

## Validate

**Purpose:** review and correct the document.

**Validate** opens the document in the validation screen, exactly like selecting its row. You see it when you may edit the document and its status allows it. It is not offered for documents that are running, in a workflow, restarting, finished, in an error status or waiting for quality confirmation.

## Assign to

**Purpose:** hand a document to the person or team that should process it.

**Assign to** opens a dialog. Optionally select a sub-organization first. In the field **Select User or Group** choose **User** or **Group**; a further field then lets you pick the member or group. Confirm with **Save**. The list refreshes afterwards.

You see the entry if you may update the document, the document is not finished, in a workflow, running or restarting, and your organization's **Assign to** setting allows you: **Only for Admin** (administrators only, the default) or **All Users**. See [Dashboard settings](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-to-20261208.png" alt="Assign to dialog with fields for a sub-organization, a user or group, and a member"><figcaption><p>Check the recipient before you select Save.</p></figcaption></figure>

## Document flow

**Purpose:** understand which processing steps a document went through and where it is stuck.

**Document flow** is available for every document and opens the processing history on its own page as numbered cards with module, status, duration and logs per step. See [Document Flow](document-flow.md) for how to read the cards.

<figure><img src="../../../.gitbook/assets/row-actions-document-flow-20261208.png" alt="Document flow with numbered cards for processing steps"><figcaption><p>Follow the cards in order to see which steps the document has passed through.</p></figcaption></figure>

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

**Restart with pages** does the same as **Restart**, but first asks how many pages to process. The dialog reads "Choose how many pages to process. The document is reprocessed from the original file." Under **Pages** choose **All pages** or **Range from 1 to** a number (the start is always page 1; the range is preselected with 5), then select **Restart**. The document is processed again from the original file, with only the pages up to that number. The limit is stored with the document, so later plain restarts keep it until you choose **All pages**. Invalid values are rejected.

<figure><img src="../../../.gitbook/assets/row-actions-restart-with-pages-20261208.png" alt="Restart with pages dialog with a range from page 1 to page 5"><figcaption><p>Choose Range from and enter the first and last pages to process.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-restart-with-pages-all-20261208.png" alt="Restart with pages dialog with All pages selected"><figcaption><p>Choose All pages to process the entire original file again.</p></figcaption></figure>

The same visibility rules as **Restart** apply, and the entry is not available while a document waits for quality confirmation. The same warning about discarded data applies.

## Restart workflows

**Purpose:** run the workflows of a document again without extracting it again.

**Restart workflows** keeps the captured data as it is. The workflows that belong to the document's current status run again. A confirmation dialog asks "Restart the workflows for N document(s)?" and lists the matching workflows as checkboxes under **All matching workflows**; clear the ones you do not want to run. The button reads **Restart N workflow(s)**. Afterwards a message reports how many workflows started, were skipped or failed. A document counts as failed if no workflow could run, for example while a cooldown or an execution limit applies.

It is shown to administrators if Workflows are enabled, and only for documents that are waiting for review or approval, were rejected, or are in an error status. Exported documents are excluded on purpose to avoid exporting twice. Results appear in [Workflow Logs](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-restart-workflows-20261208.png" alt="One document with seven matching workflows selected in the restart dialog"><figcaption><p>Clear the workflows you want to skip. The number on the button counts workflows, so one document can start seven workflows in this example.</p></figcaption></figure>

## Document Logs

**Purpose:** see what happened to a document and who changed its status.

**Document Logs** opens a popup with the recorded entries (**Modified By/On**, **Description**, **Previous Status**, **Current Status**). See [Document Logs](README.md#document-logs) in the dashboard guide for the details of the popup. The entry is always shown.

<figure><img src="../../../.gitbook/assets/row-actions-document-logs-20261208.png" alt="Document Logs showing status changes and lookup replacements with the values hidden"><figcaption><p>Compare Previous Status and Current Status to see what changed at each step.</p></figcaption></figure>

## Workflow Logs

**Purpose:** check which workflows ran for the document and with which result.

**Workflow Logs** opens a side panel next to the table with the workflow runs of the document; it can be opened as a full page. It is shown to administrators when Workflows are enabled. See [Workflow Logs](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/workflow_example_logs_panel.png" alt="Workflow runs for a sample invoice with a result icon for each run"><figcaption><p>Expand a run to see its details. The result applies to that run of the workflow.</p></figcaption></figure>

## Rule Execution Logs

**Purpose:** find out why a validation, transformation or layout selection rule fired, changed a value or stayed silent.

**Rule Execution Logs** opens the rule log for the document in a full-screen dialog; the document and its document type are already filled in. The view is read-only. It is shown to administrators when the document type uses Manage Layouts, Transformation Rules or Custom Validation Rules. See [Rule Execution Logs](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207.png" alt="Rule Execution Logs opened from a dashboard row"><figcaption><p>Use the rule log to check which rules ran for the selected document.</p></figcaption></figure>

## Analyze

**Purpose:** get an explanation of how the document was processed, including timings.

**Analyze** opens the assistant's analysis of the document in a panel next to the table; on narrow windows the panel overlays the table. The panel is titled **Processing analysis** with the document name, shows the phases with their durations (slow phases are marked **Slower than usual**), a short explanation, suggested questions and an input field to ask about the processing. **Analyze again** repeats the analysis. The entry is available when an administrator has switched on the **Validation assistant** under **Settings → Organization & Access → Company Information → Assistants**; see [Company Information](../../../administration-and-setup/settings/global-settings/company-information/README.md). The same analysis opens from the status popup. If no processing times were recorded for the document, the panel says so.

<figure><img src="../../../.gitbook/assets/row-actions-analyze-20261208.png" alt="Processing analysis panel beside the dashboard table"><figcaption><p>Check the document name at the top of the panel before reviewing the processing times.</p></figcaption></figure>

## Delete

**Purpose:** remove documents you do not need, such as test uploads or duplicates.

**Delete** removes the document from the dashboard after you confirm the dialog **Warning: Document will be deleted** ("Are you sure you want to delete the selected document(s)?" with **Cancel** and **Delete**). You need the permission to delete the document. Documents that are already exported or finished, and documents that are being processed (running, in a workflow, restarting), cannot be deleted.

Deletion marks the document as deleted (soft delete); see [Documents expiry](../../../administration-and-setup/settings/document-processing/documents-expiry.md) for how long deleted documents are kept. When you delete several documents at once and some cannot be deleted, a message gives the reasons.

<figure><img src="../../../.gitbook/assets/row-actions-delete-20261208.png" alt="Deletion warning with Cancel and Delete buttons"><figcaption><p>Select Cancel to keep the document. Select Delete only if you intend to remove it from the dashboard.</p></figcaption></figure>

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

Before you repeat an export several times, read the export error first; the cause is usually in the mapping or in the receiving system. If the export history cannot be loaded, the dialog shows a load error with a retry button; an empty list means the document has no export attempts.

## Related pages

* [Dashboard](README.md)
* [Document Status](document-status.md)
* [Document Flow](document-flow.md)

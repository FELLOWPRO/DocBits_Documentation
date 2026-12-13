# Document Status

These are typical responsibilities. Labels and visible technical states depend on your modules and workflow.

| Status | Check | Owner | Next step |
| --- | --- | --- | --- |
| `new` · `classified` · `running` · `validating` · `restarted` · `restart_in_progress` | Processing | Administrators | [Document Flow](document-flow.md) |
| `ready_for_review` · `in_review` · `ready_for_validation` | Ready for validation | Accounting | [Validation Screen](../validation-screen/README.md) |
| `workflow` · `pending_workflow_execution` · `pending_data_fetch` | Processing | Administrators | [Workflow](../../../administration-and-setup/workflow/README.md) |
| `on_hold` · `pending_confirmation` | Waiting for input | Users | [Document Flow](document-flow.md) |
| `Pending Input` | Waiting for input | Users | [Pending Input](../pending-input.md) |
| `validated_pending_approval` · `approved_pending_second_approval` · `pending_erp_approval` | Approval | Users | [Approval History](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `rejected` | Error | Accounting | [Approval History](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `validated_pending_export` · `approved_pending_export` · `pending_export` · `pending_watcher_export` · `pending_watcher_alternate_export` | Export | Administrators | [Export](../../../administration-and-setup/settings/document-processing/export/README.md) |
| `exporting` · `ai_exporting` · `restart_export` | Export | Administrators | [Document Flow](document-flow.md) |
| `pending_vertex_verification` · `vertex_invoice_verification` | Tax | Accounting | [Document Flow](document-flow.md) |
| `vertex_tax_rejected` | Error | Accounting | [Document Flow](document-flow.md) |
| `error` · `export_error` | Error | Administrators | [Error](../error-page.md) |
| `finished` · `exported` · `archived` | Finished | Accounting | [LN and CSD Integration Checklist](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |

Compare destination, time and external ID before sending again. [Troubleshoot by symptom](../../../practice/diagnosis.md)

## Three status questions instead of a single status chain

<figure><img src="../../../.gitbook/assets/process-status-en-20261028.png" alt="Classify document status correctly: Processing, approval and export are different states."><figcaption><p>Processing, approval and export are different states. The diagram is schematic; the active settings of your organization determine the actual behavior.</p></figcaption></figure>

A document may still await a business approval decision even though recognition has finished. Read the displayed status in the context of the processing step and your approval process.

| Question | Meaning | Next step |
| --- | --- | --- |
| **Is processing complete?** | OCR, classification and extraction prepare the document for review. “Ready for validation” is not a business approval. | Open the document, compare the information with the original and edit mandatory field errors. |
| **Is the business approval decision complete?** | An approval can have several levels. An initial approval does not automatically complete all stages. | Check current level, responsible reviewer and approval history. |
| **Has the document been transferred?** | Export status and feedback describe the technical handover. A stored value or approval entry does not prove ERP processing. | Read export details and, if necessary, reproduce the process in the target system. |

The graphic organizes these questions into three tracks. It is not an exhaustive list of technical status codes and does not establish a universal order. The actual transitions depend on the document type, workflow and export path.

### If errors occur, start at the affected step

Open the error status and read the message. If a required value is missing, check and correct it against the original. If the recipient reports an export error, resolve its cause before trying again. Use [Document flow](document-flow.md) for processing steps and the [Approval](../approve-or-reject-invoices.md) guide for business approval decisions.

Processing statuses show steps such as OCR, classification or export. **Ready for validation** means the document is ready for review; approval statuses indicate that an approval step is pending. **Exported** means the document’s export has completed. For **Error**, click the error status to inspect the available error details.

If processing times are available, hover over a status to see the phases and their durations. An orange duplicate icon (tooltip **Show Duplicates**) appears for documents with possible duplicates; open it to compare the related documents.

A document can also wait for an answer from a colleague. Such a document shows the status **Pending Input** and stays out of the active queue until the person who was asked has replied and the assignee resolves the request. See [Pending Input](../pending-input.md).

Open a document row to work in the validation screen. Use the row's **Actions** menu for the operations allowed for that document, such as assignment, download, history or restarting processing. Available download variants depend on the document and can include annotations or electronic invoice formats. Every entry of the menu, with its conditions and effects, is explained in [Row actions](row-actions.md).

Select the checkboxes for several documents and open the menu in the table header for permitted bulk actions, such as assignment, merging, restart, restart export or deletion. Check the selection and confirmation carefully. These actions can change documents; saving a view only changes how the worklist is displayed.

For searching, document actions and saved views, return to the [dashboard guide](README.md).

## Video tutorial: Resolve blocked invoices

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/en.mp4" %}
Resolve blocked invoices
{% endembed %}

[Watch with subtitles and chapter navigation](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/en.html)

Some native product labels may remain in another language. Technical field IDs are preserved.

I open the invoice in the field validation. In this example, the invoice number is missing. The other values are already filled out. I compare them with the original before I change anything.

Now I enter the invoice number and leave the field. After that, I save the invoice. I wait for the feedback and reload the document. This way I can see if the correction really persists.

The number is still there after opening it again. The required field error is resolved. However, saving does not mean that the invoice has been approved or exported to the ERP.

For a second invoice, the list shows an export error. I open the status and read the details. The test receiver rejected the submitted data with error code 422. The technical mapping needs to be checked here. I do not just restart the export multiple times.

<figure><img src="../../../.gitbook/assets/customer-error-en-recovery-export-v1.png" alt="Export error and the receiver’s response"><figcaption><p>Export error and the receiver’s response</p></figcaption></figure>

In the document tasks, I create a clear handoff task for our test administrator. I include the error code and ask them to check the invoice number in the mapping. For this training, I switch email off.

After reloading, I verify that the task is saved and assigned to the right person. The task remains open until the cause is clarified. Creating a task is not yet a successful export.

<figure><img src="../../../.gitbook/assets/customer-verify-en-recovery-export-v1.png" alt="Saved handoff assigned to the administrator"><figcaption><p>Saved handoff assigned to the administrator</p></figcaption></figure>

**What does this status mean?** · [Import and search](../../../practice/50-cases.md#set-1)

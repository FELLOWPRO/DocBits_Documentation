# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207.png" alt="Scripts list of a document type with the script cards showing execution order, trigger, version and the Active switch, plus the search, filter and sort controls and the New button"><figcaption><p>The Scripts list of a document type.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Document Scripts Explained: Automate Custom Logic in Your Document Workflow
{% endembed %}

## What scripts are for

Scripts automate rules that are specific to your organization, so people do not have to apply them by hand in the validation screen. Typical uses in DocBits:

* **Clean and standardize values**, for example convert currency symbols to ISO codes or pad reference numbers (see [Format and Combine Fields](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Apply business rules**, for example require a PO number only for purchase invoices or create an approval task for large amounts (see [Task for High Amount](scripting-in-docbits/sample-scripts/task-high-amount.md) and [Dynamic Required Fields](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Check data against other data**, for example a supplier against master data or the line totals against the net amount (see [Supplier Lookup Validation](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) and [Table Sum Validation](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automate repeated steps**, for example start PO matching or calculate a due date (see [Auto PO Matching](scripting-in-docbits/sample-scripts/auto-po-matching.md) and [Due Date Calculation](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Scripts are managed under **Settings → Document Types** (group **Document Processing**): select **Scripts** on a document type. Start with [Script Activation and Management](script-activation-and-management.md).

## Overview

Scripts add your own business logic to document processing: fill or correct fields, calculate dates and totals, make fields required or hidden, mark values as invalid, or create tasks. Scripts are written in Python and run automatically at the point of processing that you choose, for each document of the selected document type.

Use a script when a rule cannot be expressed with the standard field settings or validation rules, for example "map the currency symbol to an ISO code" or "set the due date 30 days after the invoice date".

Open the scripts under **Settings → Document Processing → Document Types** and select **Scripts** on the card of the document type.

## Prerequisites

* The module **Document Script** must be enabled for your organization. Without it, the **Scripts** link does not appear on the document type card.
* Opening the editor requires an administrator. If you have no access, the editor shows a **No access** card instead of the script.
* The editor accepts **Python** only; there is no language selection.

## Key features and options

1. **Script management**:
   * **Name**: unique name of the script.
   * **Document Type** and **Sub Document Type**: the documents the script applies to.
   * **Trigger On**: when the script runs. Available options: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** and **All**.
   * **Execution order**: decides the order of scripts that run at the **same trigger** (lower numbers first). Scripts with different triggers run in the order of the processing steps (for example **After Extraction** before **Before Validation**), whatever their numbers; scripts with trigger **All** run last.
   * **Active/Inactive**: switch a script on or off without deleting it. An inactive script does not run.
2. **Script editor**: write and edit the Python code, with an AI assistant and a version history. See [Creating and Editing Scripts](creating-and-editing-scripts.md) and [AI Assistant in the Script Editor](script-ai-assistant.md).
3. **Functions and examples**: [Scripting in DocBits](scripting-in-docbits/README.md) lists the functions, the [context variables](scripting-in-docbits/context-variables.md) and ready-made [sample scripts](scripting-in-docbits/sample-scripts/README.md).

## How scripts run

* Scripts run in a restricted Python environment. You can use the DocBits functions and standard Python operations, but not `import`, `open`, `eval` or similar functions; the script is checked when you save it and again when it runs.
* If a script fails, the document is **not** stopped: DocBits records the failure for that script (success or failure, run time and error message) and continues processing with the next script. The script log on the validation screen of the document shows it.
* Only **active** scripts run. Execution order only sorts scripts that share a trigger (see above).

## Before you use scripts

A script that runs automatically can change values on every document. The editor has no **Test** button. Test it first by processing representative documents, preferably in a test organization, and switch it on only when the result is correct. See [Testing Scripts](testing-scripts.md) and [Script Activation and Management](script-activation-and-management.md).

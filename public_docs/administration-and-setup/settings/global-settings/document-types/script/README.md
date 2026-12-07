# Script

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-25.png" alt="English script list with names and dates hidden."><figcaption><p>English script list with names and dates hidden.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Document Scripts Explained: Automate Custom Logic in Your Document Workflow
{% endembed %}

#### What scripts are for

Scripts automate rules that are specific to your organization, so people do not have to apply them by hand in the validation screen. Typical uses in DocBits:

* **Clean and standardize values**, for example convert currency symbols to ISO codes or pad reference numbers (see [Format and Combine Fields](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Apply business rules**, for example require a PO number only for purchase invoices or create an approval task for large amounts (see [Task for High Amount](scripting-in-docbits/sample-scripts/task-high-amount.md) and [Dynamic Required Fields](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Check data against other data**, for example a supplier against master data or the line totals against the net amount (see [Supplier Lookup Validation](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) and [Table Sum Validation](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automate repeated steps**, for example start PO matching or calculate a due date (see [Auto PO Matching](scripting-in-docbits/sample-scripts/auto-po-matching.md) and [Due Date Calculation](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Scripts are managed under **Settings → Document Types** (group **Document Processing**): select **Scripts** on a document type. Start with [Script Activation and Management](script-activation-and-management.md).

#### Overview

Scripts in DocBits are typically written in a scripting language supported by the system Python. They are triggered during the document processing workflow to apply complex business logic or to ensure data integrity and accuracy before the data is further processed or stored.

#### Key Features and Options

1. **Script Management**:
   * **Name**: Each script is given a unique name for identification.
   * **Document Type**: Associates the script with a specific document type, determining which documents the script will be applied to.
   * **Trigger On**: Defines when the script is triggered (e.g., on document upload, before data export, after data validation).
   * **Active/Inactive Status**: Allows administrators to activate or deactivate scripts without deleting them, providing flexibility in testing and deployment.
2. **Script Editor**:
   * Provides an interface where scripts can be written and edited. The editor typically supports syntax highlighting, error highlighting, and other features to assist in script development.
   * **Example Script**: Scripts can include operations such as looping through invoice lines to validate totals or to remove entries that do not meet certain criteria.

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-37.png" alt="English script editor with a technical Python example."><figcaption><p>English script editor with a technical Python example.</p></figcaption></figure>

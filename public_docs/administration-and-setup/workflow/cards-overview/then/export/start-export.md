# Start Export

<figure><img src="../../../../../.gitbook/assets/workflow_card_export_v1.png" alt="Workflow card Export: Start Export, version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_export_v2.png" alt="Workflow card Export: Start Export, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_export_v3.png" alt="Workflow card Export: Start Export, with Validation set to Boolean, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_export_v4.png" alt="Workflow card Export: Start Export, with Validation set to Boolean, status after export, version 4" width="634"><figcaption><p>Version 4</p></figcaption></figure>

## **Purpose:**

The **"Start Export"** workflow card is designed to initiate the export process for a document. This card functions as a trigger within the workflow to seamlessly start the export operation once the conditions in the preceding sections are satisfied.

## **Components of the Card:**

1. **Action**
   1. **Description**: Initiates the export process for the document.
   2. **Detail**: The card uses the configured export settings in the system to process and export the document.

## **Functionality:**

* **Condition Evaluation**: The system evaluates the conditions set in the **"When"** and **"And"** of the workflow. If all conditions are true, the export process begins.
* **Document Export**: The document is processed and exported using the default or previously defined export configuration.

## **Setup and Configuration:**

Earlier versions have no card-specific settings and use the export settings already defined in the system. On version 4, configure validation and select Status after export. Also check that:

1. The **"When"** and **"And"** conditions are correctly configured, as the card only executes if these conditions evaluate to true.
2. A valid export configuration is associated with the document in the system.

## **Conclusion:**

The **"Start Export"** workflow card provides a streamlined and automated way to trigger the export process. By relying on pre-configured settings and conditional evaluations, it ensures efficient and accurate document processing.

## Card versions and result status

The notes above about card-specific settings apply to the earlier Start Export card: it always finishes the document. Start Export with Validation v4 includes validation and **Status after export**. Choose `finished` to close a successfully exported document, or `exported` to keep it open for further processing. See [Export cards and result status](../../export-cards-guide.md) for defaults, errors and tests.

<!-- workflow-card-practical-example-20261021 -->

## Practical example

**When to use:** Export a document after the required checks have passed.

**Configuration:** Select the supported post-export status, for example `exported` when the document must remain available for further processing. Ensure the configured exporter and required data are ready.

**Expected result and counterexample:** After successful export the selected result status is applied. An exporter error is not a completed export; inspect its log and test the failure branch.

This is an illustrative configuration and expected outcome. Use fields, users and groups configured in your test organization; it is not a claim that this example was executed.

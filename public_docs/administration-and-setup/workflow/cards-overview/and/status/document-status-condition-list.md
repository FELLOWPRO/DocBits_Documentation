# Document Status Condition List

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2.png" alt="Workflow card Status: Document status Operator in Status, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Purpose**

This card is designed to control workflow actions based on the current status of a document, using conditional logic to either trigger or restrict certain processes. It ensures that documents only proceed through workflows when they meet predefined status criteria.

**Components of the Card**

1. **Operator**
   * **Description**: Determines how the document status will be evaluated against a specified condition.
   * **Options**:
     * **Is**: Triggers the associated actions if the document’s current status matches one of the specified statuses.
     * **Is Not**: Triggers the actions if the document’s status does not match any of the specified statuses.
2. **Status ( List )**
   * **Description**: Lists the specific statuses against which the document’s current status will be compared.
   * **Statuses you can choose**: Error, Export Error, Finished, Rejected, Ready for review, Ready for validation, Pending Approval, Pending second approval, Exported and VERTEX TAX REJECTED. You can select several.

**Functionality**

* **Status Identification**: Automatically identifies the current status of a document as it moves through the ERP system’s workflow.
* **Condition Evaluation**: Applies the chosen operator (is or is not) to the document’s status in comparison to the listed statuses:
  * If **is**, it checks whether the document’s status matches any status in the list.
  * If **is not**, it checks whether the document’s status does not appear in the list.
* **Action Execution**: Depending on the outcome of the condition evaluation:
  * **True**: Executes predefined actions or workflows if the condition is met.
  * **False**: Skips or triggers alternative workflows if the condition is not met.
* **Workflow Integration**: Integrates seamlessly with other workflow components, ensuring that document handling is coordinated across the system.

**User Interactions**

* **Setup and Configuration**: Users configure the card by selecting the operator and specifying the relevant statuses. This setup may involve simple dropdown menus or checkboxes for selecting statuses and operators.
* **Monitoring and Management**: Users can track the card’s activity via a dashboard, which provides insights into the status conditions being monitored and the actions being taken based on those conditions.
* **Error Handling and Alerts**: Supports setting up alerts for process failures or mismatches in expected document statuses, enabling quick responses to operational issues.

#### Conclusion

The "Document Status Condition" workflow card is vital for ensuring that documents are processed correctly according to their current status, enhancing control and efficiency within the ERP system. Clearly documenting this card in the system's manual will help users effectively implement and manage it, leveraging its functionality to maintain smooth and compliant document workflows. This card is particularly useful in managing document lifecycles and ensuring that only documents meeting specific criteria advance to subsequent stages of business processes.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Status-list example

**Configuration:** Choose the operator that requires the current status to be inside the list. Select `Pending Approval` and `Pending second approval` in the status list.

**Expected result and counterexample:** The condition is true for a document with either selected status. It is false for a document with status `Ready for validation`. With the operator that requires the status to be outside the list, these condition results reverse. Inspect the actual list rather than comparing a comma-separated free-text value.

This is an illustrative test configuration and expected outcome; it was not executed. Use data and recipients configured in your test organization.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/en.mp4" %}

**Video:** Card: Document status: one of a list · 0:37 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Document status: one of a list** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/en.mp4#t=0.25)

The card Document status in a list checks the status of the document against several statuses at once. Choose is or is not, and then the statuses. Is passes when the document has one of them.

**Example: two statuses, one reminder** · [0:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/en.mp4#t=19.35)

For example, the reminder goes out while an invoice is ready for validation or waiting for approval: the When card for invoices, then Document status in this list, then the reminder. In any other status, the document does not reach the reminder.

</details>

**Related guides** · [Change status without restarting your workflow](../../../workflow-learning-path/status-and-reentry.md) · [When does my workflow run?](../../../workflow-learning-path/workflow-execution-model.md)

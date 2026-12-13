# Single Document Status Condition

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2.png" alt="Workflow card Status: Document status Operator Status, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Purpose**

This workflow card is tailored to manage operations on documents based on a single, specified document status. By simplifying the condition to one status, the card is focused on very specific workflow triggers, making it ideal for targeted document processing activities within an ERP system.

**Components of the Card**

1. **Operator**
   * **Description**: Specifies the method for evaluating the document’s status against the selected condition.
   * **Options**:
     * **Is**: Triggers the operation if the document's current status matches the selected status.
     * **Is Not**: Triggers the operation if the document's current status does not match the selected status.
2. **Status**
   * **Description**: Allows the selection of a single document status to set the condition.
   * **Statuses you can choose**: Error, Export Error, Finished, Rejected, Ready for review, Ready for validation, Pending Approval, Pending second approval, Exported and VERTEX TAX REJECTED.
   * **Detail**: Users choose one status from a dropdown or a set of radio buttons. This status then serves as the criterion for the card’s operation.

**Functionality**

* **Document Status Identification**: Identifies the current status of a document as it is processed through the ERP system.
* **Condition Evaluation**:
  * Based on the operator selected (`is` or `is not`), the card checks whether the document's current status aligns with the chosen status criterion.
* **Action Execution**:
  * **True Condition**: If the status matches (or does not match, based on the operator), the corresponding action is initiated. This could be routing for further processing, notification generation, or other predefined workflows.
  * **False Condition**: If the condition is not met, no action is taken, or an alternate pathway is triggered.
* **Integration with Other Workflows**: Even though it's designed for single-status evaluation, this card can be effectively integrated into broader workflow sequences to ensure precise document handling.

**User Interactions**

* **Setup and Configuration**: Users set up the card by selecting an operator and then choosing one status from the available options. This selection process is straightforward and designed to prevent confusion.
* **Monitoring and Reporting**: Enables monitoring through system-generated reports or dashboards that track the processing of documents based on their status, helping to oversee the effectiveness of the implemented workflows.
* **Error Handling and Notifications**: Configurable to alert users to any processing anomalies or to flag documents that do not meet the set conditions, ensuring prompt attention and resolution.

#### Conclusion

The "Single Document Status Condition" workflow card simplifies document management by focusing on individual status conditions. This specification helps in cases where precise control over document flows is necessary, especially in environments with stringent processing criteria. Documenting this version of the card clearly will ensure that users fully understand its application and can effectively integrate it within their daily operations, enhancing both compliance and efficiency in document processing.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot -->

### Single-status example

**Configuration:** Choose operator `is` and status `Pending Approval`. Add a following review action appropriate for that status.

**Expected result and counterexample:** The condition is true for a document currently `Pending Approval`; it is false for a document with status `Ready for validation`. Use the actual selected status from your release. Changing a status does not itself export the document.

This is an illustrative test configuration and expected outcome; it was not executed. Use data and recipients configured in your test organization.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/en.mp4" %}

**Video:** Card: Document status is / is not · 0:34 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Document status is / is not** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/en.mp4#t=0.25)

The card Document status checks the status of the document at the moment the workflow runs. Choose is or is not, and then a status, for example Ready for validation. Is not matches every other status.

**Example: assign only when ready for validation** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/en.mp4#t=17.383)

For example, invoices are assigned only while they are ready for validation: the When card for invoices, then Document status is Ready for validation, then the assign card. In any other status, the document does not reach the assignment.

</details>

**Related guides** · [Change status without restarting your workflow](../../../workflow-learning-path/status-and-reentry.md) · [When does my workflow run?](../../../workflow-learning-path/workflow-execution-model.md)

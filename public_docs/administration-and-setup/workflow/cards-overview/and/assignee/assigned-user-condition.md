# Assigned User Condition

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_user_is_isnot_in_list_v2.png" alt="Workflow card Assignee: Assigned user Operator one of Users, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Purpose**

This workflow card manages the execution of operations based on whether a task or document is assigned to a particular user or set of users. It employs conditional logic to either trigger or prevent specific actions, making it ideal for workflows that require user-specific handling.

**Components of the Card**

1. **Operator**
   * **Description**: Defines the logical condition to apply to the user assignment.
   * **Options**:
     * **IS**: Triggers the operation if the assigned user of the document or task matches any user in the specified list.
     * **IS NOT**: Triggers the operation if the assigned user of the document or task does not match any user in the specified list.
2. **User List**
   * **Description**: A list or selection of users to compare against the assigned user.
   * **Detail**: This list can include one or multiple users, allowing the card to handle both singular and multiple user conditions effectively. The selection can be made through checkboxes, a multi-select dropdown, or similar UI elements.

**Functionality**

* **User Assignment Identification**: Automatically identifies the user or users assigned to a particular task or document within the ERP system.
* **Condition Evaluation**:
  * Using the **IS** operator, the card checks if the assigned user is among those listed in the User List.
  * Using the **IS NOT** operator, the card ensures the assigned user is not among those listed.
* **Action Execution**:
  * **True Condition**: If the user assignment meets the condition (either IS or IS NOT), relevant actions are triggered, such as notifications, task initiations, approvals, or other workflow steps.
  * **False Condition**: If the condition is not met, the workflow will not continue.

**User Interactions**

* **Setup and Configuration**: Users configure the card by selecting an operator and specifying the relevant users from the User List. Setup should be user-friendly and intuitive to accommodate selections from potentially large user bases.
* **Monitoring and Reporting**: The ERP system should provide functionality to monitor and report on the operations triggered by this card, offering insights into assignment accuracy and process efficiency.
* **Error Handling and Notifications**: Users should have options to receive alerts or notifications if there are issues with the assignments, such as unassigned tasks or errors in user selection.

#### Conclusion

The "Assigned User Condition" workflow card is a critical tool for managing document and task workflows that depend on user assignments. By allowing conditions based on whether a task or document is assigned to specific users, it ensures that workflows are only triggered by appropriate user interactions, enhancing both accountability and task alignment within teams. Clearly documenting this card will help users understand its significance and integrate it effectively into their workflows, ensuring smooth and efficient operations tailored to user roles and responsibilities.

<!-- workflow-card-practical-example-20261021 -->

## Practical example

**When to use:** Continue only when a document is assigned to an approved reviewer.

**Configuration:** Select the **IS** operator and the configured demo users `Demo Reviewer A` and `Demo Reviewer B`.

**Expected result and counterexample:** A document assigned to `Demo Reviewer B` passes; one assigned to a different user fails.

This is an illustrative configuration and expected outcome. Use fields, users and groups configured in your test organization; it is not a claim that this example was executed.

**Related guides** · [P1: Distinguish assignment, tasks and sequential approval](../../../workflow-learning-path/assignment-task-sequential.md) · [Workflow Logs](../../../workflow-logs.md)

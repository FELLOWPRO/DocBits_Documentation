# Single Assigned Group Condition

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_group_is_isnot_v2.png" alt="Workflow card Assignee: Assigned group Operator Groups, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Purpose:**\
This workflow card executes operations based on whether a task or document is assigned to a particular group. It uses a straightforward condition to trigger or prevent actions based on group assignment.

**Components of the Card:**

1. **Operator**
   * **Description:** Defines the logical condition to apply to the group assignment.
   * **Options:**
     * **IS:** Triggers the operation if the assigned group of the document or task matches the specified group.
     * **IS NOT:** Triggers the operation if the assigned group of the document or task does not match the specified group.
2. **Group**
   * **Description:** Specifies the group to compare against the assigned group.
   * **Detail:** This field allows you to select a single group to compare the assignment.

**Functionality:**

* **Group Assignment Identification:** Automatically identifies the group assigned to a particular task or document.
* **Condition Evaluation:**
  * Using the **IS** operator, the card checks if the assigned group matches the specified group.
  * Using the **IS NOT** operator, the card ensures the assigned group does not match the specified group.
* **Action Execution:**
  * **True Condition:** If the group assignment meets the condition (either **IS** or **IS NOT**), relevant actions are triggered, such as notifications, task initiations, approvals, or other workflow steps.
  * **False Condition:** If the condition is not met, the document or task may pass through different routing, or alternative actions may be specified.

**User Interactions:**

* **Setup and Configuration:**\
  Users configure the card by selecting an operator and specifying the relevant group. The setup should be simple and intuitive.
* **Monitoring and Reporting:**\
  The system should provide functionality to monitor and report on operations triggered by this card, offering insights into assignment accuracy and process efficiency.
* **Error Handling and Notifications:**\
  Users should have options to receive alerts or notifications if there are issues with the assignments, such as unassigned tasks or errors in group selection.

**Conclusion:**\
The "Assigned Group Condition" workflow card is essential for managing document and task workflows based on group assignments. By allowing conditions based on whether a task or document is assigned to a specific group, it ensures that workflows are only triggered by the appropriate group interactions, enhancing task management and workflow efficiency.

<!-- workflow-card-practical-example-20261021 -->

## Practical example

**When to use:** Apply a rule to the finance review queue.

**Configuration:** Select the equals operator and group `Demo Finance`.

**Expected result and counterexample:** A document assigned to `Demo Finance` passes. Assignment to an individual user alone does not establish membership of this selected document-assignment group.

This is an illustrative configuration and expected outcome. Use fields, users and groups configured in your test organization; it is not a claim that this example was executed.

**Related guides** · [P1: Distinguish assignment, tasks and sequential approval](../../../workflow-learning-path/assignment-task-sequential.md) · [Workflow Logs](../../../workflow-logs.md)

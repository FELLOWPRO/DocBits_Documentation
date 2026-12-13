# Document Operator for Sub-Organizations

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_sub_org_is_isnot_v2.png" alt="Workflow card Document: Document Operator part of suborganization Sub-Org, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/en.mp4" %}

**Video:** Card: Document part of a sub-organisation · 0:42 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Document part of a sub-organisation** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/en.mp4#t=0.25)

The card Document part of a sub-organisation checks which sub-organisation a document belongs to. Choose is or is not, and then the sub-organisation, for example Munich plant.

**Exactly one sub-organisation** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/en.mp4#t=16.65)

The card compares exactly this sub-organisation. If the document has no sub-organisation, the card takes its error exit. To check several sub-organisations at once, use the card in one of the following sub-organisations.

**Example: invoices of one plant** · [0:32](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/en.mp4#t=32.45)

For example, invoices of the Munich plant go to the accounting team in Munich. Documents of other sub-organisations do not reach this step.

</details>

## Purpose:

This workflow card evaluates whether a document is part of a specific sub-organization. Based on this evaluation, the workflow can either continue or trigger different actions depending on whether the document is associated with the specified sub-organization or not.

## Components of the Card:

1. **Operator**
   * **Description:** Defines whether the document must be part of the specified sub-organization or not.
   * **Options:**
     * **Is:** The document must be part of the specified sub-organization for the condition to be true.
     * **Is Not:** The document must not be part of the specified sub-organization for the condition to be true.
2. **Sub-org**
   * **Description:** Specifies the sub-organization to which the document should be compared.
   * **Detail:** This should match the sub-organization identifier. The comparison checks if the document belongs to the specified sub-organization.

## Functionality:

* **Condition Evaluation:** The system evaluates whether the document is part of the specified sub-organization. This evaluation checks the document's sub-organization against the one provided by the user.
* **Action Execution:**
  * **True Condition:**\
    If the document is part of the specified sub-organization, the workflow continues with the true condition. This could trigger further actions, such as routing the document to a specific department, applying sub-organization-specific rules, or enabling features tailored to that sub-organization.
  * **False Condition:**\
    If the document is not part of the specified sub-organization, the workflow continues with the false condition. This allows for executing alternative actions, such as sending notifications, halting the workflow, or applying general rules outside of the sub-organization's scope.

## Setup and Configuration:

* Users configure the card by selecting the document field that holds the sub-organisation and naming the sub-organisation to check against. The operator is then chosen from a dropdown list to define whether the document must be part of or not part of that sub-organisation. Finally, users set the continue condition (true or false), which dictates the next step in the workflow.

## Conclusion:

The **Document Operator for Sub-Organizations** workflow card runs actions only for documents that belong to a particular sub-organisation. Rules that differ per plant or per legal entity can therefore live in one workflow.

<!-- workflow-card-practical-example-20261021 -->

## Practical example

**When to use:** Route documents belonging to one business unit.

**Configuration:** Select suborganization `Demo North` and the equals operator.

**Expected result and counterexample:** A document in `Demo North` passes. A document in `Demo South` fails.

This is an illustrative configuration and expected outcome. Use fields, users and groups configured in your test organization; it is not a claim that this example was executed.

**Related guides** · [Understand and configure workflow cards](../../../workflow-learning-path/card-reference-standard.md) · [Workflow Logs](../../../workflow-logs.md)

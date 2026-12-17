# Set Checkbox to

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_set_boolean_field_v2.png" alt="Workflow card Document Field: Set checkbox Field Name to Boolean, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-checkbox/v1/en.mp4" %}

**Video:** Card: Set checkbox · 0:43 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-checkbox/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Set checkbox** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-checkbox/v1/en.mp4#t=0.25)

The card Set checkbox ticks or clears a checkbox field of the document. Choose the field, for example Special handling, and whether it should be checked.

**Checked or not checked, then saved** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-checkbox/v1/en.mp4#t=17.183)

The card writes the value and saves the document, even if the checkbox was empty before. If the field is not a checkbox, for example an amount, the card takes its error exit. To switch a checkbox to the opposite value, use the card Invert checkbox.

**Example: tick Special handling** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-checkbox/v1/en.mp4#t=33.083)

For example, when the supplier needs special handling, the workflow ticks Special handling, and the validator sees it on the document.

</details>

## **Purpose:**

This workflow card is designed to set a checkbox field to a specified value (true or false) based on the conditions defined in the **"When"** and **"And"** sections. It provides a simple yet effective way to automate checkbox updates when certain criteria are met, ensuring streamlined document processing.

## **Components of the Card:**

1. **Field Name:**
   * **Description**: Specifies the field where the checkbox will be set.
   * **Detail**: The checkbox field to be updated is identified by the field name.
2. **Boolean**
   * **Description**: Defines the value that the checkbox field will be set to when the conditions in the **Where** and **And Sections** are both true.
   * **Options**:
     * **True**: The checkbox will be set to **true** if the conditions are met.
     * **False**: The checkbox will be set to **false** if the conditions are met.

## **Functionality:**

* **Condition Evaluation**: The system evaluates the conditions in both the **"When"** and **"And"** sections.
* **Action Execution**: If both the **"When"** and **"And"** evaluate to true, the checkbox field will be updated to the specified value (true or false). If either condition is false, no actions are taken, and the checkbox remains as it was.

## **Setup and Configuration:**

To configure this card, users need to:

1. **Specify the target checkbox field** that will be set to true or false when the conditions are met.
2. **Choose the value (true or false)** that the checkbox will be set to upon condition evaluation.
3. The card only executes its action if both conditions in the **"When"** and **"And"** are evaluated as true.

## **Conclusion:**

The **"Set Checkbox"** workflow card is a simple and effective automation tool to update checkbox fields based on specific conditions. By ensuring both **"When"** and **"And"** are met, it allows users to automate processes and reduce manual intervention, ensuring smoother and more efficient document processing.

<!-- workflow-card-practical-example-20261021 -->

## Practical example

**When to use:** Mark a successful validation with an explicit flag.

**Configuration:** Select checkbox field `review_complete` and set it to `true`.

**Expected result and counterexample:** The field becomes checked. Run the action with `false` in a separate test when you need to clear the flag.

This is an illustrative configuration and expected outcome. Use fields, users and groups configured in your test organization; it is not a claim that this example was executed.

**Related guides** · [Choose Field is, Docfield is or Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Understand and configure workflow cards](../../../workflow-learning-path/card-reference-standard.md)

# Decision Trees

{% embed url="https://youtu.be/omFWSkSjlL0" %}
How to Create a Decision Tree in DocBits (Conditions, Policies, Testing & Export)
{% endembed %}

## Overview

A Decision Tree is a rule table: you describe conditions on document fields (for example *Total Amount <= 1000*) and what should come back when the conditions are true (for example a user or a group). DocBits evaluates the rules for a document and returns the result, so you can automate routing and assignment decisions without scripting. A common use is choosing the approval group for an invoice based on its amount.

Decision Trees are used from workflows: a workflow card can ask a decision tree for a user or group, for example to assign a task. See [Workflow](../../../workflow/README.md).

Open the page from **Settings → Document Processing → Decision Trees**. Only administrators can see it.

#### Key Components

* **Decision Tree List**: This is the main interface where all existing decision trees are listed. Each decision tree can be associated with a specific document type such as an `INVOICE` or `QUOTE`.
* **Decision Tree Designer**: This interface allows for the creation and editing of decision trees, where you can define rules, operators, and actions to be taken when certain conditions are met.

## Decision Tree Interface

#### Decision Tree List

The Decision Tree list displays all the configured decision trees.

<figure><img src="../../../../.gitbook/assets/site-extra-decision-trees-en.png" alt="Decision-tree list with organization names and values hidden. Masked rows do not indicate an empty list."><figcaption><p>Decision-tree list with organization names and values hidden. Masked rows do not indicate an empty list.</p></figcaption></figure>

Each entry shows:

| Column               | Description                                                      |
| -------------------- | ---------------------------------------------------------------- |
| **Name**             | The name of the decision tree. Click it to open the Designer.    |
| **Document Type**    | The document type the tree applies to (e.g. `INVOICE`, `QUOTE`). |
| **Last Modified By** | The user who last edited the tree.                               |
| **Last Modified At** | Timestamp of the last change.                                    |
| **Actions**          | Three-dot menu to edit, copy, export or delete the tree.         |

#### Creating a Decision Tree

1. Click **+ Add Decision Tree** in the top-right corner.
2. Enter a **Name** and select the **Document Type**.
3. Use the Decision Tree Designer (below) to define conditions, policies and results.

#### Importing a Decision Tree

Click **Import Decision Tree** to upload a previously exported decision tree file (JSON format). This is useful for copying a tree between organisations or environments.

## Decision Tree Designer

The Decision Tree Designer allows you to configure rules that govern how decisions are made.

### **Components of the Decision Tree Designer**

* **Select Decision Tree Policy**: Chooses how several matching rules are combined into one result. This is required; a tree cannot be saved without a policy. See [Decision Tree Policy](#decision-tree-policy).
* **Rules**: Each rule is one row. It consists of conditions and a result.
* **Select Source**: This dropdown allows you to specify the source field to evaluate.
* **Select Operator**: Defines the logic operator (e.g., `<=`, `>=`, `=`, `!=`) to be applied to the source field.
* **Result**: Defines the outcome that is returned when all conditions of the row are met. For each result column you choose a **Return Type**:

| Return Type | What the rule returns |
| --- | --- |
| **Return Value** | A fixed value that you type in. |
| **Return User** | A user. If several users are returned, only the first one is assigned. |
| **Return Group** | A group. |
| **Priority** | A priority number, used by the Priority policy. |
| **Return Document Field** | The value of a selected document field. |
| **Set Document Field** | Writes a value into a selected document field. |

* **Add New Row**: Allows you to add additional rules to the decision tree.

### Example of a Decision Tree Configuration

This decision tree evaluates the **Total Amount** field and assigns the document to different groups based on predefined conditions. Each rule compares the total amount against a specific value, and based on which condition is true, the corresponding **Group** is returned.

| Rule | Condition | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

The example above evaluates the **Total Amount** field. The figure below shows a tree that evaluates two conditions, **Total Amount** and **Warehouse Status**. It uses thresholds on the total amount to define which group is returned, with the additional distinction of whether the warehouse is designated as "Warehouse Main," "Warehouse Sub," or "Not Warehouse Main."

<figure><img src="../../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Decision Tree Example Warehouse Status"><figcaption></figcaption></figure>

How several matching rules are combined depends on the policy you choose (see below). Note that with the example above, an amount of 800 matches all three rules, so the policy decides which group is returned.

## Decision Tree Policy

The Decision Tree Policy defines how multiple rules within a decision tree are processed. Choose the policy in **Select Decision Tree Policy** at the top of the designer.

| If you want to... | Use |
| --- | --- |
| Make sure that exactly one rule can match, and treat anything else as an error | [Unique](unique-policy.md) |
| Take the first matching rule from the top | [First](first-policy.md) |
| Let each rule carry a priority and take the best one | [Priority](priority-policy.md) |
| Add up values of all matching rules | [Collect (sum)](collect-sum-policy.md) |
| Get the smallest or largest value, or the number of matching rules | [Collect (min/max/count)](collect-min-max-count-policy.md) |
| Get the results of all matching rules as a list, in rule order | [Rule Order](rule-order-policy.md) |
| Accept several matching rules only if they all return the same result | [Any](any-policy.md) |
| Find a chain of two approvers through the requisitioner | [First & Adjacent](first-and-adjacent-policy.md) |

You can choose from these policies:

* [Unique Policy](unique-policy.md)
* [First Policy](first-policy.md)
* [Priority Policy](priority-policy.md)
* [Collect (sum) Policy](collect-sum-policy.md)
* [Collect (min/max/count) Policy](collect-min-max-count-policy.md)
* [Rule Order Policy](rule-order-policy.md)
* [Any Policy](any-policy.md)
* [First & Adjacent Policy](first-and-adjacent-policy.md)
* **First & Next**: returns the result of the first matching rule and the result of the rule directly below it.

## **Testing the Decision Tree**

**Overview:** The decision tree designer includes a test feature to validate the logic of the configured rules. This feature allows users to test the decision tree by providing specific input values for the selected fields.

**Steps to Use the Test Feature:**

1.  **Locate the Test Button:**

    * In the decision tree designer, find the **Test** button.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_button.png" alt="Decision Tree Test Button" width="563"><figcaption></figcaption></figure>
2.  **Open the Test Popup:**

    * Click the **Test** button.
    * A popup window will appear, providing input fields corresponding to the criteria used in the decision tree.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_popup.png" alt="Decision Tree Test Popup" width="421"><figcaption></figcaption></figure>
3. **Provide Input Values:**
   *   Enter values into the input fields to simulate a real-world scenario.

       <figure><img src="../../../../.gitbook/assets/decision_tree_test_input.png" alt="Decision Tree Test Input" width="428"><figcaption></figcaption></figure>
4.  **Evaluate the Results:**

    * After entering the inputs, the tree processes them based on the chosen policy.
    * The system highlights the rule(s) that match the provided inputs.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_result.png" alt="Decision Tree Test Result" width="563"><figcaption></figcaption></figure>
5. **Review Feedback for No Match:**
   * If no rule is highlighted, the system will display feedback explaining why no rule matched.
   * Use this feedback to adjust inputs or review the tree's configuration for potential issues.

## Export and Save

* **Save**: Saves the current configuration of the decision tree.
* **Export**: Allows you to export the decision tree configuration, which can then be imported into another environment or used for backup purposes.

## Use Cases

* **Approval workflows** — route invoices to different approvers based on amount thresholds (for example, amounts over 10,000 require manager approval).
* **Validation rules** — automatically validate field values and flag documents that do not meet the configured criteria.
* **Sequential assignment** — assign documents to users in a specific order based on conditions.

# Compare In

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_regex_v1.png" alt="Workflow card Table: Compare in Table Name: Column Name Operator Column Name if Dependency Column Name matches Python regex pattern Search Pattern, version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_regex_v2.png" alt="Workflow card Table: Compare in Table Name: Column Name Operator Column Name if Dependency Column Name matches Python regex pattern Search Pattern, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Purpose:**

This DocBits card performs a comparison between two columns in a specified table, allowing users to set conditions based on values in each column. Additionally, this card includes a dependency feature, where the comparison takes place only if at least one value in a third column matches a specified Python regex pattern. This setup is useful for conditional checks that depend on multiple data points within a dataset.

## **Functionality:**

* **Column Comparison with Dependency:** The card compares values in two specified columns based on a set condition, which is only applied if at least one value in a third "dependency" column matches a defined Python regex pattern.
* **Operators:** Users can choose the following operators for the column comparison:
  * **Equals (=):** Checks if values in the two columns are exactly equal.
  * **Not Equals (≠):** Ensures values in the two columns are not equal.
  * **Greater Than (>):** Confirms that values in the first column are greater than those in the second column.
  * **Greater or Equals (≥):** Ensures values in the first column are greater than or equal to those in the second column.
  * **Less Than (<):** Checks if values in the first column are less than those in the second column.
  * **Less or Equals (≤):** Ensures values in the first column are less than or equal to those in the second column.
* **Regex Dependency:** This card includes a dependency feature that allows users to define a regex pattern for a third column. The comparison condition is only applied if at least one value in the dependency column matches the regex pattern.

## **Usage:**

This card is particularly useful in scenarios where complex conditional logic is required, such as quality checks that depend on relationships between data points, with additional conditions based on data formatting or specific patterns.

***

## **Example Scenario:**

* A user configures the card to compare the "Quantity" and "Threshold" columns in a "Stock" table with the condition **Quantity ≥ Threshold**. This comparison only takes place if the "Item Code" column matches the regex pattern for specific code formats, such as **^A\d{3}$** (indicating an item code starting with "A" followed by three digits).

By using the "Conditional Column Comparison" card, organizations can create advanced, pattern-dependent comparisons within datasets, enabling fine-tuned data processing and enhanced accuracy in conditional workflows.

**Related guides** · [P1: Calculate table columns and check regex dependencies](../../../workflow-learning-path/table-calculations.md) · [Choose Field is, Docfield is or Compare two Fields](../../../workflow-learning-path/field-conditions.md)

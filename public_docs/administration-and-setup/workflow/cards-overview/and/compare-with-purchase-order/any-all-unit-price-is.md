# Any / All Unit Price is

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_to_po_unit_price_v2.png" alt="Workflow card Compare with Purchase Order: Any/All unit price is Operator to purchase order, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_to_po_unit_price_v3.png" alt="Workflow card Compare with Purchase Order: Any/All unit price is Operator to purchase order, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_to_po_unit_price_v4.png" alt="Workflow card Compare with Purchase Order: Any/All unit price is Operator to purchase order, compare as Comparison Data, version 4" width="634"><figcaption><p>Version 4</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_to_po_unit_price_v5.png" alt="Workflow card Compare with Purchase Order: Any/All unit price is Operator to purchase order, with tolerance of Tolerance Amount Tolerance Type, compare as Comparison Data, version 5" width="634"><figcaption><p>Version 5</p></figcaption></figure>

## **Purpose:**

This workflow card is used to compare the unit price in a document against the unit price in a purchase order, ensuring that prices align within defined tolerance levels. The comparison can trigger actions if the unit price does not meet expectations. **Version 4** adds more flexibility by allowing users to choose different entities for comparison, providing a deeper level of control over pricing and procurement processes.

## **Components of the Card:**

1. **Any / All:**
   * **Description**: Defines whether the condition applies to any or all instances where the unit price is compared.
   * **Options**:
     * **Any**: The condition is met if any unit price meets the specified comparison condition.
     * **All**: The condition is met only if all unit prices meet the specified comparison condition.
2. **Operator:**
   * **Description**: Defines the condition for comparing the unit price against the specified value.
   * **Options**:
     * **Equals (=)**: Verifies if the unit price matches the specified value.
     * **Not Equals (≠)**: Ensures the unit price is different from the specified value.
     * **Greater Than (>)**: Verifies if the unit price is greater than the specified value.
     * **Greater or Equals (≥)**: Verifies if the unit price is greater than or equal to the specified value.
     * **Less Than (<)**: Verifies if the unit price is less than the specified value.
     * **Less or Equals (≤)**: Verifies if the unit price is less than or equal to the specified value.

## **Additional Components in Version 4:**

**Comparison Type:**

* **Description**: Allows users to choose what entities will be compared in addition to the unit price.
* **Options**:
  * **Purchase Order to Document**: Compares the unit price in the purchase order with the unit price in the document.
  * **Received to Document**: Compares the received-side amount derived from the matched purchase order with the document-side amount.
  * **Purchase Order to Received**: Compares the purchase-order side with the derived received-side amount.

## **Functionality:**

* **Condition Evaluation:** The system compares the unit price in the document to the unit price in the purchase order (or other selected entity, in Version 4) based on the selected operator. If the comparison is true, the workflow proceeds according to the next steps, either triggering approval or stopping the process.
* **Action Execution:**
  * **True Condition**: If the condition evaluates to true (e.g., unit price in the document is greater than the specified value), the workflow will proceed with the true action (e.g., approval, document processing).
  * **False Condition**: If the condition evaluates to false (e.g., unit price in the document does not meet the comparison), the workflow will not proceed.

## **Setup and Configuration:**

* **Version 3 Setup:** Users configure the card by selecting the unit price in the document, choosing the appropriate operator to define how the unit price will be compared to the specified value, and setting the value to compare against. Additionally, users select whether the condition applies to any or all instances of the unit price comparison.
* **Version 4 Setup:** In Version 4, users have the additional option to select the Comparison Type. This allows them to define the entities to compare, such as Purchase Order to Document, Received to Document, or Purchase Order to Received. This enhances the flexibility of the card to compare unit prices in more complex scenarios.

## **Example Scenario:**

*   **Version 3 Example:**

    An invoice shows a unit price of $50. The related purchase order has a unit price of $45. The card compares the two unit prices using the "Greater Than" operator. Since the unit price in the document ($50) is greater than the unit price in the purchase order ($45), the workflow will trigger the true condition (e.g., send the document for review).
* **Version 4 Example:**\
  An invoice shows a unit price of $50, and the related purchase order authorized a unit price of $45. Additionally, the received quantity is 60 units. With the **Comparison Type** *Purchase Order to Document* and the "Greater Than" operator, the card compares the document unit price ($50) with the purchase order unit price ($45). Since $50 is greater than $45, the workflow triggers the true condition, and the document is flagged for further review.

## **Conclusion:**

Version 3 of the "Unit Price Comparison" workflow card is designed to ensure that unit prices in documents align with those in purchase orders, triggering actions based on defined conditions. Version 4 extends this functionality by introducing more complex comparison options, such as comparing purchase orders to documents, received quantities to documents, and purchase orders to received quantities. This added flexibility allows organizations to handle more sophisticated pricing and procurement scenarios, improving control and accuracy in their workflows.

## Version 5 and comparison direction

Version 5 includes Any/All, operator, tolerance amount, tolerance type and comparison-side selection. Newer releases offer both directions of the document, purchase-order and received-data comparisons. The reference side determines the base of a percentage tolerance. See [PO comparison versions](../../po-comparison-versions-guide.md) for all six options, migration of saved cards and test examples.

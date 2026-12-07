# Case 14: Charge Line - Charge Per Unit Outside Tolerance (Approved)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

The charge per unit is outside tolerance but has been approved.

## Action:

The example mapping accepts the charge per unit and applies the approved charges, processing the transaction accordingly.

## Example:

* **Purchase Order (PO):**
  * Charge Per Unit: $4.50
  * Quantity: 1,000 units
  * Total Charge Amount: $4,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.00 — 11.11% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 1,000 units
  * Total Charge Amount: $5,000.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±5%

Since the charge per unit ($5.00) is outside the acceptable tolerance range of 5% but has been approved, the example mapping does the following:

1. **Accept the Approved Charge Per Unit:** The example mapping accepts the invoiced charge per unit of $5.00 as it has been approved despite exceeding the tolerance limit.
2. **Process the Transaction:** The example mapping processes the invoice using the approved charge per unit and the quantity:
   * **Total Charge Amount = Quantity × Approved Charge Per Unit**
   * **Total Charge Amount = 1,000 units × $5.00 = $5,000.00**
3. **Finalize the Invoice:** The example mapping processes the transaction with the approved charges, reflecting the total amount of $5,000.00.

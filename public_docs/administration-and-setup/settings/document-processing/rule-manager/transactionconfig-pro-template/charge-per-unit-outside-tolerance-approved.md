# Case 14: Header Charge - Charge Per Unit Outside Tolerance (Approved)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

The header charge per unit is outside tolerance but has been approved.

## Action:

The example mapping processes the approved charge per unit, applying it to the transaction.

## Example:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $2.50
  * Quantity: 2,000 units
  * Total Header Charge Amount: $5,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.00 — 20% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 2,000 units
  * Total Header Charge Amount: $6,000.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Since the header charge per unit ($3.00) exceeds the acceptable tolerance range of 5% but has been approved, the example mapping does the following:

1. **Accept the Approved Header Charge Per Unit:** The example mapping accepts the invoiced header charge per unit of $3.00 as it has been approved despite exceeding the tolerance limit.
2. **Process the Header Charge:** The example mapping processes the invoice using the approved charge per unit and the quantity:
   * **Total Header Charge Amount = Quantity × Approved Header Charge Per Unit**
   * **Total Header Charge Amount = 2,000 units × $3.00 = $6,000.00**
3. **Finalize the Invoice:** The example mapping processes the transaction with the approved charges, reflecting the total amount of $6,000.00.

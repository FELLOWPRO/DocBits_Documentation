# Case 8b, 9b: Quantity Outside Tolerance (Approved), Unit Price Outside Tolerance (Approved)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

Both the quantity and unit price are outside the tolerance range but have been approved.

## Action:

The example mapping processes the transaction using the invoice values for both quantity and unit price, applying any necessary adjustments or line charges.

## Example:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $25.00 per unit
  * Total Amount: $5,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; approved.
  * Unit Price: $27.00 per unit — 8% above the PO value, outside the configured ±2% tolerance; approved.
  * Total Amount: $5,940.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Since both the quantity (220 units) and unit price ($27.00) are outside the acceptable tolerance limits but have been approved, the example mapping does the following:

1. **Accept the Approved Quantity:** The example mapping accepts the invoiced quantity of 220 units as it has been approved despite being outside the tolerance range.
2. **Accept the Approved Unit Price:** The example mapping accepts the invoiced unit price of $27.00 per unit as it has been approved despite being outside the tolerance range.
3. **Calculate the Total Amount:** The example mapping calculates the total amount based on the approved invoice values:
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 220 units × $27.00 per unit = $5,940.00**
4. **Apply Necessary Adjustments or Line Charges:** If applicable, the example mapping may apply any additional line charges or adjustments based on the organization's policies for handling approved variances.
5. **Process the Invoice:** The example mapping processes the invoice using the approved values for both quantity and unit price, finalizing the transaction at the total amount of $5,940.00.

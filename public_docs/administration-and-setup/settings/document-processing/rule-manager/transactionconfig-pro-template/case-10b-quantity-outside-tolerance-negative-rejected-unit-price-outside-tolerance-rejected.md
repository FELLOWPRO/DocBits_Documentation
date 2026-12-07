# Case 10b: Quantity Outside Tolerance (Negative Rejected), Unit Price Outside Tolerance (Rejected)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

Both the quantity and unit price are outside tolerance, and neither has been approved.

## Action:

The example mapping rejects the invoice data, adjusts the values to match the purchase order, and, where the export mapping provides for it, maps the difference to a debit or credit note.

## Example:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Since both the quantity (140 units) and unit price ($33.00) are outside the acceptable tolerance limits and neither has been approved, the example mapping does the following:

1. **Reject the Invoice Data:** The example mapping does not accept the invoiced quantity or unit price due to their deviation from the tolerance limits.
2. **Adjust the Quantity:** The example mapping adjusts the quantity to match the original purchase order quantity.
   * Adjusted Quantity = 150 units (from PO)
3. **Adjust the Unit Price:** The example mapping adjusts the unit price to match the original purchase order unit price.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Recalculate the Total Amount:** The example mapping recalculates the total amount using the adjusted quantity and unit price:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Map the Difference:** Because the original invoice total was higher than the corrected total, the overcharged amount can be mapped to a debit or credit note if the export mapping provides for it.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **Process the Invoice:** The example mapping processes the invoice with the corrected total amount of $4,500.00 and, where mapped, handles the $120.00 overcharge as a debit or credit note.

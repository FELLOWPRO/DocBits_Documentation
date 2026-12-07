# Case 7: Quantity Within Tolerance, Unit Price Outside Tolerance (Positive Rejected)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

The quantity is within tolerance, but the unit price exceeds the acceptable range (positive tolerance) and is not approved.

## Action:

The example mapping rejects the invoice unit price, adjusts it to match the purchase order, and, if the export mapping provides for it, maps the overcharged amount to a debit or credit note.

## Example:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $15.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 198 units — 1% below the PO value, within the configured ±2% tolerance.
  * Unit Price: $17.00 per unit — 13.33% above the PO value, outside the configured ±1% tolerance; rejected.
  * Total Amount: $3,366.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±2%
  * Unit Price Tolerance: ±1%

Since the quantity (198 units) is within the acceptable tolerance range but the unit price ($17.00) exceeds the acceptable tolerance and is not approved, the example mapping does the following:

1. **Reject the Invoice Unit Price:** The example mapping does not accept the invoiced unit price of $17.00.
2. **Adjust the Unit Price:** The example mapping adjusts the unit price to match the original purchase order unit price.
   * Adjusted Unit Price = $15.00 (from PO)
3. **Calculate the Corrected Total Amount:** Using the adjusted unit price, the example mapping recalculates the total amount.
   * **Corrected Total Amount = Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 198 units × $15.00 per unit = $2,970.00**
4. **Map the Difference:** If the export mapping provides for it, the overcharged amount can be mapped to a debit or credit note.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $3,366.00 - $2,970.00 = $396.00**
5. **Process the Invoice:** The example mapping processes the invoice with the corrected total amount of $2,970.00 and, where mapped, handles the $396.00 overcharge as a debit or credit note.

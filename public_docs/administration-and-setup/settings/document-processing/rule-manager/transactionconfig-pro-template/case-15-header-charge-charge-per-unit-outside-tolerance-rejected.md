# Case 15: Header Charge - Charge Per Unit Outside Tolerance (Rejected)

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

The header charge per unit is outside tolerance and has not been approved.

## Action:

The example mapping adjusts the header charge to match the purchase order, processing the transaction accordingly, and, where the export mapping provides for it, mapping the difference to a debit or credit note.

## Example:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $4.00
  * Quantity: 1,500 units
  * Total Header Charge Amount: $6,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $5.00 — 25% above the PO value, outside the configured ±5% tolerance; rejected.
  * Quantity: 1,500 units
  * Total Header Charge Amount: $7,500.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Since the header charge per unit ($5.00) exceeds the acceptable tolerance range of 5% and has not been approved, the example mapping does the following:

1. **Reject the Invoiced Header Charge Per Unit:** The example mapping does not accept the invoiced header charge per unit of $5.00 due to the variance exceeding the tolerance limit.
2. **Adjust the Header Charge Per Unit:** The example mapping adjusts the charge per unit to match the original purchase order or the approved charge per unit:
   * Adjusted Header Charge Per Unit = $4.00 (from PO)
3. **Recalculate the Total Header Charge Amount:** The example mapping recalculates the total charge amount based on the adjusted charge per unit:
   * **Corrected Total Header Charge Amount = Quantity × Adjusted Header Charge Per Unit**
   * **Corrected Total Header Charge Amount = 1,500 units × $4.00 = $6,000.00**
4. **Map the Difference:** Because the original invoice total was higher than the corrected total, the overcharged amount can be mapped to a debit or credit note if the export mapping provides for it:
   * **Overcharged Amount = Original Invoice Total - Corrected Total Header Charge Amount**
   * **Overcharged Amount = $7,500.00 - $6,000.00 = $1,500.00**
5. **Process the Invoice:** The example mapping processes the invoice with the corrected total charge amount of $6,000.00 and, where mapped, handles the $1,500.00 overcharge as a debit or credit note.

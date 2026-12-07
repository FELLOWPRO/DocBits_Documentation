# Tax Lines

{% hint style="info" %}
This is an illustrative example of a configured mapping, not a default behavior. Actual results depend on your active rules, export mapping and approval decisions. See the [overview](README.md).
{% endhint %}

## Scenario:

Handles discrepancies in tax amounts between the invoice and purchase order.

## Action:

The example mapping adjusts the tax lines according to the approved tax rates and amounts. Check the result against your applicable tax requirements.

## Example:

* **Purchase Order (PO):**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 8%
  * Expected Tax Amount: $800.00
  * Total Amount with Tax: $10,800.00
* **Invoice Received:**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 10% (discrepancy)
  * Invoiced Tax Amount: $1,000.00
  * Total Amount with Tax: $11,000.00

Since the tax rate on the invoice (10%) differs from the expected tax rate (8%) and is not approved, the example mapping does the following:

1. **Reject the Invoiced Tax Rate:** The example mapping does not accept the 10% tax rate because it does not match the approved rate in the purchase order.
2. **Adjust the Tax Rate:** The example mapping adjusts the tax rate to match the approved rate from the purchase order.
   * Adjusted Tax Rate = 8% (from PO)
3. **Recalculate the Tax Amount:** The example mapping recalculates the tax amount based on the adjusted tax rate:
   * **Corrected Tax Amount = Subtotal Amount × Adjusted Tax Rate**
   * **Corrected Tax Amount = $10,000.00 × 8% = $800.00**
4. **Recalculate the Total Amount:** The example mapping recalculates the total amount including tax:
   * **Corrected Total Amount with Tax = Subtotal Amount + Corrected Tax Amount**
   * **Corrected Total Amount with Tax = $10,000.00 + $800.00 = $10,800.00**
5. **Map the Difference:** If the export mapping provides for it, the overcharged tax can be mapped to a credit or debit note:
   * **Overcharged Tax = Original Invoice Tax Amount - Corrected Tax Amount**
   * **Overcharged Tax = $1,000.00 - $800.00 = $200.00**
6. **Process the Invoice:** The example mapping processes the invoice with the corrected tax amount of $800.00 and the total amount of $10,800.00, and, where mapped, handles the $200.00 tax discrepancy as a credit or debit note.

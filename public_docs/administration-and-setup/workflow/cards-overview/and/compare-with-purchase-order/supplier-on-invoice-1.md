---
hidden: true
---

# Supplier on Invoice

<figure><img src="../../../../../.gitbook/assets/image (1) (1).png" alt="Compare with Purchase Order card reading Supplier on Invoice, Operator placeholder, Supplier on Purchase Order"><figcaption></figcaption></figure>

## **Purpose**

This DocBits card allows detailed comparison, comparing the supplier of the invoice and that of the order confirmation. It should be ensured that the supplier who issued the invoice is the same as the one in the order confirmation.

## **Functionality:**

* **Supplier on Invoice Supplier on Purchase Order:** This card checks whether the supplier in the invoice is the same as in the order confirmation or not.
* **Operator Value:** Users can set specific conditions such as: Is the supplier who issued the invoice the same as in the PO or not. Available operators include:
  * **Is (=):** Checks whether the supplier in the invoice matches the supplier in the order confirmation.
  * **Is not (≠):** Ensures that the supplier who issued the invoice is the same as in the order confirmation.

## **Usage:**

This Card is helpful to ensure the entire process is handled with the same supplier and everything fits together. This ensures that if there are discrepancies, attention is drawn to checking these discrepancies and not paying the invoice to an incorrect supplier who has nothing to do with the order and order confirmation.

## **Example Scenario:**

* An order is placed, then the order confirmation comes and then the invoice is issued. The entire ordering process is carried out with one supplier. If this is not the case, the card can immediately determine that there are discrepancies between the suppliers and thus ensures that no incorrect payments are made and that the invoice is only made with the supplier who was also involved in the entire process.

By using the “Supplier on Invoice … Supplier on Purchase Order” card, companies can automate the verification of suppliers who issue invoices and the associated order confirmations.

**Related guides** · [Make tolerance and PO reference direction explicit](../../../workflow-learning-path/tolerances-and-po.md) · [PO Matching Cards - Complete Guide](../../po-matching-complete-guide.md)

---
description: >-
  Explore the step-by-step workflow for material ordering, goods receipt, and
  invoice processing with INFOR ERP and DocBits integration. Effective supplier
  and document management in one.
---

# Material Ordering and Processing Workflow

This document outlines the workflow for ordering materials from suppliers, receiving goods, and processing invoices with integration between suppliers, INFOR ERP system, and DocBits for document management.

### Process Overview

1. **Ordering Materials**
   * Initiate order with the supplier.
   * Send the order to the supplier through INFOR.
2. **Receiving Order Confirmation**
   * Supplier confirms the receipt of the order.
   * Creation and sending of order confirmation.
3. **Goods Receipt and Inspection**
   * Receive goods from the supplier.
   * Post goods receipt in INFOR and check against the delivery bill.
4. **Invoice Processing**
   * Receive invoice and send to DocBits for processing.
   * Check and verify invoice details with order and goods receipt.
5. **Final Steps**
   * Archive the order and related documents in DocBits.
   * Update INFOR with transaction details for financial accounting.

### Decision Points and Actions

* **Does the received goods match the order?**
  * Yes: Proceed with invoice processing.
  * No: Manual check and update required.
* **Is the invoice correct according to the goods received and order details?**
  * Yes: Complete the transaction and update financial records.
  * No: Further examination and corrections needed.

### Integration Points

* **INFOR ERP**: Main system for order processing, goods receipt, and financial accounting.
* **DocBits**: Document management for processing and archiving invoices and order confirmations.

### Notes

* Ensure all documents are verified and archived for record-keeping.
* Discrepancies in order or invoice details must be resolved promptly to avoid delays.

<figure><img src="../../../.gitbook/assets/embed.svg" alt="Swimlane process diagram of ordering materials from suppliers across Purchasing-INFOR, DocBits, IDM and Supplier lanes"><figcaption></figcaption></figure>

**Related guides** · [When does my workflow run?](../workflow-learning-path/workflow-execution-model.md) · [Diagnose workflow problems systematically](../workflow-learning-path/workflow-troubleshooting.md)

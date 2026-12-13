# PO Shipment Order Setting

## **Overview**

The **PO Shipment Order** section provides a breakdown of delivery and invoicing status for matched Purchase Order items. It helps when a purchase order is delivered and invoiced in several parts: you see per item how much has been shipped, how much has been invoiced and how much is still open for invoicing. This section appears within the **Purchase Order Matching** screen when the feature is enabled.

## **How to Enable**

To activate this feature:

1. Go to **Settings** → **Module** → **Order & Finance** (sidebar group **Document Processing**). Only administrators can open this page.
2. Open the **Purchase Order** card (*PO Matching & Validation*); it is open when you arrive.
3.  Enable the **PO Shipment Order** switch. It is saved at once and applies to the whole organization.\
    \


    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207.png" alt="The Order &amp; Finance page with the open Purchase Order card; PO Shipment Order is the third switch, below PO dashboard." width="563"><figcaption><p>Settings → Module → Order &amp; Finance → Purchase Order</p></figcaption></figure></div>

The switch only adds the **PO Shipment Order** panel to the Purchase Order Matching screen; it changes no data and has no effect on export. The panel needs delivery data from your ERP, so it stays empty without it. The same card holds two related switches that work independently of it: **PO dashboard** adds a Purchase Order dashboard to the left menu, and **Shipment Order Dashboard** adds a Shipment Order dashboard to the left menu.

## **Where It Appears**

Once enabled, the PO Shipment Order section becomes visible in the Purchase Order Matching interface.

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="PO Shipment Order table with shipped, invoiced and open quantity, a 76 percent progress bar and the delivery date"><figcaption><p>The PO Shipment Order table in the Purchase Order Matching screen.</p></figcaption></figure>

### **PO Shipment Order – Field Descriptions**

* **Item ID**\
  Identifies the specific item in the purchase order.
* **Delivery Number**\
  Reference number for the shipment or delivery.
* **Shipped Quantity**\
  Quantity that has been delivered or received.
* **Invoiced Quantity**\
  Quantity that has already been invoiced.
* **Invoice Open Quantity**\
  Quantity still open for invoicing (calculated as _Shipped Quantity – Invoiced Quantity_).
* **Progress Bar and Percentage**
  * Shows how much of the shipped quantity has been matched with invoices.
  * Starts at 0% for new POs.
  * Updates cumulatively across multiple invoices.
  * Reflects total progress of invoiced vs. shipped items.
* **Promised Delivery Date**\
  The expected delivery date for the PO item.
*   **Late Indicator**

    Displays the number of days the delivery is late based on the **Promised Delivery Date**.

**Related guides** · [Module](README.md)

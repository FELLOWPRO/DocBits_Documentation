# Purchase order tolerance settings / Additional purchase order tolerance

Tolerances decide how far an invoice may differ from the purchase order before DocBits flags a mismatch. Small differences, for example a rounding difference in the unit price or a slightly higher freight charge, can then be accepted without manual work. This page covers the tolerances you set in the document type settings: **PO Tolerance Setting** (quantity and unit price) and **Additional PO Tolerance Setting** (freight, charges and tax).

## When these tolerances apply

These values are used when the switch **PO Tolerance Setting** is on. In that case the unit price and quantity tolerances come from the document type settings on this page and not from the rule set. Otherwise the tolerance of the matching rules applies. See [Purchase Order Matching Rules](purchase-order-matching-rules.md), which also shows a note on the rule diagram when the document type settings are in use.

## **Setting to configure Purchase Order Tolerances**

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card, open the **Purchase Order** section and find **PO Tolerance Setting**.

### **How It Works**

When enabled, this setting allows you to define tolerances for **Quantity** and/or **Unit Price**. These tolerances can be set either as a percentage or as a fixed value. This means that an invoice can deviate from the purchase order (PO) within the specified tolerance range without being flagged as a mismatch, providing flexibility while ensuring seamless processing.

{% hint style="info" %}
Tolerances work in both directions: the invoice value may be higher or lower than the PO value within the allowed range.
{% endhint %}

### **Setting It Up**

1. **Enable the Setting:**
   * Turn on the PO Tolerance Setting using the toggle button.
2. **Configure Tolerances:**
   * Two fields will appear:
     * One field for the **Quantity Tolerance Amount**.
     * One field for the **Unit Price Tolerance Amount**.
   * Behind each field, there is a dropdown menu where you can select the tolerance type:
     * **Percent:** a percentage of the purchase order value. The page accepts a percentage from 1 to 100 and shows an error outside that range.
     * **Value:** a fixed amount by which the value can differ. For the quantity this is a number of units, for the unit price an amount in the currency of the purchase order.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="The PO Tolerance Setting block with quantity and unit price tolerance"><figcaption><p>Quantity and unit price tolerance, each with an amount and a type (Percent or Value).</p></figcaption></figure>

### **Example Scenario:**

* Suppose the **Unit Price Tolerance** is set to **5%**.
* The purchase order includes two lines:
  * **Line 1:** Unit Price = **5.00**
  * **Line 2:** Unit Price = **2.00**
* On the invoice:
  * **Line 1:** The unit price is adjusted to **4.80** (**within** the 5% tolerance).
  * **Line 2:** The unit price is adjusted to **2.20** (**outside** the 5% tolerance).
* **Outcome:**
  * Line 1 is **not flagged** as a mismatch because 4.80 is within 5% of 5.00.
  * Line 2 **is flagged** as a mismatch because 2.20 exceeds the allowed 5% deviation from 2.00. The user is now required to take action to resolve the mismatch before the invoice can be processed further.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>The second line is highlighted because 2.20 exceeds the tolerance.</p></figcaption></figure>

## Setting to configure Additional Purchase Order Tolerance Settings

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the document type card, open the **Purchase Order** section and find **Additional PO Tolerance Setting**.

### **How It Works**

When enabled, this setting allows you to define tolerances for **Freight**, **Charges**, and/or **Tax**. These tolerances can be set either as a percentage or as a fixed value, enabling invoices to vary slightly from the PO values without being flagged as mismatches. With 5 % freight tolerance, for example, a freight charge of 10.40 on the invoice is accepted against 10.00 on the purchase order, whereas 10.60 is flagged.

{% hint style="info" %}
Just like the standard tolerance settings, these tolerances apply in both directions.
{% endhint %}

### **Setting It Up**

1. **Enable the Setting:**
   * Turn on the Additional PO Tolerance Setting using the toggle button.
2. **Configure Tolerances:**
   * Three fields will become visible:
     * One field each for the tolerance amounts for **Freight**, **Charges**, and **Tax**.
   * Each field has an accompanying dropdown menu where you can choose the tolerance type:
     * **Percent:** The tolerance is defined as a percentage.
     * **Value:** The tolerance is defined as a fixed amount.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Freight, charges and tax tolerance, each set to 5 percent.</p></figcaption></figure>

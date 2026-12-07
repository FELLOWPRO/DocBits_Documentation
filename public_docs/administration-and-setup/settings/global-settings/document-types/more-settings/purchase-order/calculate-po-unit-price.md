# Calculate PO unit price

## **Overview**

Normally DocBits compares the invoice price with the unit price that comes with the purchase order. With this setting, DocBits calculates the unit price of every purchase order line from the line's net amount and quantity instead. This is useful when the unit price in the purchase order (in Infor ERP / SAP) differs from the price on the invoice, for example because a discount is applied to the unit price in the purchase order while the invoice applies the discount to the net amount.

## **Activation Steps**

1.  Navigate to **Settings → Document Processing → Document Types**.

2.  Select the desired document type and click on **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-en.png" alt="Access to additional Invoice document-type settings."><figcaption><p>Access to additional Invoice document-type settings.</p></figcaption></figure>
3.  In the **Purchase Order** section, enable the option **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-en.png" alt="Purchase Order section of More Settings with the Calculate PO Unit Price option"><figcaption><p>The <strong>Calculate PO Unit Price</strong> option in the Purchase Order section.</p></figcaption></figure>

## How the price is calculated

Once the setting is activated, the unit price of a purchase order line is calculated as:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

where the **line amount** is chosen like this:

| Purchase order line carries                                                              | Line amount used                       |
| ---------------------------------------------------------------------------------------- | -------------------------------------- |
| a **net amount** that is greater than 0 and not above the line total | the net amount                         |
| no net amount, or a net amount above the line total                                      | the line **total**                    |
| no positive amount at all, or no positive quantity                                       | nothing is calculated, the PO price stays |

Why the net amount comes first: the ERP sends the net line amount and carries **tax and charges on top** in the line total. Dividing a taxed total by the quantity gives a gross unit price, and every invoice that is priced net would then show as _unit price under-matched_ although it is correct. The worked example below shows the difference.

A net amount that is **larger** than the line total cannot be a net amount, so the total is used in that case.

**Unit Price Per** is the quantity that the price refers to, for example 100 when a price is quoted per 100 pieces. A value of 0 or an empty value counts as 1.

{% hint style="info" %}
The calculated price is stored with the purchase order data on the document, and it is **recalculated every time the document is matched** (Auto PO Match, manual match, matching on save). A document that was matched before the setting was changed therefore picks up the new price on its next match — no reload of the purchase order is needed.
{% endhint %}

## Worked example

A purchase order line with quantity 9, net amount 879.84 and a line total of 954.63 (including 8.5 % tax), with Unit Price Per = 1:

| Amount basis | Calculation | Unit price |
| --- | --- | --- |
| Net line amount | 879.84 ÷ 9 × 1 | 97.76 |
| Total including 8.5% tax | 954.63 ÷ 9 × 1 | 106.07 |

Comparison with a net-priced invoice needs the net unit price of 97.76 in this example.

## Related settings

* [Purchase Order Matching Rules](purchase-order-matching-rules.md) — the rules compare the **effective** unit price, which is this calculated price when the setting is on.
* [Purchase Order Tolerance Settings](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — how much the invoice price may deviate from the calculated price.

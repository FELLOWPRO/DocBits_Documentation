# Due Date Calculation

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-en.png" alt="Due Date Calculation settings"><figcaption><p>Due Date Calculation settings</p></figcaption></figure>

The **Due Date Calculation** page (**Settings → Document Processing → Due Date Calculation**) controls how DocBits computes invoice due dates, discount (Skonto) due dates and payment terms from the payment-term codes found on invoices. For example, the code `N30` means net 30 days; the weekend setting below then decides what happens if the resulting date is a Saturday or Sunday. The discount due date follows the same logic from the discount terms (a discount, or *Skonto*, is a price reduction for early payment).

The **Invoice Due Date Calculation** card holds the general settings. Use **Save** in its header to store changes to these settings. Further down the page are the discount and payment-term mapping tables and a reference of the supported formats.

## Show Calculated Fields

Enable **Show Calculated Fields** to make the auto-calculated invoice fields — due date, discount due date, payment terms and AP assignment code — appear in Field Settings and as variables in Quick Search and email templates. Custom document types are never affected.

## Invoice Due Date Calculation

### Weekend Handling

Choose the **Weekend convention** to control how a due date that lands on a Saturday or Sunday is adjusted. This applies to **both** the invoice due date and the discount (Skonto) due date.

| Convention             | Effect                                                                    |
| ---------------------- | ------------------------------------------------------------------------- |
| **None**               | Keep the calendar date (no adjustment).                                   |
| **Following**          | Move Sat/Sun to the next Monday.                                          |
| **Preceding**          | Move Sat/Sun to the previous Friday.                                      |
| **Nearest**            | Saturday → Friday, Sunday → Monday.                                       |
| **Modified Following** | Next Monday, unless it crosses into the next month, then previous Friday. |

### AP Assignment Code

Select the **AP Assignment Code Field** to fill the AP assignment code of the invoice from the vendor's payment terms. The code can then be used to route invoices automatically, for example to different approvers or accounts payable groups, depending on the payment terms.

## Discount Term Overwrites

Use **Discount Term Overwrites** to define your own meaning for a discount code. A **Prefix** is the beginning of the code as it appears on the invoice. The mapping assigns this prefix a discount percentage and a number of days, instead of the standard reading of the code (see Supported formats). Click **Add Mapping** to add a row with **Prefix**, **Percentage** and **Days**. To change or remove an existing mapping, open its row menu (⋮) and choose **Edit** or **Delete**.

## Payment Term Overwrites

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-en.png" alt="Payment Term Overwrites"><figcaption><p>Payment Term Overwrites</p></figcaption></figure>

Use **Payment Term Overwrites** to define your own meaning for a payment-term code, for example a code that is specific to one supplier. A row assigns the code a term type, a number of days and a description. Click **Add Mapping** to add a row with **Code**, **Term Type**, **Days** and **Description**, and use the row menu (⋮) to **Edit** or **Delete** a mapping.

## Supported formats

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-en.png" alt="Supported payment-term and discount formats"><figcaption><p>Supported payment-term and discount formats</p></figcaption></figure>

DocBits recognises the following payment-term and discount-term codes.

**Supported Payment Term Formats**

| Format     | Example             | Meaning                |
| ---------- | ------------------- | ---------------------- |
| Infor M3   | `N90`, `N30`        | Net 90 / 30 days       |
| Infor M3   | `NET`               | Due on receipt         |
| Infor M3   | `M20`               | 20th of next month     |
| Infor M3   | `E15`               | End of month + 15 days |
| Infor ERP / SAP | `030`, `30`         | Net 30 days            |
| Reversed   | `14N`, `30N`        | Net 14 / 30 days       |
| Text Codes | `REC`, `DUE`, `COD` | Due on receipt         |

**Discount Term Format** — discount terms encode early-payment discounts as 3-digit codes: the first digit is the discount percentage, the last two are the days within which to pay.

| Code  | Meaning                            |
| ----- | ---------------------------------- |
| `210` | 2% discount if paid within 10 days |
| `130` | 1% discount if paid within 30 days |
| `545` | 5% discount if paid within 45 days |
| `0`   | No discount                        |

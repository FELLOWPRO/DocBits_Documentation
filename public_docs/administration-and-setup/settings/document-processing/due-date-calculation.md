# Due Date Calculation

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207.png" alt="Due Date Calculation settings page with the Invoice Due Date Calculation card, the weekend convention, the AP assignment code field and the two overwrite cards"><figcaption><p>The Due Date Calculation settings page</p></figcaption></figure>

The **Due Date Calculation** page (**Settings → Document Processing → Due Date Calculation**) controls how DocBits works out the due date of an invoice, the due date of its early-payment discount (*Skonto*, a price reduction for paying early) and the AP assignment code.

**How the calculation works**

* DocBits calculates the **invoice due date** from the invoice date and the payment term stored for the matched supplier in your supplier master data. The payment term is not read from the invoice itself. For example, if the supplier has the term `N30` (net 30 days), the due date is 30 days after the invoice date.
* The **discount due date** is calculated from the invoice date and the discount term found on the invoice. If the invoice shows none, DocBits falls back to the supplier's term.
* The **AP assignment code** is taken from a custom field of the supplier master record (see below).
* The calculation only runs after DocBits has matched a supplier and when the invoice has an invoice date. Without a supplier match or invoice date, nothing is calculated.
* If one of these fields already contains a value, a (re)calculation overwrites it.
* The weekend setting below is applied last, to the invoice due date and the discount due date alike.

The page consists of the card **Invoice Due Date Calculation**, the two mapping cards **Discount Term Overwrites** and **Payment Term Overwrites**, and a reference of the supported formats. Click a column header in a table to sort it. Each card can be collapsed with its arrow.

{% hint style="info" %}
Not everything on this page is saved with the **Save** button. **Save** stores the weekend convention and the AP assignment code field. **Show Calculated Fields** and the mapping tables are saved immediately when you use them.
{% endhint %}

## Invoice Due Date Calculation

### Show Calculated Fields

Enable **Show Calculated Fields** to make the calculated invoice fields (due date, discount due date, payment terms and AP assignment code) appear in Field Settings and as variables in Quick Search and email templates. Custom document types are never affected.

* **Default:** off.
* **Effect:** the switch is saved immediately, without **Save**. It only controls visibility. DocBits calculates the fields in any case, so switching it off does not stop the calculation.
* **When to switch it on:** when you want to show these fields on the document, search for them, or use them in email templates.

### Weekend Handling

Choose the **Weekend convention** to control how a due date that lands on a Saturday or Sunday is adjusted. This applies to **both** the invoice due date and the discount due date. The default is **None**. Use **Save** to store the choice.

| Convention             | Effect                                                                    |
| ---------------------- | ------------------------------------------------------------------------- |
| **None** (default)     | Keep the calendar date (no adjustment).                                   |
| **Following**          | Move Sat/Sun to the next Monday.                                          |
| **Preceding**          | Move Sat/Sun to the previous Friday.                                      |
| **Nearest**            | Saturday → Friday, Sunday → Monday.                                       |
| **Modified Following** | Next Monday, unless it crosses into the next month, then previous Friday. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207.png" alt="Weekend convention list with the five options None, Following, Preceding, Nearest and Modified Following"><figcaption><p>The Weekend convention options</p></figcaption></figure>

Choose the convention that matches your payment run or your contracts. Moving a date earlier (**Preceding**) means paying before the contractual date, while moving it later (**Following**) can mean paying after it and missing a discount deadline.

### AP Assignment Code

Select the **AP Assignment Code Field** (Custom Field 1 to 10, default **Custom Field 2**). DocBits copies the value of this custom field from the matched supplier's master record, unchanged, into the AP assignment code of the invoice. The code can then be used to route invoices automatically, for example to different approvers or accounts payable groups. Use **Save** to store the choice.

If you change the field, make sure the supplier master data holds the routing value in that field, otherwise the code stays empty or picks up the wrong value.

## Discount Term Overwrites

Use **Discount Term Overwrites** to define your own meaning for a discount code. Enter the discount code as it appears on the invoice, or a prefix of it (for example `143`). The mapping sets the percentage and the number of days for the longest matching entry, so an entry for the full code wins over an entry for a shorter prefix. Leave **Percentage** or **Days** empty to keep the standard reading for that part (see Supported formats).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207.png" alt="Discount Term Overwrites card with a table of prefixes, percentages and days"><figcaption><p>The Discount Term Overwrites card</p></figcaption></figure>

Click **Add Mapping** to add a row with these fields:

| Field          | Rule                            |
| -------------- | ------------------------------- |
| **Prefix**     | Required, up to 10 characters.  |
| **Percentage** | 0 to 100.                       |
| **Days**       | 0 to 365.                       |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207.png" alt="Add Discount Overwrite dialog with the fields Prefix, Percentage and DAYS"><figcaption><p>The Add Discount Overwrite dialog</p></figcaption></figure>

The table shows the columns **Prefix**, **Percentage**, **Days** and **Actions**. A percentage or number of days of 0 or less means no discount.

* **Add:** adding a mapping takes effect immediately.
* **Change:** there is no edit action. Click **Add Mapping** and enter the same prefix again: the existing row is overwritten.
* **Remove:** open the row menu (⋮) and choose **Delete**, then confirm.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207.png" alt="Row menu of a discount mapping that contains only the entry Delete"><figcaption><p>The row menu contains only Delete</p></figcaption></figure>

Mappings apply to your organization only.

## Payment Term Overwrites

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207.png" alt="Payment Term Overwrites card with a table of codes, term types, days and descriptions"><figcaption><p>The Payment Term Overwrites card</p></figcaption></figure>

Use **Payment Term Overwrites** to define your own meaning for a payment-term code, for example a code that is specific to one supplier or your ERP. DocBits checks these mappings first, before the standard reading of a code. Click **Add Mapping** to add a row with these fields:

| Field                   | Rule                                                                  |
| ----------------------- | --------------------------------------------------------------------- |
| **ERP Code** (column **Code**) | Required, up to 20 characters, stored in upper case.           |
| **Term Type**           | See the table below. Default: Net (Standard).                         |
| **Days**                | 0 to 365 (for Day of Month: 1 to 31).                                 |
| **Description**         | Up to 100 characters.                                                 |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207.png" alt="Add Payment Term Mapping dialog with the Term Type list open showing Net, Receipt, DOM and EOM"><figcaption><p>The Add Payment Term Mapping dialog with the Term Type list</p></figcaption></figure>

| Term Type              | Meaning                                  |
| ---------------------- | ---------------------------------------- |
| **Net (Standard)**     | Due after the given number of days from the invoice date. |
| **Receipt (Immediate)**| Due on the invoice date.                 |
| **DOM (Day of Month)** | Due on a fixed day of the month (1 to 31). |
| **EOM (End of Month)** | Due at the end of the month plus the given days. |

* **Add:** adding a mapping takes effect immediately.
* **Change:** there is no edit action. Click **Add Mapping** and enter the same code again: the existing row is overwritten.
* **Remove:** open the row menu (⋮) and choose **Delete**, then confirm.

## Supported formats

DocBits recognises the following payment-term and discount-term codes.

**Supported Payment Term Formats**

| Format          | Example                                        | Meaning                                                                                      |
| --------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Infor M3        | `N90`, `N30`, `B28`                            | Net 90 / 30 / 28 days                                                                        |
| Infor M3        | `NET`                                          | Due on receipt                                                                               |
| Infor M3        | `M20`                                          | 20th of the month (this month if the invoice date is before the 20th, otherwise next month)  |
| Infor M3        | `E15`, `EOM`                                   | End of month + 15 days; end of month                                                         |
| Infor ERP / SAP | `030`, `30`                                    | Net 30 days                                                                                  |
| Reversed        | `14N`, `30N`, `15E`                            | Net 14 / 30 days; end of month + 15 days                                                     |
| Text Codes      | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Due on receipt                                                        |

Placeholder values such as `-`, `XXX`, `ZZZ`, `TBD` and `PND` are ignored.

**Discount Term Format**

The digits before the last two are the discount percentage, the last two digits are the days within which to pay. The built-in special prefixes are `5` = 0.5%, `8` = 10% and `9` = no discount. The complete code `0` also means no discount.

| Code  | Meaning                              |
| ----- | ------------------------------------ |
| `210` | 2% discount if paid within 10 days   |
| `314` | 3% discount if paid within 14 days   |
| `510` | 0.5% discount if paid within 10 days |
| `545` | 0.5% discount if paid within 45 days |
| `0`   | No discount                          |

**Related guides** · [Document Processing](README.md)

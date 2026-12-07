# Total Amount Validation

**Total Amount Validation** decides how strictly DocBits compares the **calculated** total amount of a document with the **extracted** total amount. If the two differ by more than allowed, the field is marked red on the validation screen. Use the setting to accept small rounding differences, or to insist on an exact match.

The setting applies to one document type at a time. The card is shown for these document types only: **Invoice**, **Order Confirmation**, **Credit Note** and **Customer Orders**.

## Open the setting

1. Open **Settings → Document Processing → Document Types**.
2. On the card of the document type, select the gear icon (**More Settings**).
3. Expand **Total Amount Validation**. Its subtitle reads *Check of the calculated against the extracted total amount*.

## The tolerance switch

The card has one switch, **Allow a tolerance for the total amount**. It has three states:

| State | Effect |
| --- | --- |
| Never saved for this document type | The card shows a note that the default rounding tolerance of the organization applies. This is the state of a document type before anybody has used the switch. |
| **Off** (saved) | Every difference between the calculated and the extracted total marks the field red, even a difference of 0.01. |
| **On** | Differences up to the maximum that you set are accepted. |

To require an exact match on a document type that has never been saved, switch the tolerance on and off again.

When the switch is on, two fields appear:

| Field | Meaning |
| --- | --- |
| **Max. difference** | The largest accepted difference. Enter a number of 0 or more. The default is **0.1**. |
| Unit | **Value** for an absolute amount, or **%** for a percentage of the calculated total. A percentage must be between 0 and 100. |

Each change is saved when you make it, with the message *Saved Successfully!*.

{% hint style="info" %}
A tolerance makes the check more forgiving. Keep it as small as your process allows, because a larger tolerance lets real extraction errors in the total pass unnoticed.
{% endhint %}

## Related pages

* [More Settings](README.md)
* [Custom Validation Rules](../custom-validation-rules.md)

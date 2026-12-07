# Table Sum Validation

## What does this script do?

Checks that the sum of all line totals in the invoice table matches the document's net amount. If the difference is greater than 0.01, the first script below overwrites the extracted net amount with the calculated sum.

{% hint style="warning" %}
**Risk:** Overwriting the net amount hides extraction errors, because the header value then always agrees with the lines. If you want a person to look at differences, use the variation "Mark as invalid instead of overwriting" below instead.
{% endhint %}

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
table = tables_dict.get("INVOICE_TABLE")
if table:
    # Calculate sum of all line totals
    total = 0
    for row in table["rows"]:
        line_total = get_column_value(row, "LINE_TOTAL", "0")
        try:
            total += float(line_total)
        except ValueError:
            pass

    # Compare with extracted net amount
    net_amount = get_field_value(document_data, "net_amount", "0")
    try:
        if abs(float(net_amount) - total) > 0.01:
            # Line sum differs from header — update net amount
            set_amount_value(document_data, "net_amount", str(round(total, 2)))
    except ValueError:
        pass
```

## Variation: Mark as invalid instead of overwriting

```python
table = tables_dict.get("INVOICE_TABLE")
if table:
    total = 0
    for row in table["rows"]:
        line_total = get_column_value(row, "LINE_TOTAL", "0")
        try:
            total += float(line_total)
        except ValueError:
            pass

    net_amount = get_field_value(document_data, "net_amount", "0")
    try:
        diff = abs(float(net_amount) - total)
        if diff > 0.01:
            set_field_as_invalid(document_data, "net_amount",
                f"Line total sum ({round(total, 2)}) differs from net amount ({net_amount})")
        else:
            set_field_as_valid(document_data, "net_amount", "Amounts match")
    except ValueError:
        pass
```

## Step-by-Step Explanation

1. **Get invoice table** from `tables_dict`
2. **Sum all LINE_TOTAL values** across table rows
3. **Compare** calculated sum with the extracted net amount
4. **Update or flag** — either replace the net amount or mark it as invalid

## Functions Used

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Read column values from rows
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read net amount
- [set\_amount\_value()](../field-functions.md#set\_amount\_value) — Set corrected amount
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mark field as invalid
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Mark field as valid

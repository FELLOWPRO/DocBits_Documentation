# Calculating Total Charges

## What does this script do?

Adds additional charges, here freight and packaging, and writes the sum into the field `total_charges`. Use it when your documents carry the charges in separate fields and the export needs one total.

## Before you use it

The field names `additional_amount_2` (freight) and `additional_amount` (packaging) and the target field `total_charges` are examples. Replace them with the fields of your document type.

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignore values that are not plain numbers

# set_field_value creates the field if it does not exist
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Step-by-Step Explanation

1. **Read the freight and packaging amounts** with `get_field_value()`.
2. **Add the values that are numbers**. Empty fields count as 0, and a value that is not a plain number is skipped instead of stopping the script.
3. **Write the sum** with two decimal places into `total_charges`. The field is created automatically if it does not exist.

## Functions Used

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read field value
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Write field value, creates the field if needed

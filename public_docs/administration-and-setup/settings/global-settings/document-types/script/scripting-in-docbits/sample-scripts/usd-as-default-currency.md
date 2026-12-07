---
description: A script that sets USD as the default currency and checks that the currency is one of the accepted codes
---

# USD as Default Currency

## What does this script do?

Fills an empty currency field with `USD`, converts two common long spellings of the US dollar to the code `USD`, and marks the field as invalid if the final value is not one of the accepted currency codes. It changes only the `currency` field of the document; it does not convert any amounts.

## Before you use it

The accepted codes in the list (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) are examples. Replace them with the currencies you really process.

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalize
if not currency:
    currency = "USD"                       # default for an empty field
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Check against the accepted codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Step-by-Step Explanation

1. **Read the currency** of the document.
2. **Normalize it**: an empty value becomes `USD`, and the spellings "USD US Dollar" and "U.S. Dollars" become `USD`.
3. **Write the value back** and keep it in the variable `currency`, so the check below sees the final value.
4. **Check the code** against the list of accepted currencies and show a validation message if it is not in the list.

## Functions Used

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read field value
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Write field value
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show a validation message
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Clear the validation message

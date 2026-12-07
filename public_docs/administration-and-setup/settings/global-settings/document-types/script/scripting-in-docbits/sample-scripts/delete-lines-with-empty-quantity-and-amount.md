# Delete Empty Lines and Check the Net Amount

## What does this script do?

Two steps in one script for invoices with a line item table:

1. **Remove empty lines.** Lines where both the quantity and the line amount are empty or zero are marked as deleted. Such lines are often page footers or blank rows that were read as table lines by mistake, and they would otherwise be exported.
2. **Check the totals.** The line amounts are added up and compared with the net amount of the document. If they differ by more than 0.05, the net amount is marked as invalid so that a person checks it.

## Before you use it

* The table `INVOICE_TABLE`, the columns `TOTAL_AMOUNT` and `QUANTITY` and the field `net_amount` are examples; use the names of your document type.
* The script marks lines with `is_deleted`; it does not use `remove_rows_from_table()`. Test it on sample documents and check the line items on the validation screen before you rely on it. To remove rows by position instead, see [Table Functions](../table-functions.md#remove\_rows\_from\_table).
* The tolerance 0.05 is an example. [Table Sum Validation](table-sum-validation.md) uses 0.01; choose one value for all your scripts.

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Step 1: mark lines with empty quantity and amount as deleted
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # leave lines with non-numeric values untouched

    # Step 2: compare the sum of the remaining lines with the net amount
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Step-by-Step Explanation

1. **Read the table** `INVOICE_TABLE`. Nothing happens if the document has no such table.
2. **Mark empty lines**: a line is marked as deleted when quantity and line amount are both zero or empty.
3. **Add up the remaining lines** (deleted lines are skipped).
4. **Compare** the sum with the net amount. If the difference is more than 0.05, the net amount is marked invalid with the code `AMOUNTS_MISMATCH` and the message "Invoice total mismatches lines total".

This helps to keep the data consistent for an ERP system that expects exact amounts.

## Functions Used

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Read column values from rows
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read the net amount
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show a validation message

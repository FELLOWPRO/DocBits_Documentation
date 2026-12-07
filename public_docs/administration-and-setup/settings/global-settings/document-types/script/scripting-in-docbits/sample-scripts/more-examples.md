# Format and Combine Fields

Two short examples for field values that have to follow a fixed format. Both use the trigger `AFTER_FORMATTING`; see [Sample Scripts](README.md#triggers) for where it is selected. Field names are examples; replace them with the fields of your document type.

## Pad reference numbers with leading zeros

**Purpose:** Some external systems or authorities expect reference numbers of a fixed length, for example 10 characters. The script pads shorter numbers on the left with zeros, for example `12345` becomes `0000012345`. It applies to a document type with a field `reference_number`, such as an export certificate.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Pad to a minimum length of 10 characters
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

An empty field is left unchanged. Check the required length with the receiving system before you use the script.

## Build an extended invoice number

**Purpose:** Combines the invoice number and the purchase order number into one identifier, for example `INV-1001-PO-77`, to make documents easier to trace. The result is written to the field `invoice_extended_number`, which is created if it does not exist.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Join the parts that are present, separated by a hyphen
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

If a part is missing, only the available part is used. If both are missing, the field is not changed.

## Functions Used

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read field value
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Write field value, creates the field if needed

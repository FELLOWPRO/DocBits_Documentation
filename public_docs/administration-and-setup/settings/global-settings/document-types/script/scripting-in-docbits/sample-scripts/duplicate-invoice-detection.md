# Duplicate Invoice Detection

{% hint style="info" %}
**Prerequisite:** Fulltext search must be enabled for your organization (preference `OPENSEARCH_ENABLED`); see [Fulltext & Vector Search Functions](../fulltext-search-functions.md).
{% endhint %}

## What does this script do?

Searches the document archive for existing invoices with the same invoice number from the same vendor. If a potential duplicate is found, the invoice number field is marked as invalid with a warning showing the duplicate document name and status.

{% hint style="warning" %}
**Possible false hits:** The search looks in the complete text of all documents. An invoice number can also appear in another document of the same supplier, for example as a reference in a credit note, and then count as a duplicate. The script therefore only shows a warning for a person to check, and it ignores the current document. Only documents with the statuses `ready_for_validation` and `exported` are compared; rejected or deleted documents are not counted. Adjust the list in `status=` to your processing flow.
{% endhint %}

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    # Search for documents with the same invoice number from the same vendor
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )

    # Exclude the current document from results
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # ignore credit notes and other documents that mention the number
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Possible duplicate: {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Step-by-Step Explanation

1. **Read invoice number and vendor** from the current document
2. **Search the archive** with `fulltext_search()` filtering by vendor name and relevant statuses
3. **Exclude current document** from results to avoid self-matching
4. **Mark as invalid** if any duplicate is found, showing the filename and status of the existing document

## Functions Used

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read field value
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Search OCR text across all documents
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show validation error

# Fill Missing Fields from Document History

{% hint style="info" %}
**Prerequisite:** Fulltext search must be enabled for your organization (preference `OPENSEARCH_ENABLED`); see [Fulltext & Vector Search Functions](../fulltext-search-functions.md).
{% endhint %}

## What does this script do?

When a document has a PO number but no supplier name, the script searches the archive for earlier invoices that mention the same PO number and fills in the supplier name found there. It saves typing, but the value comes from another document, so it must be checked.

{% hint style="warning" %}
**Fill only uncritical fields, and never amounts.** The archive search finds any document that contains the PO number, not necessarily one from the same supplier or for the same delivery. Copy only descriptive values such as a supplier name or a payment term, and let a person confirm them. Do not copy amounts (for example `total_amount`) from another document: a wrong amount would pass through to the export.
{% endhint %}

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Search archive for documents with this PO number
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Step-by-Step Explanation

1. **Read the PO number and the supplier** from the current document.
2. **Check the condition**: proceed only if a PO number exists but the supplier is missing.
3. **Search the archive** for other invoices that contain the PO number, excluding the current document.
4. **Copy the supplier name** from the first match that has one and mark the field, so the reviewer confirms the suggestion.

## Functions Used

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Read field value
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Search OCR text across all documents
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Write field value
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show a validation message

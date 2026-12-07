# Similar Document Detection (Vector Search)

{% hint style="info" %}
**Prerequisite:** Fulltext search must be enabled for your organization (preference `OPENSEARCH_ENABLED`); see [Fulltext & Vector Search Functions](../fulltext-search-functions.md).
{% endhint %}

## What does this script do?

Looks for documents whose content is almost identical to the current document and shows a **hint** on the invoice number. The hint helps a person decide whether the document is a re-sent copy of an invoice that was already processed.

{% hint style="warning" %}
**Why this is only a hint:** Invoices from the same supplier usually use the same layout and similar wording, so even different invoices can be very similar. A high similarity alone is therefore no proof of a duplicate or of fraud. Use a high threshold (for example 98 % or more) and let a person decide in the review step. For an exact duplicate check, use [Duplicate Invoice Detection](duplicate-invoice-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Step-by-Step Explanation

1. **Get the current document ID** from `document_json`.
2. **Find similar documents** with `vector_search()`, which returns the 5 closest documents.
3. **Apply a high threshold**: only a document with a similarity of 98 % or more triggers the hint.
4. **Show the hint** on the invoice number with the name of the similar document, so the reviewer can open and compare it.

## How vector search works

When a document is indexed, its text is converted into a numeric fingerprint. `vector_search()` returns the documents whose fingerprint is closest, which means documents with similar content even if the exact words differ. The similarity is shown as a percentage.

## Functions Used

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Find semantically similar documents
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show a validation message

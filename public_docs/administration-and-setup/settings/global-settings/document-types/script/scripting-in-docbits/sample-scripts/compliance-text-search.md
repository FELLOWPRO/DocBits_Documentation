# Compliance Text Search (Reverse Charge)

{% hint style="info" %}
**Prerequisite:** Fulltext search must be enabled for your organization (preference `OPENSEARCH_ENABLED`); see [Fulltext & Vector Search Functions](../fulltext-search-functions.md).
{% endhint %}

## What does this script do?

Shows how to use the document archive to see whether a supplier has used a compliance phrase such as "REVERSE CHARGE" on earlier invoices, and to point the reviewer to it. Because the archive search covers **all** documents of the organization, it must never decide on its own what the current invoice contains.

{% hint style="warning" %}
**Do not set the tax code from the archive.** `fulltext_search()` searches all documents. If any invoice in the archive contains the phrase, the search returns a hit for every new invoice. To check whether the **current** document contains the phrase, read its own text with `get_document_content()`, as shown in [Tax Code Detection](tax-code-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` on document type **INVOICE**. The trigger is selected when you create the script; see [Sample Scripts](README.md#triggers).

## Full Script

The script looks for earlier invoices of the **same supplier** that contain the phrase and only shows a hint.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Variant: Fuzzy Search (OCR Error Tolerant)

Use `search_type="fuzzy"` to also find texts with OCR misreads such as "REVERS CHARG" (up to 2 character differences). It finds more, but also produces more false hits.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Step-by-Step Explanation

1. **Read the supplier name** of the current document.
2. **Search the archive** for the phrase, limited to invoices of that supplier.
3. **Exclude the current document** from the hits.
4. **Show a hint** on the tax code, so the reviewer checks the tax treatment. The script does not change the tax code.

## Functions Used

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Search OCR text across all documents
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Show a validation message

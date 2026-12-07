# EDI Extraction Paths File Guide

The **Extraction Paths** configuration tells DocBits where to find the document values in a structured EDI/XML document. It maps document fields and table columns to XPath expressions. Change this configuration only if you manage electronic document formats for your organization.

## Open the extraction paths

1. Go to **Settings → Document Processing → Document Types**.
2. Open **E-Doc** for the document type you want to configure. The screenshots below show a **Purchase Order**; the steps are the same for other document types.
3. Expand the **EDI** format and select the **Extraction paths** card (type JSON).

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-format-en.png" alt="Older view of the EDI list with Extraction Paths marked JSON"><figcaption>EDI has separate Transformation, Preview and Extraction Paths steps (older view).</figcaption></figure>

If you need to change another EDI component, use the corresponding [Transformation](edi-transformation-file-guide.md) or [Preview](edi-preview-file-guide.md) guide.

## Read the mapping

The header of the detail page shows the format and a version dropdown; the **Active** badge identifies the version currently in use. The JSON mapping is in the editor. **Format** arranges the JSON for reading; it does not activate a version.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-path-detail-en.png" alt="Extraction Paths detail showing Active version, JSON editor and Format button"><figcaption>The active EDI mapping of a purchase order.</figcaption></figure>

The JSON has two main parts:

* `fields` maps a DocBits field such as `invoice_id` to the value's XPath in the XML.
* `tables` identifies a repeating row with `row_path` and maps each table column with its `name` and `path`.

For example, the purchase order mapping shown includes `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Its table `order_table` uses `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, and each column path (for example `ITEM_NUMBER/text()`) is relative to a row. Your XML structure and DocBits field names may differ; copy paths from your own sample document rather than this example.

## Create and check a change

**Edit** (or the pencil in the version dropdown) creates a **draft**. Make your JSON changes in that draft. **Save** is disabled while the JSON is invalid. Check the field names and paths against your XML before activating it. The draft's checkmark in the dropdown activates that version; activating a new version replaces the previously active one. Use the trash icon only to delete an unwanted draft.

Select a **Sample document** and click **Run all steps**. Compare the returned values with the source document.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="Older view of the Extraction Paths test panel with a Document ID input and Test button"><figcaption>Test the selected mapping with a real EDI sample document before activating a draft (older view).</figcaption></figure>

Your own document is not in the sample list? Paste its document ID or URL into **Sample document**; open the uploaded document in DocBits to copy its ID. For background on these files, see the [EDI settings](README.md) and the [EDI video guide](edi-videos.md).

## Effective rules and activation

If an electronic credit note appears as Invoice, follow the [classification troubleshooting guide](../credit-note-recognized-as-invoice.md). It covers the effective custom/default source, type codes, Extraction Paths and safe activation.

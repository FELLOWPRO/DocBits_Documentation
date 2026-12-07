# EDI Transformation File Guide

The **TRANSFORMATION** configuration converts the EDI input into the structured XML used by DocBits. It is an **XSLT** stylesheet. This guide is for people who maintain an electronic document format; you need a representative EDI document to verify a change.

## Open the transformation

1. Go to **Settings → Document Processing → Document Types** and open **E-Doc** for the document type you want to configure.
2. Expand the **EDI** format. Its steps are shown as pipeline cards. Select the **Transformation** card (type XSLT). The screenshots show a **Purchase Order** document type; the steps are the same for other document types.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-list-en.png" alt="Older view of the EDI format list with TRANSFORMATION XSLT above PREVIEW and EXTRACTION PATHS"><figcaption>Choose the Transformation step of the EDI format (older view).</figcaption></figure>

## Read the stylesheet and version

The header shows the format and a dropdown with its versions; **Active** marks the version currently in use. The stylesheet appears in the editor. The example shown uses `xsl:value-of` to copy values such as the order number (`//BEG/BEG03`) and order date from the EDI input into a `PURCHASE_ORDER` XML structure, with one `ORDER_LINE` per `PO1` line item. An invoice transformation works the same way but produces an invoice structure. Your document may use different EDI paths. **Format** arranges the source for reading; it does not activate a version. If you edit a Default step, DocBits first creates your organization's own copy.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-detail-en.png" alt="TRANSFORMATION XSLT editor showing the active version and the purchase order mapping"><figcaption>The active EDI transformation of a purchase order.</figcaption></figure>

**Edit** (or the pencil in the version dropdown) creates a **draft** for changes. Review and test the draft before activating it with its checkmark in the dropdown. An activated version replaces the previously active version. The trash icon deletes an unwanted draft; it is offered only for inactive drafts when more than one version exists.

## Test before activation

Select a **Sample document**, one of the latest documents of this format or a pasted document ID or URL, and click **Run all steps**. Check the returned output against the original document and your expected XML fields.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="Older view of the transformation test panel with a Document ID field and Test button"><figcaption>Test the selected transformation with a representative EDI document (older view).</figcaption></figure>

After transformation, DocBits uses [Extraction Paths](edi-extraction-paths-file-guide.md) to map XML values to fields. The [Preview file](edi-preview-file-guide.md) controls the readable display. See the [EDI video guide](edi-videos.md) for a walkthrough.

## Document type and activation

* An organization-specific (Custom) file takes precedence over the Default for the detected electronic document format.
* Check which node of the transformed XML supplies the document type (`invoice_type`); the path depends on the format. A rendered Preview does not prove the stored document type.
* **Save** stores a draft; activate it with the checkmark after testing. Save is disabled while the XSLT is not well-formed XML.

For credit notes shown as invoices (type codes 381/261), see the [classification troubleshooting guide](../credit-note-recognized-as-invoice.md).

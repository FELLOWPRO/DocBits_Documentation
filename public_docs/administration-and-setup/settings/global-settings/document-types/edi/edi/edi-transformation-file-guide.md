# EDI Transformation File Guide

The **TRANSFORMATION** configuration converts the EDI input into the structured XML used by DocBits. It is an **XSLT** stylesheet. This guide is for people who maintain an electronic document format; you need a representative EDI document to verify a change.

## Open the transformation

1. Go to **Settings → Document Processing → Document Types** and open **E-Doc** for the document type you want to configure.
2. Expand **EDI** and select **TRANSFORMATION**, marked **XSLT**. The screenshots show a **Purchase Order** document type; the steps are the same for other document types.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-list-en.png" alt="EDI list with TRANSFORMATION XSLT above PREVIEW and EXTRACTION PATHS"><figcaption>Choose TRANSFORMATION (XSLT) in the EDI format list.</figcaption></figure>

## Read the stylesheet and version

The left side shows the selected document type, EDI format and versions. **Active** marks the version currently in use. The stylesheet appears in the editor on the right. The example shown uses `xsl:value-of` to copy values such as the order number (`//BEG/BEG03`) and order date from the EDI input into a `PURCHASE_ORDER` XML structure, with one `ORDER_LINE` per `PO1` line item. An invoice transformation works the same way but produces an invoice structure. Your document may use different EDI paths. **Format** arranges the source for reading; it does not activate a version.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-detail-en.png" alt="TRANSFORMATION XSLT editor showing the active version and the purchase order mapping"><figcaption>The active EDI transformation of a purchase order.</figcaption></figure>

The pencil beside the active version creates a **draft** for changes. Review and test the draft before activating it with its checkmark. An activated version replaces the previously active version. The trash icon deletes an unwanted draft.

## Test before activation

Click **Preview** in the upper right to open the test panel. Enter the **Document ID** of an uploaded EDI document and click **Test**. Check the returned output against the original document and your expected XML fields.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="transformation test panel with Document ID field and Test button"><figcaption>Test the selected transformation with a representative EDI document ID.</figcaption></figure>

After transformation, DocBits uses [Extraction Paths](edi-extraction-paths-file-guide.md) to map XML values to fields. The [Preview file](edi-preview-file-guide.md) controls the readable display. See the [EDI video guide](edi-videos.md) for a walkthrough.

## Document type and activation

* An organization-specific (Custom) file takes precedence over the Default for the detected electronic document format.
* Check which node of the transformed XML supplies the document type (`invoice_type`); the path depends on the format. A rendered Preview does not prove the stored document type.
* Save stores a draft; activate it with the checkmark after testing.

For credit notes shown as invoices (type codes 381/261), see the [classification troubleshooting guide](../credit-note-recognized-as-invoice.md).

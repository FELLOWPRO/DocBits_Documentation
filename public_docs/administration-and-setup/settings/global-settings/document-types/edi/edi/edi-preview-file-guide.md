# EDI Preview File Guide

The **PREVIEW** file controls how a structured EDI document is displayed for a person to read. In DocBits it is an **XSLT** configuration, separate from the **EXTRACTION PATHS** JSON mapping. Use this guide if you maintain electronic document formats for your organization.

## Find the Preview file

1. Go to **Settings → Document Processing → Document Types** and open **E-Doc** for the relevant document type.
2. Expand the electronic format, such as **EDI**.
3. Select the **Preview** card (type XSLT). This card is the stylesheet file; to test it, use **Sample document** and **Run all steps** on the detail page (see below).

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-list-en.png" alt="Older view of the EDI list showing the separate PREVIEW XSLT and EXTRACTION PATHS JSON rows"><figcaption>Choose the Preview step (XSLT) of the EDI format (older view).</figcaption></figure>

## Understand the editor and versions

The header of the detail page shows the format and a version dropdown. **Active** marks the version currently in use. The editor contains an XSLT stylesheet. Its HTML and CSS control layout and appearance; XSLT inserts values from the structured document. **Format** arranges the source for reading and does not activate a version.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-detail-en.png" alt="PREVIEW XSLT detail with active version, stylesheet and Format button"><figcaption>The PREVIEW stylesheet and its versions.</figcaption></figure>

**Edit** (or the pencil in the version dropdown) creates a **draft** for edits. After checking your changes, activate the draft with its checkmark in the dropdown. An activated version replaces the previously active one. Delete only an unwanted draft with the trash icon. **Save** is disabled while the stylesheet is not well-formed XML.

## Test a preview

Select a **Sample document** and click **Run all steps**. Inspect the displayed document to check whether labels, values and table rows are readable.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="Older view of the Preview XSLT test panel with a Document ID field and Test button"><figcaption>Test the selected Preview version with a real sample document before activation (older view).</figcaption></figure>

For field-to-XML mapping, use the [Extraction Paths guide](edi-extraction-paths-file-guide.md). For the source conversion step, see the [Transformation guide](edi-transformation-file-guide.md). The [EDI video guide](edi-videos.md) provides a walkthrough.

# XRechnung configuration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits E-Invoice Tutorial: Process XRechnung / ZUGFeRD (Factur-X), Validate Data & Automate Workflows
{% endembed %}

XRechnung is configured like the other electronic document formats. Change these files only if you maintain electronic document formats for your organization; you need administrator access.

## Where to find it

**Settings → Document Processing → Document Types**, open **E-Doc** on the document type (usually Invoice), and expand the XRechnung format. The format lists its configuration files with Status (Default or Custom), Type, Version and last modification date. The way to open, edit and test the files is the same as for EDI; see the [EDI settings](../edi/README.md).

## The three files

| File | Type | What it does |
| :--- | :--- | :--- |
| Transformation | XSLT | Converts the XML of the incoming XRechnung into the structured XML DocBits works with. It reads values with expressions such as `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. See the [Transformation guide](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | XPath expressions that map values of that XML to DocBits fields and table columns, for example `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. To add a field, add a path for it. See the [Extraction Paths guide](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Controls the readable display of the document. See the [Preview guide](../edi/edi-preview-file-guide.md) and [Standard Preview](standard-preview.md). |

A value must first be supplied by the Transformation before an Extraction Path can pick it up: to extract an additional value such as a customer reference, add it in the Transformation and then add its path in the Extraction Paths.

## Changing and testing

Active versions cannot be edited directly. Create a draft with the pencil icon, change it, test it with **Sample document** and **Run all steps** using an uploaded XRechnung, then activate it with the checkmark. Activating a version replaces the previously active one, and earlier versions stay in the version list.

## Document type and credit notes

An organization-specific (Custom) file takes precedence over the Default for the detected format. Check which node of the transformed XML supplies the document type (`invoice_type`). For credit notes (codes 381/261) shown as invoices, see [Electronic credit note is recognized as an invoice](../credit-note-recognized-as-invoice.md). The field mapping is described on the [CII field mapping](xrechnung-3-0.md) page.

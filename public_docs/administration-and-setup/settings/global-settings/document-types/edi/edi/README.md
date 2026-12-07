# EDI settings

Electronic Data Interchange (EDI) is the automated exchange of business documents such as orders, order confirmations, shipping notices and invoices between companies. In DocBits, the EDI settings control how an incoming EDI message (for example an X12 810 invoice or 850 purchase order) is read, turned into XML, and mapped to DocBits fields, so that it is processed like any other document.

## Where to find it

**Settings → Document Processing → Document Types**, then open **E-Doc** on the document type you want to configure (for example Invoice or Purchase Order) and expand the **EDI** format. Administrators normally maintain these files. Change these files only if you maintain electronic document formats for your organization.

## The four configuration files

An EDI template consists of up to four files per document type. DocBits applies them in this order:

| Step | File | Type | What it does | Guide |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Groups repeating EDI segments (for example `N1` to `N4`) so related segments are read as one unit. | [Structure Descriptor guide](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Converts the parsed EDI message into the structured XML that DocBits uses. | [Transformation guide](edi-transformation-file-guide.md) |
| 3 | Extraction Paths | JSON | Maps XPath expressions in that XML to DocBits fields and table columns. | [Extraction Paths guide](edi-extraction-paths-file-guide.md) |
| 4 | Preview | XSLT | Controls the readable display of the structured document. | [Preview guide](edi-preview-file-guide.md) |

For field-level reference tables per message type, see the [EDI mappings](edi-mappings/README.md). Short walkthroughs are on the [EDI videos](edi-videos.md) page. Keep in mind that a [credit note can be recognized as an invoice](../credit-note-recognized-as-invoice.md) if the type code is not mapped correctly.

## How versions work

Every file has a version dropdown in the header of its detail page, with the status of each version (**Active**, **Approved** or **Draft**). The active version cannot be edited directly: choose **Edit** to create a draft, change and test the draft, then activate it with the checkmark in the dropdown. Activating a version replaces the previously active one for new documents, so test before you activate.

## Recommendations

* Test every draft with **Run all steps** and a representative EDI document chosen under **Sample document** before you activate it.
* Keep only one change per draft where possible, so you can tell which change caused a difference.
* Previous versions stay in the version dropdown for reference. A file reset to default, or deleted, loses all its custom versions.
* Record why a change was made, for example in your own change log.

If something does not work as expected, see [Troubleshooting](troubleshooting-5.md).

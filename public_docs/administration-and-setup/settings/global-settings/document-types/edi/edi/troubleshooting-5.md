---
hidden: true
---

# Troubleshooting

DocBits receives and reads EDI messages; it does not send them. Problems therefore come from one of the four configuration files of the [EDI settings](README.md) or from the message itself. Test with **Sample document** and **Run all steps** using the affected document.

| Symptom | Likely cause | What to check |
| :--- | :--- | :--- |
| Related segments (for example name and address lines) are not grouped | The [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) does not list the segment or loop | Open the Structure Descriptor, select the affected document as **Sample document** and click **Run all steps**. |
| The transformed XML is empty or lacks a value | The [Transformation](edi-transformation-file-guide.md) does not select the segment that holds the value | Compare the XSLT `select` expressions with the segments of your message. |
| A DocBits field or table is empty although the XML contains the value | The XPath in the [Extraction Paths](edi-extraction-paths-file-guide.md) does not match the XML structure | Copy the path from the transformed XML of your own document. |
| The readable view looks wrong, but the field values are right | The [Preview](edi-preview-file-guide.md) stylesheet | Fix the PREVIEW file. A correct preview does not prove the stored document type. |
| A change has no effect | The change is still a draft, or a Custom version takes precedence over the Default | Check which version is marked **Active** and its Status (Default or Custom). |
| A credit note is shown as an invoice | The type code is not mapped to the credit note type | See [Electronic credit note is recognized as an invoice](../credit-note-recognized-as-invoice.md). |

If a field is listed as "not mapped yet" in the [EDI mappings](edi-mappings/README.md), the reference has no source element for it; add one in the Transformation and Extraction Paths if your partner sends it.

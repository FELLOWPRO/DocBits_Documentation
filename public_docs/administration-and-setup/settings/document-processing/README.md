# Document Processing

The **Document Processing** settings control how DocBits reads, classifies, enriches, validates and exports documents, and how long it keeps them. You find them in **Settings** under the group **Document Processing**.

Most areas change the behavior for **every new document** of the organization. Check a change with a test document first, and change one area at a time so that you can tell which change had which effect.

| Area | What it is for | When to change it |
| --- | --- | --- |
| [Document Types](../global-settings/document-types/README.md) | Fields, tables and options per document type. | When a document type needs other fields or behavior. |
| [Import](import/README.md) | Automatic import by FTP/SFTP and email. | When documents should arrive automatically. |
| [OCR Settings](ocr-settings.md) | How text is read from documents. | When text is missing or read incorrectly. |
| [Classification And Extraction](classification-and-extraction/README.md) | How the document type is recognized and values are extracted. | When documents are assigned to the wrong type or values are missing. |
| [Lookup Master Data](master-data-lookup.md) | Compares extracted values with your master data. | When values should be completed or checked against reference data. |
| [List Of Values](list-of-values.md) | Lists of permitted values for fields. | When a field should only accept defined values. |
| [Rule Manager](rule-manager/README.md) | Rules for resolving differences between invoice and purchase order data. | When PO matching or export needs your own resolution rules. |
| [Decision Trees](decision-trees/README.md) | Rule-based routing and decisions. | When documents should be routed or priced by conditions. |
| [E-Documents](e-documents/README.md) | Validation of electronic invoices (for example XRechnung, ZUGFeRD). | When incoming electronic invoices should be checked against standards. |
| [Due Date Calculation](due-date-calculation.md) | How due dates and discount dates are derived from payment terms. | When due dates differ from your payment terms. |
| [Export](export/README.md) | Where and how processed documents are exported. | When documents should leave DocBits in another way. |
| [Module](module/README.md) | Switches for optional modules, for example order and finance. | When a module should be enabled or disabled. |
| [Documents Expiry](documents-expiry.md) | How long documents are kept before they are deleted. | When retention rules change. |

## Where to start when something is wrong

| What you want to check | Guide |
| --- | --- |
| Text is missing or read incorrectly | [OCR Settings](ocr-settings.md) |
| A value should be compared with reference data | [Lookup Master Data](master-data-lookup.md) or [List Of Values](list-of-values.md) |
| A due date is unexpected | [Due Date Calculation](due-date-calculation.md) |
| A document should leave DocBits | [Export](export/README.md) |
| A rule should route or change a document | [Decision Trees](decision-trees/README.md) |

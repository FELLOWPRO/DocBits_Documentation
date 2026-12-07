# The error screen for a rejected e-invoice

This page is for everyone who processes invoices; administrators use it to see what their users see when a check fails. It belongs here because its content depends on the validation settings of the document type.

When you upload an e-invoice that is wrong, DocBits does not lose it. The document gets the status **Error**, and the error screen tells you what is wrong, where, and what to do next. This page shows two examples: an XML file that is not well-formed, and an invoice that breaks a business rule.

> An invoice gets the status **Error** only when validation is **on** and **blocking** for its document type. See [Validation for each document type](validation-per-document-type.md).

An e-invoice that the validator rejected carries its own e-invoice validation status instead of a plain **Error**. The status badge on the dashboard adds a tooltip that says why the document stopped, so you can tell a rejected invoice from other errors while you filter the document list. The error screen and the report below are the same for both.

## Example 1: the XML file is damaged

A supplier sends an XML file in which a closing tag does not match its opening tag. The file cannot be read, so DocBits stops at the first check, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed.png" alt="The error screen for a damaged XML file. The faulty line is marked in the XML."><figcaption><p>The error screen for a damaged XML file. The faulty line is marked in the XML.</p></figcaption></figure>

The screen has two sides:

* **Left: the XML file.** DocBits shows the file with line numbers. The line with the problem is marked in red. Use the buttons above the file to copy the XML or open it in a new tab.
* **Right: the explanation.** The card **Rejected by** names the check that stopped the file (here **L1 · Well-formedness**) and the rule code (here `XML-PARSE`). Below you see a title in plain language (_XML is not well-formed_), a short explanation and the block **Next step**.

Select **View validation details** to open the full [validation report](validation-report.md).

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed.png" alt="The report of the damaged file: one error at level 1 Syntax, with the technical message and the position"><figcaption><p>The report of the damaged file: one error at level 1 Syntax, with the technical message and the position</p></figcaption></figure>

The report names the exact position (here line 5, column 4081) and gives the technical message of the XML parser. Select **Show in XML** to jump to that line. The hint **How to fix** tells you to ask the sender for a corrected file.

## Example 2: the invoice breaks a business rule

The XML is fine, but a required field is missing. For example, the seller cannot be identified because the invoice contains no seller identifier, no registration identifier and no VAT number (rule `BR-CO-26`). The fix is to ask the supplier for an invoice that includes at least one of them.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view.png" alt="The error screen for a business-rule error: the layer L3 · Business Rules, the rule code and a next step"><figcaption><p>The error screen for a business-rule error: the layer L3 · Business Rules, the rule code and a next step</p></figcaption></figure>

Here the card names the layer **L3 · Business Rules** and the code `BR-CO-26`. The report lists all findings of the invoice, see [Validation report](validation-report.md).

## When DocBits could not check the document

Not every error is a rejection. If the validator cannot read the file at all, the message starts with _could not check this document_ and names the check that stopped it, for example `XML-PARSE` for a damaged XML file or `PDF-UNREADABLE` for a PDF that cannot be opened. DocBits shows the same explanation card as for a rejected invoice, with the check name, the code and the technical message.

This is a technical failure, not a verdict about the invoice:

* DocBits does not mark the document as rejected.
* A restart can succeed, because the cause may lie in reading the file. Select **Restart Processing** before you ask the sender for a new invoice.
* If the same code appears again after a restart, send the file and the code to your administrator.

## The next step box and the buttons

For an invalid e-invoice the page leads with a **Next step** box with the action that helps in this case. **Reject**, the downloads and the printout are described on [Next step and reject a document](validation-next-step-and-reject.md).

Below the box are these buttons:

| Button | What it does |
| --- | --- |
| **Restart Processing** | Runs the processing of the document again, for example after you changed a setting; the check uses the current settings. A restart of an unchanged file fails in the same way. |
| **View DocFlow** | Shows the workflow of the document. |
| **Copy Details** | Copies the error details, for example for a message to your administrator. |
| **Create ticket** | Opens a support ticket with the error details. |

Select **Show technical details** on the card for the raw technical information.

## What to do next

* **Errors:** ask the sender for a corrected invoice, or [reject the document](validation-next-step-and-reject.md). A corrected invoice is a new document.
* **Only warnings:** the document is not blocked. You can continue.

## Related pages

* [Validation report](validation-report.md): all findings, level by level.
* [Next step and reject a document](validation-next-step-and-reject.md)
* [Validation for each document type](validation-per-document-type.md): turn validation on and set blocking.
